import html, json
from runpy import run_path
_voice_data=run_path("editorial_voice.py")
VOICE=_voice_data["VOICE"]
DYNAMIC_VOICE=_voice_data["DYNAMIC_VOICE"]
from pathlib import Path
from xml.sax.saxutils import escape
from datetime import date
D=Path('dist'); D.mkdir(exist_ok=True)
ORIGIN='https://ai-video-radar-jp.glossychasm4.chatgpt.site'
TODAY='2026-12-21'
articles=[
 dict(slug='worldcrafter-fast',cat='研究・新モデル',date='2026-12-17',date_label='12月17日 発表',title='WorldCrafter-Fast、長時間の映像世界を評価するWBench-Longで首位と報告',sub='Tencent ARCなどの研究チームが、映像世界の一貫性に挑むモデルについてベンチマーク結果を公開。',tag='WORLDCRAFTER',theme='violet',src='TencentARC / GitHub',url='https://github.com/TencentARC/WorldCrafter',body=[('新しい研究の動き','Tencent ARCと北京大学の研究者によるWorldCrafterの公式リポジトリでは、12月17日にWorldCrafter-Fastが、17の重み公開型ワールドモデルを対象としたWBench-Longで首位になったと報告されています。'),('注目する理由','長い映像では、画面の構造や背景の一貫性を保つことが難しい課題のひとつです。この研究は、3Dを意識した記憶によって映像世界の整合性を高めようとするアプローチです。'),('確認しておきたい点','ベンチマーク上の成績は開発チームの報告に基づくもので、一般的な動画生成サービスで同じ結果が得られるとは限りません。商用サービスでの提供状況や料金、生成時間は別途確認が必要です。')]),
 dict(slug='diffusers-js',cat='ツール',date='2026-12-15',date_label='12月15日 発表',title='Hugging Face、ブラウザー向け生成AIライブラリ「Diffusers.js」を発表',sub='WebGPUを使い、画像・短い動画・音楽の生成をブラウザー内で扱うプレビュー版。',tag='DIFFUSERS.JS',theme='blue',src='Hugging Face 公式ブログ',url='https://huggingface.co/blog/diffusersjs',body=[('ブラウザーで動く生成AI','Hugging Faceは12月15日、WebGPUを利用して拡散モデルを実行するJavaScriptライブラリのプレビューを発表しました。対応するモデル群には、動画生成のWan 2.1も含まれています。'),('利用時の注意','プレビュー段階のため、仕様が変更される可能性があります。記事ではChromeやEdgeなどの対応ブラウザーが案内されており、最初は大容量のモデルデータをダウンロードする必要があると説明されています。')]),
 dict(slug='sana-video-25',cat='研究・新モデル',date='2026-12',date_label='12月 発表',title='SANA-Video 2.5、音声と同期する動画モデルを公開',sub='NVIDIAの研究リポジトリで、テキストから768pの映像とステレオ音声を生成するモデルが案内された。',tag='SANA-VIDEO 2.5',theme='green',src='NVlabs / GitHub',url='https://github.com/NVlabs/Sana',body=[('公開された内容','NVlabsのSANA公式リポジトリでは、2026年12月にSANA-Video 2.5を公開したことが記されています。テキストから768pの動画と同期したステレオ音声を生成するモデルで、学習・推論コードとモデルが案内されています。'),('注目する理由','動画と音声をまとめて生成する研究が進むなか、映像だけでなく音との整合性も重要な比較項目になります。実用上の品質、必要な計算資源、利用条件は個別に確認したいところです。')]),
 dict(slug='happywan',cat='研究・新モデル',date='2026-12-07',date_label='12月7日 発表',title='AlibabaがHappyWanを発表、45秒の一括生成をアピール',sub='映像制作の長尺化を見据え、参照画像や編集機能にも対応する次世代モデル。',tag='HAPPYWAN',theme='amber',src='Alibaba Cloud 公式YouTube',url='https://www.youtube.com/watch?v=-WJvhER4bxs',body=[('発表の概要','Alibaba Cloudは12月7日の公式紹介動画で、HappyWanが最大45秒の映像生成に対応すると説明しました。複数の参照素材を用いた一貫性のある映像制作や、特定箇所の編集にも重点を置いています。'),('利用者の視点','長尺生成は短い映像を何度もつなぎ合わせる手間を減らせる可能性があります。一方で、提供サービスごとの最大秒数や出力品質、料金は異なることがあるため、契約前に提供元の表記を確認しましょう。')]),
 dict(slug='vidu-s3',cat='研究・新モデル',date='2026-12-03',date_label='12月3日 論文公開',title='Vidu S3、リアルタイム映像編集とゲーム世界の生成を研究',sub='キャラクターとの対話、映像編集、ゲーム向けストリーミング映像を扱うモデル群。',tag='VIDU S3',theme='pink',src='Hugging Face Papers / 著者投稿',url='https://huggingface.co/papers/2612.05429',body=[('研究の概要','Vidu S3の論文は、キャラクターとの対話、映像の編集、ゲーム向けのリアルタイム映像生成をそれぞれ扱うモデル群を紹介しています。著者らは1080pのリアルタイム出力を報告しています。'),('どこに注目するか','動画を生成してから編集する従来の流れに加え、映像の進行中に内容を変えるインタラクティブな制作が研究されています。論文での性能主張と、一般向けサービスの動作環境・利用条件は区別して確認する必要があります。')]),
 dict(slug='ltx-desktop',cat='ツール',date=TODAY,date_label='12月21日 確認',title='LTX Desktop、ローカル生成向けデスクトップアプリに注目',sub='オープンソースの映像制作アプリ。現在はベータ版。',tag='LTX DESKTOP',theme='blue',src='Lightricks / GitHub',url='https://github.com/Lightricks/LTX-Desktop/',body=[('アプリの特徴','LTX DesktopはLTXモデルを用いて、対応するPCでテキストや画像、音声を入力に映像を作るためのデスクトップアプリです。公式リポジトリによれば、編集機能や生成キューも備えています。'),('ベータ版である点に注意','現在ベータ版として案内されており、仕様が変わる可能性があります。対応するOSやハードウェア、必要な空き容量、モデルの利用条件などを公式の導入資料で確認しましょう。')]),
 dict(slug='compare-video-cost',cat='料金・ガイド',date=TODAY,date_label='12月21日 掲載',title='動画生成AIの料金を比較するなら「1分あたりの実質コスト」を見る',sub='月額やクレジット数だけでは分からない、比較時のポイントを整理。',tag='COST GUIDE',theme='green',src=None,url=None,body=[('同じ条件にそろえる','解像度や生成秒数、モデル、生成モードが異なると単純な金額比較はできません。まずは使いたい画質と秒数をそろえ、実際に消費するクレジットや料金を確認します。'),('再生成も考える','たとえば10秒の生成に100円かかり、満足するまで平均2回生成する場合、採用した動画10秒あたりの費用は200円、1分あたりは1,200円となります。これは架空の例で、特定サービスの価格ではありません。'),('無制限プランは条件を確認','対象モデル、秒数、画質、混雑時の優先度、商用利用の条件、契約の更新価格に注目しましょう。販売ページの最新条件も確認することをおすすめします。')])
]
for a in articles:
 a.update(VOICE[a['slug']])
# dates not exact if only month known
def h(x): return html.escape(x,quote=True)
def head(title,desc,path,extra=''):
 return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{h(title)}</title><meta name="description" content="{h(desc)}"><meta name="robots" content="index,follow"><meta name='impact-site-verification' value='58e1d7d2-ed4a-4443-9691-131f44b9d45d'><meta name="google-site-verification" content="7x_GHih1USdBRV2L6N1jlvOR03BjHwPTcs08NF00pi0" /><link rel="canonical" href="{ORIGIN}{path}"><meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:url" content="{ORIGIN}{path}"><meta property="og:locale" content="ja_JP"><link rel="stylesheet" href="/style.css?v=7"><link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">{extra}</head>'''
header='''<header><div class="top wrap"><a class="brand" href="/"><span class="mark"><i></i><i></i><i></i></span><span>下町AI映像レーダー<small>SHITAMACHI AI VIDEO RADAR</small></span></a><a class="about-link" href="/about.html">このメディアについて</a></div><nav class="nav wrap" aria-label="主要ナビゲーション"><a href="/">ホーム</a><a href="/?category=研究・新モデル">研究・新モデル</a><a href="/?category=ツール">ツール</a><a href="/?category=料金・ガイド">料金・ガイド</a><a href="/developer-notes.html">開発者の小話</a></nav></header>'''
footer='''<footer><div class="wrap foot"><div><strong>下町AI映像レーダー</strong><p>動画生成AI専門ニュースメディア</p></div><div><a href="/about.html">編集方針</a><a href="/about.html#affiliate">広告・アフィリエイト方針</a><span>© 2026 下町AI映像レーダー</span></div></div></footer>'''
def image_kind(cat):
 return {'研究・新モデル':'research','ツール':'video','料金・ガイド':'pricing'}.get(cat,'video')
ART=json.loads(Path('worker/article-images.json').read_text())
def visual(a,hero=False):
 if a['slug'] in ART:
  i=ART[a['slug']]
  return f'<div class="editorial-photo {"hero-photo" if hero else ""}"><img src="{h(i["url"])}" alt="{h(i["alt"])}" {"fetchpriority=high" if hero else "loading=lazy"} width="836" height="470"><span class="photo-label">{h(a["tag"])}</span><span class="photo-credit">{"イメージ写真" if i["kind"]=="photo" else "公式素材"}</span></div>'
 if a['slug']=='ltx-desktop':
  return '<div class="editorial-photo official-photo"><img src="https://github.com/Lightricks/LTX-Desktop/raw/main/images/home-dark.webp" alt="LTX Desktopの公式ホーム画面" loading="lazy" referrerpolicy="no-referrer"><span class="photo-credit">公式素材</span></div>'
 kind=image_kind(a['cat'])
 return f'<div class="editorial-photo {"hero-photo" if hero else ""}"><img src="/images/{kind}.webp" alt="記事のテーマを表すAI生成イメージ" {"fetchpriority=high" if hero else "loading=lazy"} width="836" height="470"><span class="photo-label">{h(a["tag"])}</span><span class="photo-credit">AIイメージ</span></div>'
VIDEOS=json.loads(Path('worker/article-videos.json').read_text())
def inline_figure(a):
 v=VIDEOS.get(a['slug'])
 if v:
  return f'<figure class="article-figure video-figure"><div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{h(v["id"])}" title="{h(v["title"])}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; web-share" allowfullscreen></iframe></div><figcaption>公式動画：{h(v["channel"])} / <a href="https://www.youtube.com/watch?v={h(v["id"])}" target="_blank" rel="noopener noreferrer">YouTubeで見る</a></figcaption></figure>'
 if a['slug']=='ltx-desktop':
  cap='画像：Lightricks / <a href="https://github.com/Lightricks/LTX-Desktop/blob/main/LICENSE.txt" target="_blank" rel="noopener noreferrer">Apache-2.0</a> · <a href="https://github.com/Lightricks/LTX-Desktop/blob/main/README.md" target="_blank" rel="noopener noreferrer">公式画像の掲載元</a>'
 elif a['slug'] in ART:
  i=ART[a['slug']]
  cap=('イメージ写真（紹介するモデルの出力ではありません）：'+h(i['alt'])+' / ' if i['kind']=='photo' else '画像：')+h(i['credit'])+f' · <a href="{h(i["rightsUrl"])}" target="_blank" rel="noopener noreferrer">{h(i["rights"])}</a>'
 else:
  cap='編集部のAIイメージ（実際の出力ではありません）。'
  if a['url']: cap+=f' <a href="{h(a["url"])}" target="_blank" rel="noopener noreferrer">公式発表・資料を見る</a>'
 return f'<figure class="article-figure">{visual(a,True)}<figcaption>{cap}</figcaption></figure>'
def article_sections(a):
 return ''.join(f'<h2>{h(t)}</h2><p>{h(p)}</p>'+ (inline_figure(a) if i==0 else '') for i,(t,p) in enumerate(a['body']))
def card(a,lead=False):
 return f'''<article class="story {'lead' if lead else ''}" data-category="{h(a['cat'])}" data-search="{h(a['title']+' '+a['sub']+' '+a['tag'])}"><a href="/articles/{a['slug']}.html">{visual(a,lead)}<div class="content"><div class="meta"><span class="category">{h(a['cat'])}</span> <span>{h(a['date_label'])}</span></div><h{2 if lead else 3}>{h(a['title'])}</h{2 if lead else 3}><p>{h(a['sub'])}</p><span class="source">{h(a['src'] or '編集部ガイド')}</span></div></a></article>'''
lead=articles[0]
site_desc='大手が見逃しがちな動画生成AIの新モデル、研究、制作ツール、料金情報を日本語で紹介する専門ニュースメディア。'
homepage=head('下町AI映像レーダー｜動画生成AI専門ニュース',site_desc,'/')+f'''<body>{header}<main class="wrap"><section class="intro"><div><span class="eyebrow">動画生成AI専門メディア</span><h1>まだ知られていない、<br>次の動画生成AIを。</h1><p>海外の新モデル・研究・サービスから、映像クリエイターに役立つ情報を厳選。</p></div><div class="date"><span>最終更新</span><strong>2026.12.21</strong></div></section><section class="top-section"><div class="section-title"><h2>注目のニュース</h2><span>一次情報からピックアップ</span></div><div class="featured">{card(lead,True)}<aside class="brief"><h2>いま注目のトピック</h2>{''.join(f'<a href="/articles/{a["slug"]}.html"><span class="category">{h(a["cat"])}</span><strong>{h(a["title"])}</strong><small>{h(a["date_label"])}</small></a>' for a in articles[1:4])}</aside></div></section><section class="developer-notes" id="developer-notes"><div class="notes-head"><h2>AI開発者の小話</h2><a href="/developer-notes.html">すべての小話</a></div><div class="notes-list" id="notes-list"><p class="notes-empty">開発者の興味深いエピソードを、随時お届けします。</p></div></section><section id="latest"><div class="section-title"><h2>ニュース・ガイド一覧</h2><label class="search"><span aria-hidden="true">⌕</span><input type="search" id="search" placeholder="記事・モデル名で検索" aria-label="記事・モデル名で検索"></label></div><div class="filters"><button data-filter="all" class="active" aria-pressed="true">すべて</button><button data-filter="研究・新モデル" aria-pressed="false">研究・新モデル</button><button data-filter="ツール" aria-pressed="false">ツール</button><button data-filter="料金・ガイド" aria-pressed="false">料金・ガイド</button></div><p id="empty" hidden>一致する記事はありません。</p><div class="stories" id="stories">{''.join(card(a) for a in articles)}</div></section></main>{footer}<script src="/app.js?v=2" defer></script><script src="/sale.js?v=1" defer></script></body></html>'''
(D/'index.html').write_text(homepage)
(D/'articles').mkdir(exist_ok=True)
for a in articles:
 path=f'/articles/{a["slug"]}.html'
 structured={'@context':'https://schema.org','@type':'NewsArticle' if a['src'] else 'Article','headline':a['title'],'description':a['sub'],'datePublished':TODAY,'dateModified':TODAY,'author':{'@type':'Organization','name':'下町AI映像レーダー編集部'},'publisher':{'@type':'Organization','name':'下町AI映像レーダー'},'mainEntityOfPage':ORIGIN+path,'image':('https://github.com/Lightricks/LTX-Desktop/raw/main/images/home-dark.webp' if a['slug']=='ltx-desktop' else ORIGIN+ART[a['slug']]['url'])}
 extra=f'<script type="application/ld+json">{json.dumps(structured,ensure_ascii=False)}</script><meta property="og:type" content="article"><meta property="og:image" content="{h(structured["image"])}"><meta name="twitter:card" content="summary_large_image">'
 page=head(a['title']+'｜下町AI映像レーダー',a['sub'],path,extra)+f'''<body>{header}<main class="wrap article-page"><a class="back" href="/">ホーム / ニュース一覧</a><article><div class="meta"><span class="category">{h(a['cat'])}</span><time datetime="{TODAY}">2026年12月21日 掲載</time></div><h1>{h(a['title'])}</h1><p class="dek">{h(a['sub'])}</p><div class="article-body"><p class="byline">下町AI映像レーダー編集部 · {h(a['date_label'])}</p>{article_sections(a)}{f'<div class="sourcebox"><strong>一次情報・出典</strong><a href="{h(a["url"])}" target="_blank" rel="noopener noreferrer">{h(a["src"])}</a><small>発表元の資料をもとにした話だよ。編集部が自分で試した結果じゃねえからな、そこは頼むよ。</small></div>' if a["url"] else '<div class="sourcebox"><strong>編集部ガイド</strong><small>ここで出した金額は、比べ方を見せるための仮の数字だよ。本当のお代とは別の話だからな。</small></div>'}</div></article><section class="related"><h2>関連記事</h2><div class="stories">{''.join(card(x) for x in [x for x in articles if x!=a][:3])}</div></section></main>{footer}</body></html>'''
 (D/'articles'/f'{a["slug"]}.html').write_text(page)
(D/'about.html').write_text(head('編集方針｜下町AI映像レーダー',site_desc,'/about.html')+f'''<body>{header}<main class="wrap article-page"><a class="back" href="/">ホーム</a><h1>このメディアについて</h1><div class="article-body"><p>下町AI映像レーダーは、動画生成AIに特化した日本語のニュースメディアです。海外で公開された研究、新興モデル、制作ツール、料金と利用条件などの情報を取り上げます。</p><h2>編集方針</h2><p>原則として公式発表、開発元の資料、論文など一次情報を確認し、出典を記事に記載します。発表元の性能主張は第三者による検証結果と区別します。記事作成にはAIを活用しています。記事は親しみやすい架空の語り手による読み物形式で、実在の人物の発言や体験談を掲載しているものではありません。実際に試用していないサービスを実体験として紹介することはありません。</p><h2>掲載画像について</h2><p>利用条件を確認できた公式素材は出典とともに掲載します。公式チャンネルが公開している動画は、YouTubeの埋め込み機能で掲載します。公式素材を使えない記事には、内容に近い写真を「イメージ写真」、AIで作った画像を「AIイメージ」と表示して載せ、実際のモデル出力・実機画像とは区別します。</p><h2>料金情報について</h2><p>料金やプランは変更される可能性があります。確認できた内容は確認時点を明記し、未確認の数値は記載しません。</p><h2 id="affiliate">広告・アフィリエイト方針</h2><p>当メディアでは運営費のため、一部の記事にアフィリエイト広告を掲載しています。広告リンク経由の契約などにより、運営者が報酬を受け取る場合があります。広告を含む記事では、その旨を記事内に明示します。公式情報の出典リンクと広告リンクは区別し、提携の有無によって記事の評価や掲載内容を変更しません。</p><h2>プライバシー</h2><p>記事の閲覧や検索に、このサイト独自のアカウント登録は不要です。サイト内検索は閲覧中の端末で行います。外部リンク先やホスティング事業者では、それぞれの規約やプライバシーポリシーが適用されます。</p></div></main>{footer}</body></html>''')
(D/'developer-notes.html').write_text(head('AI開発者の小話｜下町AI映像レーダー','AIの開発者や研究者の発想、試行錯誤、研究の裏側を紹介するミニコラム。','/developer-notes.html')+f'''<body>{header}<main class="wrap article-page notes-archive"><a class="back" href="/">ホーム</a><h1>AI開発者の小話</h1><p class="dek">開発者や研究者の発想、試行錯誤、研究の裏側を伝えるミニコラム。</p><div class="notes-list" id="notes-list"><p class="notes-empty">開発者の興味深いエピソードを、随時お届けします。</p></div></main>{footer}</body></html>''')
(D/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
urls=['/','/about.html','/developer-notes.html']+[f'/articles/{a["slug"]}.html' for a in articles]
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{escape(ORIGIN+p)}</loc><lastmod>{TODAY}</lastmod></url>' for p in urls)+'</urlset>')
