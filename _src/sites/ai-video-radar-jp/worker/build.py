import json, pathlib, shutil, re, runpy, base64
root=pathlib.Path('.')
data=runpy.run_path('build.py')
d=root/'dist'
for asset in (root/'assets').iterdir():
 if asset.is_file(): shutil.copy(asset,d/asset.name)
files={'/'+str(p.relative_to(d)):p.read_text() for p in d.rglob('*') if p.is_file() and p.suffix in ('.html','.css','.js','.svg','.txt','.xml') and 'server' not in p.parts}
files['/']=files['/index.html']
images={'/images/'+p.name:base64.b64encode(p.read_bytes()).decode('ascii') for p in (root/'assets'/'images').glob('*.webp')}
assert len(images)==4, 'expected 4 editorial images'
base=[dict(slug=a['slug'],title=a['title'],sourceUrl=a['url'],category=a['cat']) for a in data['articles']]
header=re.search(r'<header>.*?</header>',files['/'],re.S).group()
footer=re.search(r'<footer>.*?</footer>',files['/'],re.S).group()
prefix='\n'.join('const '+k+'='+json.dumps(v,ensure_ascii=False)+';' for k,v in dict(FILES=files,IMAGES=images,BASE=base,HEADER=header,FOOTER=footer,EDITORIAL_VOICE=data['DYNAMIC_VOICE'],ARTICLE_IMAGES=json.loads((root/'worker/article-images.json').read_text()),AFFILIATES=json.loads((root/'worker/affiliate-links.json').read_text()),OWNER_HASH=(root/'worker/owner-hash.txt').read_text().strip()).items())
shutil.rmtree(d);(d/'server').mkdir(parents=True)
(d/'server/index.js').write_text(prefix+'\n'+(root/'worker/main.mjs').read_text())
(d/'.openai').mkdir();shutil.copy(root/'.openai/hosting.json',d/'.openai/hosting.json')
