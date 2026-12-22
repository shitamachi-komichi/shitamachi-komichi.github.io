// 使い方: node tools/build.mjs            config.json の公開先で全サイトを書き出す
//         node tools/build.mjs --original 元のURLのまま書き出す(照合用)
import fs from 'node:fs';import path from 'node:path';import {SITES,load,bucket,old,root} from './lib.mjs';
const orig=process.argv.includes('--original'),cfg=JSON.parse(fs.readFileSync(path.join(root,'config.json'),'utf8'));
const out=orig?path.join(root,'.check'):path.resolve(root,'..');
if(!orig&&/EXAMPLE/.test(JSON.stringify(cfg)))throw Error('config.json の EXAMPLE をGitHubのユーザー名に変えてください');
for(const s of Object.keys(SITES))fs.rmSync(path.join(out,s),{recursive:true,force:true});
for(const site of Object.keys(SITES)){
 const mod=await load(site),env={BUCKET:bucket(site)},url=orig?old(site):cfg.sites[site].url.replace(/\/$/,''),base=orig?'':new URL(url).pathname.replace(/\/$/,'');
 const slugs=fs.readdirSync(path.join(root,'content',site)).filter(f=>f.endsWith('.json')).map(f=>`/articles/${f.slice(0,-5)}.html`);
 const paths=new Set([...Object.keys(mod.FILES||mod.BASE),...Object.keys(mod.IMAGES||{}),...slugs,'/404.html']);paths.delete('/');
 for(const p of paths){
  const r=await mod.default.fetch(new Request(old(site)+p),env);
  if(r.status!==200&&p!=='/404.html')throw Error(`${site}${p}: ${r.status}`);
  let b=Buffer.from(await r.arrayBuffer());
  if(/\.(html|css|js|xml|txt)$/.test(p)){let t=b.toString('utf8');
   if(!orig){t=t.replaceAll(old(site),url);
    if(base&&p.endsWith('.html'))t=t.replace(/\b(href|src|action)=(["'])\/(?!\/)/g,`$1=$2${base}/`);
    if(base&&p.endsWith('.css'))t=t.replace(/url\((["']?)\/(?!\/)/g,`url($1${base}/`);
    const g=cfg.sites[site].googleVerification;if(p.endsWith('.html'))t=t.replace(/(<meta name="google-site-verification" content=")[^"]*/,(m,h)=>g?h+g:m)}
   b=Buffer.from(t)}
  const f=path.join(out,site,p);fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,b)}
 const st=path.join(root,'sites',site,'static');if(fs.existsSync(st))fs.cpSync(st,path.join(out,site),{recursive:true});
 console.log(site,paths.size,'ファイル');
}
fs.rmSync(path.join(root,'.tmp'),{recursive:true,force:true});
if(!orig)fs.writeFileSync(path.join(out,'robots.txt'),'User-agent: *\nAllow: /\n'+Object.values(cfg.sites).map(s=>`Sitemap: ${s.url.replace(/\/$/,'')}/sitemap.xml\n`).join(''));
