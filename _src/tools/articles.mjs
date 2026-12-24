// node tools/articles.mjs list <site>
// node tools/articles.mjs add <site> <記事.json> [--no-image]   元サイトと同じ入力検査・重複検査をして content/ に保存
import fs from 'node:fs';import path from 'node:path';import {load,bucket,root,SITES} from './lib.mjs';
const [cmd,site,file,opt]=process.argv.slice(2);if(!SITES[site])throw Error('サイト名: '+Object.keys(SITES).join(', '));
const mod=await load(site),env={BUCKET:bucket(site)};
const res=await mod.default.fetch(new Request('https://x.invalid/mcp',{method:'POST',body:JSON.stringify({jsonrpc:'2.0',id:1,method:'tools/call',params:{name:'list_articles'}})}),env);
const list=JSON.parse((await res.json()).result.content[0].text).articles;
if(cmd==='list')for(const a of list)console.log([a.published||a.date||'',a.slug,a.title,a.sourceUrl||a.source||''].join('\t'));
else if(cmd==='add'){const a=JSON.parse(fs.readFileSync(file,'utf8'));
 if(site==='ai-video-radar-jp'&&!a.image&&opt!=='--no-image')throw Error('image がありません。video を付けた記事にも、一覧用の写真が必要です（_src/rules/ai-video-radar-jp.md の「公式の画像と動画」）。どうしても見つからないときだけ、最後に --no-image を付けて実行します。');
 if(site==='ai-video-radar-jp')console.log(JSON.stringify(await mod.publish(a,env).then(({status,slug})=>({status,slug}))));
 else{if(!a.image&&opt!=='--no-image')throw Error('image がありません。PR TIMESの同じ発表を探して商品写真を付けてください（_src/rules/kaori-no-komichi.md の「画像」）。公式写真も植物の写真も使えないと確かめたときだけ、最後に --no-image を付けて実行します。');
  const v={...mod.normalize(a),updatedAt:new Date().toISOString()},n=u=>{try{const p=new URL(u);p.hash=p.search='';return p.href.replace(/\/$/,'')}catch{return u}};
  const dup=list.some(x=>x.slug===v.slug||x.title===v.title||n(x.source)===n(v.sources[0].url));
  if(!dup)await env.BUCKET.put('articles/'+v.slug+'.json',JSON.stringify(v));console.log(JSON.stringify({status:dup?'duplicate':'published',slug:v.slug}))}}
else throw Error('list または add を指定');
fs.rmSync(path.join(root,'.tmp'),{recursive:true,force:true});
