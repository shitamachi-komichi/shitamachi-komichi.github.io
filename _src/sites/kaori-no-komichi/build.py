from pathlib import Path
import html,json
D=Path('dist')
ORIGIN='https://kaori-no-komichi.glossychasm4.chatgpt.site'
# Insert the Search Console verification content here after the owner obtains it.
GOOGLE_VERIFICATION='7x_GHih1USdBRV2L6N1jlvOR03BjHwPTcs08NF00pi0'
articles=[
dict(id='earl-grey-bath',cat='ニュース',date='2026.12.08',img=3,title='紅茶の香りを、湯気にのせて。アールグレイのバスボムが登場',desc='ベルガモットとタイム。紅茶から着想を得た香りが、夜のバスタイムへ。',source='PROMOTOOL 公式発表',url='https://www.promotool.jp/news-earl-grey-bath-bomb/',body=['香りのある暮らしに、紅茶の余韻を楽しむ新しい選択肢が加わりました。プロモツールは12月8日、天然精油で調香した「アールグレイ＆タイム ナチュラル」シリーズのバスボムを発売したと発表しました。','フランスの紅茶店で出会った茶葉の香りから着想を得たそうです。ベルガモットの柑橘の印象とタイムの植物らしい香りが重なる、ティーフローラルという調香が特徴です。すでに展開している香水やハンドクリームと同じ香りを、入浴用に仕立てています。','公式発表によれば、180gで税込2,200円。直営店と公式オンラインストアで販売されています。天然精油という表現はオーガニック認証を意味するものではないので、認証を重視する方は表示も確認してみてください。']),
dict(id='japanese-fragrance',cat='ニュース',date='2026.12.04',img=4,title='檜と抹茶、日本の美意識を香りに。IDÉEの新シリーズ',desc='木の香りと茶文化から生まれた、余白を楽しむルームフレグランス。',source='TS Aromatique 公式プレスリリース',url='https://prtimes.jp/main/html/rd/p/000000022.000124457.html',body=['インテリアブランドのIDÉEが、12月4日からルームフレグランス「さるべきにや」を展開。全６種のうち、調香デザイナー・齋藤智子氏が手がけたのは、檜をテーマとする「深山醸」と抹茶をテーマとする「螺旋」です。','慣れ親しんだ日本の植物や茶文化を、現代の住空間へとつなぐ試みです。香りを部屋の装飾として楽しむという視点からも、興味深いシリーズではないでしょうか。','発表時の価格は200mLで税込11,990円。原材料の詳細やオーガニック認証の有無、最新の在庫は販売元で確認してください。']),
dict(id='botanical-fragrance',cat='ニュース',date='2026.12.03',img=0,title='植物の香りが重なる、ロンハーマンの新しいフレグランス',desc='植物由来の天然香料を組み合わせた２種類のフレグランス。',source='Ron Herman 公式ニュース',url='https://ronherman.jp/news/4788',body=['Ron Herman Cosmeticsは12月4日より、植物から抽出した天然香料を重ねた２種類のボタニカルフレグランスを販売すると発表しました。','同ブランドは日々のセルフケアを楽しむライフスタイルを提案しており、今回の新作では肌にまとった後の香りの変化にも着目しています。香水を選ぶ際は、最初の印象だけでなく時間が経ったときの香りも楽しんでみたいですね。','ロンハーマンおよびRHCの各店、公式オンラインストアで展開されます。天然香料を使用していることと有機認証の取得は別のため、購入前に成分と認証表示をご確認ください。']),
dict(id='misia-hair-oil',cat='ニュース',date='2026.12.01',img=2,title='ローマンカモミールが香る、MISIAプロデュースのヘアオイル',desc='クロモジやゼラニウムなどの植物由来精油を香りに。',source='MISIA 公式サイト',url='https://www.misia.jp/news/18045',body=['12月1日、MISIAがプロデュースするヘアケアシリーズに「MCML Botanical Hair Oil」が登場したと発表されました。','ローマンカモミールを中心に、クロモジ、ゼラニウム、パチョリなどの植物由来精油をブレンドした香りが特徴。香りの構成に注目して選んでみるのも楽しそうです。','発表時の価格は税込3,800円。シャンプーバー、コンディショナーバーと組み合わせた数量限定ギフトセットも案内されています。']),
dict(id='organic-label',cat='オイル図鑑',date='2026.12.21',img=5,title='「オーガニック」と「ナチュラル」はどう違う？',desc='小さなボトルのラベルから、原料や認証を読み解くための最初の一歩。',source='COSMOS 公式認証ガイド',url='https://www.cosmos-standard.org/en/certification/cosmos-certification/',body=['植物由来、天然、オーガニック。似た言葉でも、同じ意味ではありません。商品を選ぶときには、宣伝文句だけでなく、全成分と認証マークを確認することが大切です。','化粧品の国際的な認証基準の一つであるCOSMOSには、COSMOS ORGANIC と COSMOS NATURAL という区分があります。前者には基準に沿った一定の有機原料比率が求められます。後者は自然由来の基準に関する区分です。','また、水や鉱物は有機農産物ではありません。そのため、製品全体の有機原料比率と、水・鉱物を除いた割合は異なる場合があります。ラベルに書かれた割合の対象も見てみましょう。']),
dict(id='oil-types',cat='オイル図鑑',date='2026.12.21',img=2,title='精油と植物オイル、まず知っておきたい違い',desc='香りを楽しむ精油と、植物の種子などから得られるオイルを区別して選びましょう。',source='',url='',body=['オイルという言葉には、用途や成分の異なるさまざまな製品が含まれます。精油は植物の香気成分を含む揮発性の濃縮物。ホホバ油やアルガン油などの植物オイルとは区別されます。','香りを選ぶなら芳香用か化粧品か、肌や髪に使うならその用途に適した商品表示があるかを確認しましょう。香りが好みでも、精油の原液を肌に塗ったり、飲んだりしないことが大切です。','ラベルでは植物名、原料、用途、使用上の注意に注目。初めは、用途と使用方法が明確な製品を少量から選んでみてください。']),
dict(id='lavender',cat='香りのある暮らし',date='2026.12.21',img=1,title='ラベンダーの香りと過ごす、静かな夕暮れ',desc='花の香りを暮らしの風景とともに楽しむ、季節の小さな提案。',source='',url='',body=['日が暮れて、照明を少し落とした部屋。そこにふんわりと花の香りがあるだけで、いつもの景色が少し違って見えるかもしれません。','ラベンダーは、花の柔らかさとハーブらしい青みを併せ持つ香りでおなじみです。同じ名前の香りでも植物の種類や製品によって印象が異なります。店頭で香りを比べてみるのも楽しい時間です。','まずはドライフラワーや市販の芳香用品など、使い方が明確なものから。香りの強さは好みや体調、同居する人やペットにも配慮して調整しましょう。']),
dict(id='scent-notes',cat='香りの小話',date='2026.12.21',img=3,title='香水には、時間によって変わる表情がある',desc='トップ、ミドル、ラスト。香りの移ろいを感じる小さな旅。',source='',url='',body=['香水を手に取ったとき、最初に感じる香りと、しばらく経ってから感じる香りは少し違うことがあります。香りを構成する成分の揮発性などによって、その印象は移ろいます。','香水の説明には、トップノート、ミドルノート、ラストノートという言葉がよく登場します。これは時間とともに目立つ香りの印象を捉えるための表現です。必ず同じ順序や時間で変化するわけではありません。','香水を選ぶ日は少しだけ時間に余裕を持って。ひと嗅ぎで決めるのではなく、時間が経ったときの印象にも耳を傾けてみてはいかがでしょう。'])
]
from editorial import EXPANDED, SOURCES
for a in articles:
    a['body']=EXPANDED[a['id']]
    a['sources']=SOURCES[a['id']]
cats=['すべて','ニュース','オイル図鑑','香りのある暮らし','香りの小話','セール情報']
def esc(t):return html.escape(t,quote=True)
def picture(i,cls=''):return f'<img class="{cls}" src="/assets/photo-{i}.jpg" alt="植物と香りをイメージした写真" loading="lazy">'
def header():return '''<header><div class="mast"><a class="brand" href="/" aria-label="香りの小径 ホーム"><span class="sprig">❧</span><span>香りの小径<small>KAORI NO KOMICHI</small></span></a><div class="mast-right">植物と香りのある暮らし <button id="search-toggle" aria-label="記事検索">⌕</button></div></div><nav><a href="/">ホーム</a>'''+''.join(f'<a href="/?cat={esc(c)}#articles">{esc(c)}</a>' for c in cats[1:])+'''</nav></header>'''
def footer():return '''<footer><a class="brand" href="/">香りの小径</a><p>植物の恵みを知り、香りを楽しむ。</p><div><a href="/about.html">このサイトについて・編集方針</a></div><small>© 2026 香りの小径</small></footer>'''
def base(title,desc,body,path='/',article=None):
    canonical=ORIGIN+path
    image=ORIGIN+'/assets/photo-'+str(article['img'] if article else 0)+'.jpg'
    schema={"@context":"https://schema.org","@type":"WebSite","name":"香りの小径","url":ORIGIN+"/","inLanguage":"ja"}
    if article:
        schema={"@context":"https://schema.org","@type":"Article","headline":article['title'],"description":article['desc'],"image":[image],"mainEntityOfPage":{"@type":"WebPage","@id":canonical},"inLanguage":"ja","publisher":{"@type":"Organization","name":"香りの小径","url":ORIGIN+"/"},"dateModified":"2026-12-21","datePublished":"2026-12-21","articleSection":article['cat']}
    elif path!='/':
        schema={"@context":"https://schema.org","@type":"AboutPage","name":title,"url":canonical,"inLanguage":"ja"}
    meta=f'<link rel="canonical" href="{esc(canonical)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:locale" content="ja_JP"><meta property="og:site_name" content="香りの小径"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canonical)}"><meta property="og:type" content="{"article" if article else "website"}"><meta property="og:image" content="{esc(image)}"><meta name="twitter:card" content="summary_large_image">'
    verify=f'<meta name="google-site-verification" content="{esc(GOOGLE_VERIFICATION)}">' if GOOGLE_VERIFICATION and path=='/' else ''
    structured=json.dumps(schema,ensure_ascii=False).replace('</','<\\/')
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#f8f5ed">{meta}{verify}<script type="application/ld+json">{structured}</script><link rel="stylesheet" href="/style.css"></head><body>{header()}{body}{footer()}<script src="/site.js"></script></body></html>'''

def card(a):return f'''<article class="card" data-cat="{esc(a['cat'])}" data-key="{esc(a['title']+' '+a['desc'])}"><a href="/articles/{a['id']}.html">{picture(a['img'])}<div class="metadata"><span>{esc(a['cat'])}</span><time>{a['date']}</time></div><h3>{esc(a['title'])}</h3><p>{esc(a['desc'])}</p></a></article>'''
special=articles[0]
main=f'''<main><section class="hero"><div class="hero-copy"><div class="eyebrow">植物と香りのウェブマガジン</div><h1>香りを知る。<br>暮らしを慈しむ。</h1><p>植物の恵み、世界の香り、新しい発見。<br>毎日を少し心地よくする、香りの便りをお届けします。</p><a class="primary" href="#articles">香りの世界を読む</a></div>{picture(0,'hero-img')}</section>
<section class="feature"><div class="section-heading"><div><div class="eyebrow">LATEST NEWS</div><h2>香りの新着便り</h2></div><a href="/?cat=ニュース#articles">ニュース一覧</a></div><div class="news-layout"><a class="lead" href="/articles/{special['id']}.html">{picture(3)}<div class="metadata"><span>新商品</span><time>{special['date']}</time></div><h2>{esc(special['title'])}</h2><p>{esc(special['desc'])}</p></a><div class="news-list">'''+''.join(f'''<a class="news-row" href="/articles/{a['id']}.html">{picture(a['img'])}<div><div class="metadata"><time>{a['date']}</time></div><h3>{esc(a['title'])}</h3><p>{esc(a['desc'])}</p></div></a>''' for a in articles[1:4])+'''</div></div></section>
<section class="explore"><div class="section-heading"><div><div class="eyebrow">EXPLORE</div><h2>香りの小径を歩く</h2></div></div><div class="topics">'''+''.join(f'''<a href="/?cat={esc(c)}#articles">{picture(i)}<div><h3>{c}</h3><p>{d}</p></div></a>''' for c,i,d in [('オイル図鑑',2,'植物オイルと精油を知る'),('香りのある暮らし',1,'季節と楽しむ香り'),('香りの小話',5,'香りにまつわる物語')])+'''</div></section>
<section id="articles" class="all"><div class="section-heading"><div><div class="eyebrow">JOURNAL</div><h2>記事を読む</h2></div></div><div class="filter-bar"><div id="filters" class="filters">'''+''.join(f'<button data-filter="{esc(c)}">{esc(c)}</button>' for c in cats)+'''</div><label class="search"><span>⌕</span><input id="search" type="search" placeholder="記事を検索" aria-label="記事を検索"></label></div><div id="cards" class="cards">'''+''.join(card(a) for a in sorted(articles,key=lambda a:a['date'],reverse=True))+'''</div><p id="empty" hidden>該当する記事はありません。新しい情報が入り次第、掲載します。</p></section></main>'''
(D/'index.html').write_text(base('香りの小径｜植物と香りのウェブマガジン','精油、植物オイル、オーガニック認証、香りの新商品ニュースを届ける自然派メディア。',main))
(D/'articles').mkdir(exist_ok=True)
for a in articles:
    source='<aside class="source"><strong>情報源・参考資料</strong>'+''.join(f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(name)}</a>' for name,url in a['sources'])+'</aside>'
    body=f'''<main class="article"><a class="back" href="/?cat={esc(a['cat'])}#articles">‹ {esc(a['cat'])}一覧</a><div class="metadata"><span>{esc(a['cat'])}</span><time>{a['date']}</time></div><h1>{esc(a['title'])}</h1><p class="intro">{esc(a['desc'])}</p>{picture(a['img'],'article-img')}<p class="image-note">イメージ写真（実際の商品写真ではありません）</p><div class="prose">'''+''.join(f'<h2>{esc(p[3:])}</h2>' if p.startswith('## ') else f'<p>{esc(p)}</p>' for p in a['body'])+f'''</div>{source}<section class="related"><h2>あわせて読みたい</h2><div class="cards">'''+''.join(card(b) for b in [x for x in articles if x['id']!=a['id']][:3])+'''</div></section></main>'''
    (D/'articles'/f'{a["id"]}.html').write_text(base(a['title']+'｜香りの小径',a['desc'],body,'/articles/'+a['id']+'.html',a))
(D/'about.html').write_text(base('このサイトについて｜香りの小径','香りの小径の編集方針', '''<main class="article"><h1>香りの小径について</h1><div class="prose"><p>香りの小径は、植物由来オイルや芳香製品、オーガニック認証、香りの文化を紹介する日本語ウェブメディアです。</p><h2>編集方針</h2><p>ニュースは公式発表を中心に、出典と発表日を示して紹介します。天然由来とオーガニック認証を混同せず、商品の効能や安全性を保証することはありません。記事は医療上の助言ではありません。製品の使用方法や注意事項はメーカーの表示をご確認ください。</p><h2>画像・広告について</h2><p>掲載画像はイメージであり、実際の商品写真ではありません。一部の記事に、楽天アフィリエイト広告を掲載しています。広告には「広告・PR」と表示し、リンク経由の購入により運営者が報酬を受け取る場合があります。</p></div></main>''', '/about.html'))

# Indexable, canonical public routes. Generate automatically with article content.
from xml.etree.ElementTree import Element, SubElement, ElementTree, register_namespace
ns='http://www.sitemaps.org/schemas/sitemap/0.9'
register_namespace('',ns)
root=Element('{'+ns+'}urlset')
for route in ['/','/about.html']+['/articles/'+a['id']+'.html' for a in articles]:
    u=SubElement(root,'{'+ns+'}url')
    SubElement(u,'{'+ns+'}loc').text=ORIGIN+route
ElementTree(root).write(D/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n',encoding='utf-8')
