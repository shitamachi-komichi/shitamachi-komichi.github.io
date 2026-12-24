const ORIGIN='https://kaori-no-komichi.glossychasm4.chatgpt.site';
const OWNER_HASH = '0000000000000000000000000000000000000000000000000000000000000000';
const encoder = new TextEncoder();
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const categories=['ニュース','オイル図鑑','香りのある暮らし','香りの小話','セール情報'];
const initial=Object.keys(BASE).filter(k=>k.startsWith('/articles/')&&k.endsWith('.html')).map(path=>{
  const h=BASE[path].text;const first=(re)=>h.match(re)?.[1]||'';
  return {slug:path.split('/').pop().replace('.html',''),title:first(/<h1>(.*?)<\/h1>/s),category:first(/<div class="metadata"><span>(.*?)<\/span>/),date:first(/<time>(.*?)<\/time>/),modified:first(/"dateModified":\s*"(\d{4}-\d{2}-\d{2})"/),source:first(/<aside class="source">.*?<a href="([^"]+)"/s),path};
});
// 画像は https のURLか、このサイト内の /images/… を使える
const imgUrl=v=>typeof v==='string'&&/^\/(?:images|assets)\/[a-z0-9.-]+\.(jpg|png|webp)$/.test(v)?v:https(v);
const imgKinds=['official','reference','image'];
// 公式チャンネルのYouTube動画（任意）。本文の最後に埋め込む
function cleanVideo(v){if(!v||typeof v.id!=='string'||!/^[A-Za-z0-9_-]{11}$/.test(v.id)||!plain(v.title,150)||!plain(v.channel,80)||(v.note&&!plain(v.note,80)))throw Error('Video requires id (11 characters), title and channel.');return {id:v.id,title:v.title,channel:v.channel,...(v.note?{note:v.note}:{}),...(v.vertical?{vertical:true}:{})}}
function cleanImage(i){if(!i||!imgUrl(i.url)||!plain(i.credit,160)||!plain(i.permission,250)||!https(i.permission_url)||!plain(i.alt,120)||!imgKinds.includes(i.kind))throw Error('Image requires url, alt, kind (official/reference/image), credit, permission and permission URL.');return {url:imgUrl(i.url),alt:i.alt,kind:i.kind,credit:i.credit,permission:i.permission,permission_url:https(i.permission_url)}}
const isDate=v=>/^\d{4}-\d{2}-\d{2}$/.test(v||'');
const dot=d=>String(d||'').replaceAll('-','.');
const dates=a=>'<time datetime="'+esc(a.published)+'">'+esc(dot(a.published))+' 掲載</time>'+(a.sourceDate?'<time class="announced" datetime="'+esc(a.sourceDate)+'">'+esc(dot(a.sourceDate))+' 発表</time>':'');
const plain=(v,max)=>typeof v==='string'&&v.trim().length>0&&v.length<=max;
function https(v){try{const u=new URL(v);return u.protocol==='https:'&&!u.username&&!u.password&&u.href.length<1600?u.href:''}catch{return ''}}
function reply(body,type='text/html; charset=utf-8',status=200){return new Response(body,{status,headers:{'content-type':type,'cache-control':'public, max-age=0, must-revalidate','x-content-type-options':'nosniff'}})}
function json(body,status=200){return new Response(JSON.stringify(body),{status,headers:{'content-type':'application/json; charset=utf-8','cache-control':'no-store'}})}
function serveBase(path){const a=BASE[path];if(!a)return null;return reply(a.base64?Uint8Array.from(atob(a.base64),c=>c.charCodeAt(0)):a.text,a.type)}
async function records(env){
  if(!env.BUCKET) throw Error('Article storage unavailable');
  const out=[];let cursor;
  do{const p=await env.BUCKET.list({prefix:'articles/',include:['customMetadata'],limit:1000,...(cursor?{cursor}:{})});for(const o of p.objects){if(o.customMetadata?.summary){try{out.push(JSON.parse(o.customMetadata.summary));continue}catch{}}const f=await env.BUCKET.get(o.key);if(f){const v=await f.json();out.push({slug:v.slug,title:v.title,category:v.category,summary:v.summary,published:v.published,sourceDate:v.sourceDate,updated:v.updated,updatedAt:v.updatedAt,source:v.sources[0].url,image:v.image})}}cursor=p.truncated?p.cursor:undefined}while(cursor);
  return out.sort((a,b)=>b.published.localeCompare(a.published)||(b.sourceDate||'').localeCompare(a.sourceDate||'')||b.slug.localeCompare(a.slug));
}
async function getArticle(env,slug){const o=await env.BUCKET.get('articles/'+slug+'.json');return o?await o.json():null}
const articlePath=a=>'/articles/'+a.slug+'.html';
function normalize(a){
  if(!a||!plain(a.slug,80)||! /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(a.slug)||!plain(a.title,160)||!categories.includes(a.category)||!plain(a.summary,240)||!plain(a.body,16000)||!/^\d{4}-\d{2}-\d{2}$/.test(a.published)||!Number.isFinite(Date.parse(a.published))||new Date(a.published).toISOString().slice(0,10)!==a.published)throw Error('slug, title, category, summary, body, published are required.');
  if(initial.some(x=>x.slug===a.slug))throw Error('Existing editorial article cannot be overwritten.');
  if(!Array.isArray(a.sources)||a.sources.length<1||a.sources.length>8)throw Error('At least one source is required.');
  const sources=a.sources.map(s=>{if(!plain(s.label,120)||!https(s.url))throw Error('Each source needs a label and HTTPS URL.');return {label:s.label,url:https(s.url)}});
  const image=a.image?cleanImage(a.image):null;const image2=a.image2?cleanImage(a.image2):null;
  return {slug:a.slug,title:a.title,category:a.category,summary:a.summary,body:a.body,published:a.published,sourceDate:isDate(a.sourceDate)?a.sourceDate:null,sources,image,...(image2?{image2}:{}),...(a.video?{video:cleanVideo(a.video)}:{})};
}
function imageFor(a){return a.image?.url||'/assets/photo-'+(a.category==='オイル図鑑'?2:a.category==='香りのある暮らし'?1:a.category==='香りの小話'?5:3)+'.jpg'}
function newCard(a){return '<article class="card" data-cat="'+esc(a.category)+'" data-key="'+esc(a.title+' '+a.summary)+'"><a href="'+articlePath(a)+'"><img src="'+esc(imageFor(a))+'" alt="'+esc(a.image?.alt||'香りをイメージした画像')+'" loading="lazy" referrerpolicy="no-referrer"><div class="metadata"><span>'+esc(a.category)+'</span>'+dates(a)+'</div><h3>'+esc(a.title)+'</h3><p>'+esc(a.summary)+'</p></a></article>'}
function newsRow(a){return '<a class="news-row" href="'+articlePath(a)+'"><img src="'+esc(imageFor(a))+'" alt="'+esc(a.image?.alt||'香りをイメージした画像')+'" loading="lazy" referrerpolicy="no-referrer"><div><div class="metadata">'+dates(a)+'</div><h3>'+esc(a.title)+'</h3><p>'+esc(a.summary)+'</p></div></a>'}
function recentUpdates(items){
  const latest=[...items.map(a=>({...a,displayDate:a.published})),...initial.map(a=>({...a,displayDate:a.modified||a.date.replaceAll('.','-')}))]
    .sort((a,b)=>b.displayDate.localeCompare(a.displayDate)||(b.updatedAt||'').localeCompare(a.updatedAt||'')).slice(0,6);
  return '<section class="recent-updates" id="recent-updates" aria-labelledby="recent-title"><div class="section-heading"><h2 id="recent-title">最近の更新</h2><a href="/#articles">すべての記事</a></div><ul class="update-list">'+latest.map(a=>'<li><a href="'+esc(a.path||articlePath(a))+'"><div class="update-meta"><time datetime="'+esc(a.displayDate)+'">'+esc(a.displayDate.replaceAll('-','.'))+'</time><span class="update-category">'+esc(a.category)+'</span></div><span class="update-title">'+esc(a.title)+'</span></a></li>').join('')+'</ul></section>';
}
function renderHome(items){
  let h=BASE['/index.html'].text.replace('<!--RECENT_UPDATES-->',()=>recentUpdates(items));
  if(!items.length)return h.replace('<!--NEWS-->','');
  h=h.replace('<div id="cards" class="cards">','<div id="cards" class="cards">'+items.map(newCard).join(''));
  const news=items.filter(x=>['ニュース','セール情報'].includes(x.category));
  const n=news[0];
  const lead=n?'<a class="lead" href="'+articlePath(n)+'"><img src="'+esc(imageFor(n))+'" alt="'+esc(n.image?.alt||'香りをイメージした画像')+'" referrerpolicy="no-referrer"><div class="metadata"><span>'+esc(n.category)+'</span>'+dates(n)+'</div><h2>'+esc(n.title)+'</h2><p>'+esc(n.summary)+'</p></a><div class="news-list">'+news.slice(1,6).map(newsRow).join('')+'</div>':'';
  h=h.replace('<!--NEWS-->',()=>lead);
  return h;
}
// 同じカテゴリーを優先し、この記事の次に並ぶものから3本選ぶ（毎回同じ3本にならない）
function related(a,all){const k=all.findIndex(x=>x.slug===a.slug),o=[...all.slice(k+1),...all.slice(0,Math.max(k,0))].filter(x=>x.slug!==a.slug);return [...o.filter(x=>x.category===a.category),...o.filter(x=>x.category!==a.category)].slice(0,3)}
// セールの記事が1本もない間は「セール情報」の入口を隠す
function tidy(h,items){return items.some(x=>x.category==='セール情報')?h:h.replace(/<a href="[^"]*cat=セール情報#articles">セール情報<\/a>/g,'').replace('<button data-filter="セール情報">セール情報</button>','')}
function articleHtml(a,existing){
  const title=esc(a.title)+'｜香りの小径';const path=articlePath(a);const canonical=ORIGIN+path;
  const videoFigure=v=>'<figure class="inline-figure video-figure'+(v.vertical?' vertical':'')+'"><div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/'+esc(v.id)+'" title="'+esc(v.title)+'" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; web-share" allowfullscreen></iframe></div><figcaption><span>公式動画'+(v.note?'（'+esc(v.note)+'）':'')+'：'+esc(v.title)+'</span><a href="https://www.youtube.com/watch?v='+esc(v.id)+'" target="_blank" rel="noopener noreferrer">'+esc(v.channel)+' / YouTubeで見る</a></figcaption></figure>';
  const figure=i=>'<figure class="inline-figure"><img class="article-img" src="'+esc(i.url)+'" alt="'+esc(i.alt)+'" loading="lazy" referrerpolicy="no-referrer"><figcaption><span>'+(i.kind==='official'?'公式写真：':i.kind==='reference'?'参考画像（商品の写真ではありません）：':'イメージ画像（実際の商品ではありません）：')+esc(i.alt)+'</span><a href="'+esc(i.permission_url)+'" target="_blank" rel="noopener noreferrer">'+esc(i.credit)+' / '+esc(i.permission)+'</a></figcaption></figure>';
  const photo=a.image?figure(a.image):'<figure class="inline-figure"><img class="article-img" src="'+esc(imageFor(a))+'" alt="香りをイメージした画像" loading="lazy"><figcaption>イメージ画像（実際の商品ではありません）</figcaption></figure>';
  // Headings are line-based: both compact "## title\nbody" and blank-line
  // separated articles must render the actual body as normal paragraphs.
  const paragraphs=[];
  let pending=[];
  const flush=()=>{if(pending.length){paragraphs.push(pending.join('\n'));pending=[]}};
  for(const line of a.body.replace(/\r\n?/g,'\n').split('\n')){
    if(/^##[ \t]+\S/.test(line)){flush();paragraphs.push('## '+line.replace(/^##[ \t]+/,'').trim());}
    else if(!line.trim()){flush();}
    else pending.push(line);
  }
  flush();
  const insertAt=paragraphs.findIndex((p,i)=>i>=1&&!p.startsWith('## '));
  const second=paragraphs.map((p,i)=>i).filter(i=>!paragraphs[i].startsWith('## '))[2];
  const body=paragraphs.map((p,i)=>(p.startsWith('## ')?'<h2>'+esc(p.slice(3))+'</h2>':'<p>'+esc(p).replaceAll('\n','<br>')+'</p>')+(i===(insertAt<0?0:insertAt)?photo:'')+(a.image2&&i===second?figure(a.image2):'')).join('')+(a.video?videoFigure(a.video):'');
  const citations=a.sources.map(s=>'<a href="'+esc(s.url)+'" target="_blank" rel="noopener noreferrer">'+esc(s.label)+'</a>').join('');
  const base=BASE['/about.html'].text;const header=base.slice(base.indexOf('<body>')+6,base.indexOf('<main'));
  const footer=base.slice(base.indexOf('<footer>'));
  const ld=JSON.stringify({'@context':'https://schema.org','@type':'Article',headline:a.title,description:a.summary,datePublished:a.published,dateModified:a.updated||a.published,image:[imageFor(a).startsWith('/')?ORIGIN+imageFor(a):imageFor(a)],mainEntityOfPage:canonical,publisher:{'@type':'Organization',name:'香りの小径',url:ORIGIN+'/'},inLanguage:'ja'}).replaceAll('<','\\u003c');
  return '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title><meta name="description" content="'+esc(a.summary)+'"><link rel="canonical" href="'+canonical+'"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:title" content="'+title+'"><meta property="og:description" content="'+esc(a.summary)+'"><meta property="og:image" content="'+esc(imageFor(a).startsWith('/')?ORIGIN+imageFor(a):imageFor(a))+'"><meta property="og:type" content="article"><meta property="og:url" content="'+canonical+'"><script type="application/ld+json">'+ld+'</script><link rel="stylesheet" href="/style.css?v=3"></head><body>'+header+'<main class="article"><a class="back" href="/?cat='+encodeURIComponent(a.category)+'#articles">'+esc(a.category)+'一覧</a><div class="metadata"><span>'+esc(a.category)+'</span>'+dates(a)+'</div><h1>'+esc(a.title)+'</h1><p class="intro">'+esc(a.summary)+'</p>'+(AFFILIATES[a.slug]?'<p class="affiliate-disclosure">広告：この記事にはアフィリエイトリンクを含みます。</p>':'')+'<div class="prose">'+body+'</div><aside class="source"><strong>情報源・参考資料</strong>'+citations+'</aside>'+(AFFILIATES[a.slug]||'')+'<div class="related"><h2>あわせて読みたい</h2><div class="cards">'+related(a,existing).map(newCard).join('')+'</div><a href="/#articles">すべての記事を読む</a></div></main>'+footer;
}
const schema={type:'object',additionalProperties:false,required:['slug','title','category','summary','body','published','sources'],properties:{slug:{type:'string',description:'短いユニークなASCII slug'},title:{type:'string'},category:{type:'string',enum:categories},summary:{type:'string'},body:{type:'string',description:'日本語の本文、300〜500字目安。小見出しは## 、段落間に空行。短い段落と要点重視。'},published:{type:'string',description:'サイト掲載日YYYY-MM-DD'},sourceDate:{type:'string',description:'公式発表日YYYY-MM-DD'},sources:{type:'array',items:{type:'object',required:['label','url'],properties:{label:{type:'string'},url:{type:'string'}}}},video:{type:'object',required:['id','title','channel'],properties:{id:{type:'string',description:'公式チャンネルのYouTube動画ID（11文字）'},title:{type:'string'},channel:{type:'string'},note:{type:'string'},vertical:{type:'boolean'}}},image:{type:'object',required:['url','alt','kind','credit','permission','permission_url'],properties:{url:{type:'string',description:'/images/ファイル名.jpg（static/images/ に保存）か https のURL'},alt:{type:'string',description:'何が写っているか。日本語'},kind:{type:'string',enum:imgKinds,description:'official=公式の商品写真、reference=植物などの参考画像、image=イメージ画像'},credit:{type:'string'},permission:{type:'string'},permission_url:{type:'string'}}},image2:{type:'object',required:['url','alt','kind','credit','permission','permission_url'],properties:{url:{type:'string',description:'/images/ファイル名.jpg（static/images/ に保存）か https のURL'},alt:{type:'string',description:'何が写っているか。日本語'},kind:{type:'string',enum:imgKinds,description:'official=公式の商品写真、reference=植物などの参考画像、image=イメージ画像'},credit:{type:'string'},permission:{type:'string'},permission_url:{type:'string'}}}}};
const toolList=[
{name:'list_articles',description:'香りの小径の公開記事一覧。初期記事も含めて重複を確認する。',inputSchema:{type:'object',properties:{}}},
{name:'get_article',description:'保存した記事の詳細と出典・画像許可情報を読み出す。',inputSchema:{type:'object',required:['slug'],properties:{slug:{type:'string'}}}},
{name:'publish_article',description:'所有者専用。検証済みの新記事を永続ストレージに追加し、サイトへ即座に掲載する。既存記事は変更せず、同一出典・slugの重複を回避する。',inputSchema:schema},
{name:'check_update_writer',description:'所有者専用。更新用ストレージに非公開の確認用ファイルを書き、読み戻して消す。公開記事は変更しない。',inputSchema:{type:'object',properties:{}}}
];
async function owner(request){
  const e=request.headers.get('oai-authenticated-user-email');if(!e)return false;
  const hash=await crypto.subtle.digest('SHA-256',encoder.encode(e.trim().toLowerCase()));
  return Array.from(new Uint8Array(hash),x=>x.toString(16).padStart(2,'0')).join('')===OWNER_HASH;
}
function block(data,isError=false){return {content:[{type:'text',text:JSON.stringify(data)}],...(isError?{isError:true}:{})}}
async function handleMcp(request,env){
  const r=await request.json();const id=r.id??null;
  const done=result=>json({jsonrpc:'2.0',id,result});
  if(r.method==='server/discover')return done({supportedVersions:['2026-07-28'],capabilities:{tools:{}}});
  if(r.method==='initialize')return done({protocolVersion:r.params?.protocolVersion||'2025-03-26',capabilities:{tools:{}},serverInfo:{name:'kaori-no-komichi',version:'1.0.0'}});
  if(r.method==='notifications/initialized')return new Response(null,{status:202});
  if(r.method==='ping')return done({});
  if(r.method==='tools/list')return done({tools:toolList});
  if(r.method!=='tools/call')return json({jsonrpc:'2.0',id,error:{code:-32601,message:'Method not found'}});
  try{
    const name=r.params?.name,a=r.params?.arguments||{};
    if(name==='list_articles')return done(block({articles:[...await records(env),...initial],countInitial:initial.length}));
    if(name==='get_article'){const x=await getArticle(env,a.slug);if(x)return done(block(x));const y=initial.find(x=>x.slug===a.slug);return done(block(y||{error:'Not found'},!y))}
    if(!await owner(request)) return done(block({error:'Only the verified Site owner can update content.'},true));
    if(name==='check_update_writer'){const key='checks/'+crypto.randomUUID();await env.BUCKET.put(key,'ok');const o=await env.BUCKET.get(key);const ok=o&&await o.text()==='ok';await env.BUCKET.delete(key);return done(block({write_verified:!!ok,read_verified:!!ok,published_content_unchanged:true},!ok))}
    if(name==='publish_article'){
      const value={...normalize(a),updatedAt:new Date().toISOString()};
      const existing=await records(env);
      const normalizeUrl=u=>{try{const p=new URL(u);p.hash='';p.search='';return p.href.replace(/\/$/,'')}catch{return u}};
      const urls=new Set([...existing.flatMap(x=>x.source?[normalizeUrl(x.source)]:[]),...initial.map(x=>normalizeUrl(x.source||''))]);
      if(existing.some(x=>x.slug===value.slug)||urls.has(normalizeUrl(value.sources[0].url)))return done(block({status:'duplicate',slug:value.slug}));
      const summary={slug:value.slug,title:value.title,category:value.category,summary:value.summary,published:value.published,sourceDate:value.sourceDate,updatedAt:value.updatedAt,source:value.sources[0].url,image:value.image};
      const write=await env.BUCKET.put('articles/'+value.slug+'.json',JSON.stringify(value),{httpMetadata:{contentType:'application/json'},customMetadata:encoder.encode(JSON.stringify(summary)).length<1750?{summary:JSON.stringify(summary)}:{},onlyIf:{etagDoesNotMatch:'*'}});
      if(!write)return done(block({status:'duplicate',slug:value.slug}));
      const saved=await getArticle(env,value.slug);if(saved?.title!==value.title)throw Error('Read-back verification failed');
      return done(block({status:'published',url:ORIGIN+articlePath(value),slug:value.slug}));
    }
    return done(block({error:'Unknown tool'},true));
  }catch(e){return done(block({error:e.message},true))}
}
export default {async fetch(request,env){
  const path=new URL(request.url).pathname;
  if(path==='/mcp'&&request.method==='POST')return handleMcp(request,env);
  if(!['GET','HEAD'].includes(request.method))return new Response('Method not allowed',{status:405});
  try{
    if(path==='/'||path==='/index.html'){const items=await records(env);return reply(tidy(renderHome(items),items))}
    if(path==='/sitemap.xml'){const items=await records(env);const original=BASE[path].text;const added=items.map(a=>'<url><loc>'+esc(ORIGIN+articlePath(a))+'</loc><lastmod>'+esc(a.updated||a.published)+'</lastmod></url>').join('');return reply(original.replace('</urlset>',added+'</urlset>'),'application/xml; charset=utf-8')}
    if(path==='/about.html')return reply(tidy(BASE[path].text,await records(env)));
    const base=serveBase(path);if(base)return base;
    const match=path.match(/^\/articles\/([a-z0-9-]+)\.html$/);if(match){const a=await getArticle(env,match[1]);if(a){const items=await records(env);return reply(tidy(articleHtml(a,items),items))}}
    return reply('ページが見つかりません。','text/plain; charset=utf-8',404);
  }catch(e){
    // Never make the existing publication disappear if storage briefly fails.
    if(path==='/'||path==='/index.html')return reply(renderHome([]));
    const base=serveBase(path);if(base)return base;
    return reply('一時的に記事を取得できませんでした。','text/plain; charset=utf-8',503)
  }
}};
