// 元のWorkerをそのまま読み込み、R2の代わりに content/ のJSONを使う
import fs from 'node:fs';import path from 'node:path';import {execFileSync} from 'node:child_process';import {pathToFileURL} from 'node:url';
export const root=path.resolve(import.meta.dirname,'..');
export const SITES={
 'ai-video-radar-jp':{build:'worker/build.py',prefix:'article/',ext:'',exports:'FILES,IMAGES,BASE,publish'},
 'kaori-no-komichi':{build:'build-worker.py',prefix:'articles/',ext:'.json',exports:'BASE,initial,normalize'}};
export const old=s=>`https://${s}.glossychasm4.chatgpt.site`;
export async function load(site){
 const c=SITES[site],tmp=path.join(root,'.tmp',site);
 fs.rmSync(tmp,{recursive:true,force:true});fs.cpSync(path.join(root,'sites',site),tmp,{recursive:true});
 execFileSync('python3',[c.build],{cwd:tmp});
 const f=path.join(tmp,'dist/server/index.mjs');
 fs.writeFileSync(f,fs.readFileSync(path.join(tmp,'dist/server/index.js'),'utf8')+`\nexport {${c.exports}};`);
 return import(pathToFileURL(f).href+'?'+Date.now());
}
export function bucket(site){
 const c=SITES[site],dir=path.join(root,'content',site);
 const file=k=>path.join(dir,k.slice(c.prefix.length,c.ext?-c.ext.length:undefined)+'.json');
 const meta=v=>site==='ai-video-radar-jp'?{...Object.fromEntries(['slug','title','summary','label','category','sourceDate','sourceName','sourceUrl','published','publishedAt'].map(k=>[k,v[k]])),...(v.image?{image:JSON.stringify(v.image)}:{}),...(v.sale?{sale:JSON.stringify(v.sale)}:{})}:{};
 return{
  async list(){return{truncated:false,objects:fs.readdirSync(dir).filter(f=>f.endsWith('.json')).map(f=>({key:c.prefix+f.slice(0,-5)+c.ext,customMetadata:meta(JSON.parse(fs.readFileSync(path.join(dir,f),'utf8')))}))}},
  async get(k){const f=file(k);if(!fs.existsSync(f))return null;const t=fs.readFileSync(f,'utf8');return{json:async()=>JSON.parse(t),text:async()=>t}},
  async put(k,v){const f=file(k);if(fs.existsSync(f))return null;fs.writeFileSync(f,JSON.stringify(JSON.parse(v),null,1)+'\n');return{key:k}}};
}
