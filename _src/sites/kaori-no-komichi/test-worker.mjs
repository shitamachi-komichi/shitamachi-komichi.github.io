import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
const hash=createHash('sha256').update('test-user-1@example.invalid').digest('hex');
const source=(await readFile('dist/server/index.js','utf8')).replace(/const OWNER_HASH = '[a-f0-9]{64}';/,"const OWNER_HASH = '"+hash+"';");
const w=(await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'))).default;
const objects=new Map();
const bucket={
 async list({prefix}){return {objects:[...objects].filter(([k])=>k.startsWith(prefix)).map(([key,o])=>({key,customMetadata:o.meta})),truncated:false}},
 async get(k){const o=objects.get(k);return o?{json:async()=>JSON.parse(o.data),text:async()=>o.data}:null},
 async put(k,data,opts){if(opts?.onlyIf&&objects.has(k))return null;objects.set(k,{data,meta:opts?.customMetadata});return {key:k}},
 async delete(k){objects.delete(k)}
};
const env={BUCKET:bucket};
const url='https://kaori-no-komichi.glossychasm4.chatgpt.site';
const req=async(path)=>w.fetch(new Request(url+path),env);
const call=async(name,args={},email)=>{const headers={'content-type':'application/json'};if(email)headers['oai-authenticated-user-email']=email;return (await (await w.fetch(new Request(url+'/mcp',{method:'POST',headers,body:JSON.stringify({jsonrpc:'2.0',id:1,method:'tools/call',params:{name,arguments:args}})}),env)).json()).result};
const initial=await call('list_articles');assert.equal(JSON.parse(initial.content[0].text).articles.length,8);
const initialHome=await (await req('/')).text();
assert.match(initialHome,/google-site-verification/);
assert.match(initialHome,/<h2 id="recent-title">最近の更新<\/h2>/);
assert.match(initialHome,/<section class="recent-updates"[\s\S]*?オイル図鑑[\s\S]*?香りの小話[\s\S]*?<\/section>/);
assert.ok(initialHome.indexOf('id="recent-updates"')<initialHome.indexOf('class="feature"'));
assert.match(await (await req('/sitemap.xml')).text(),/earl-grey-bath/);
assert.equal((await req('/assets/photo-1.jpg')).headers.get('content-type'),'image/jpeg');
assert.equal((await call('check_update_writer')).isError,true);
assert.equal(JSON.parse((await call('check_update_writer',{},'test-user-1@example.invalid')).content[0].text).write_verified,true);
const a={slug:'test-article',title:'テスト記事',category:'ニュース',summary:'確認用の見出し',body:'## 検証\n\n本文です。',published:'2026-12-21',sources:[{label:'Test',url:'https://example.test/news'}]};
assert.equal((await call('publish_article',a,'test-user-2@example.invalid')).isError,true);
const saved=JSON.parse((await call('publish_article',a,'test-user-1@example.invalid')).content[0].text);assert.equal(saved.status,'published');
assert.match(await (await req('/')).text(),/テスト記事/);
assert.match(await (await req('/sitemap.xml')).text(),/test-article.html/);
assert.match(await (await req('/articles/test-article.html')).text(),/<h2>検証<\/h2><p>本文です。<\/p>/);
const compact={...a,slug:'test-compact',title:'見出しと本文の間に空行がない記事',body:'## 最初の見出し\n通常の本文です。\nもう一行です。\n\n## 次の見出し\n次の本文。',sources:[{label:'Test',url:'https://example.test/compact'}]};
// Simulate a previously stored article, rather than re-publishing or modifying it.
objects.set('articles/test-compact.json',{data:JSON.stringify(compact)});
const compactHtml=await (await req('/articles/test-compact.html')).text();
assert.match(compactHtml,/<h2>最初の見出し<\/h2><p>通常の本文です。<br>もう一行です。<\/p>/);
assert.match(compactHtml,/<h2>次の見出し<\/h2><p>次の本文。<\/p>/);
assert.match(compactHtml,/<p>通常の本文です。[\s\S]*?<figure class="inline-figure">/);
objects.delete('articles/test-compact.json');
assert.equal(JSON.parse((await call('publish_article',a,'test-user-1@example.invalid')).content[0].text).status,'duplicate');
assert.equal((await req('/articles/earl-grey-bath.html')).status,200);
const sponsored=await (await req('/articles/oil-types.html')).text();
assert.match(sponsored,/この記事にはアフィリエイトリンクを含みます/);
assert.equal((sponsored.match(/https:\/\/hb\.afl\.rakuten\.co\.jp\/ichiba\/5b43cfc9\.7fc2ae9c\.5b43cfca\.6a6c95e8\//g)||[]).length,4);
assert.match(sponsored,/楽天で購入/);
assert.match(sponsored,/<div class="prose">[\s\S]*?<figure class="inline-figure">[\s\S]*?USDA-NRCS PLANTS Database/);
for(const item of ['botanical-fragrance','earl-grey-bath','japanese-fragrance','lavender','misia-hair-oil','oil-types','organic-label','scent-notes']){
 const article=await (await req('/articles/'+item+'.html')).text();
 assert.match(article,/<div class="prose">[\s\S]*?<figure class="inline-figure">/);
 const body=article.match(/<div class="prose">([\s\S]*?)<\/div>/)[1].replace(/<figure[^>]*>[\s\S]*?<\/figure>/,'').replace(/<[^>]+>/g,'');
 assert.ok(body.length<600);
}
assert.match(await (await req('/articles/test-article.html')).text(),/<figure class="inline-figure">/);
assert.match(sponsored,/掲載時点（2026年12月21日）/);
const guide={...a,slug:'test-guide',title:'非ニュース記事の更新テスト',category:'香りの小話',published:'2026-12-22',sources:[{label:'Test',url:'https://example.test/guide'}]};
assert.equal(JSON.parse((await call('publish_article',guide,'test-user-1@example.invalid')).content[0].text).status,'published');
const home=await (await req('/')).text();
const recent=home.match(/<section class="recent-updates"[\s\S]*?<\/section>/)[0];
assert.match(recent,/<li><a href="\/articles\/test-guide.html">[\s\S]*?2026.12.22[\s\S]*?香りの小話[\s\S]*?非ニュース記事の更新テスト/);
assert.ok(recent.indexOf('test-guide.html')<recent.indexOf('test-article.html'));
assert.equal((recent.match(/<li>/g)||[]).length,6);
assert.match(await (await w.fetch(new Request(url+'/'),{})).text(),/最近の更新/);
assert.match(home,/<a class="lead" href="\/articles\/test-article.html"/);
console.log('Initial pages, verification tag, article persistence, duplicate prevention, writer authorization, sitemap, assets, article readback validated.');
