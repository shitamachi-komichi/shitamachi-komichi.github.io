from pathlib import Path
import json,base64
root=Path('site-base')
assets={}
for file in sorted(root.rglob('*')):
    if file.is_file():
        route='/'+file.relative_to(root).as_posix()
        mime={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.jpg':'image/jpeg','.xml':'application/xml; charset=utf-8','.txt':'text/plain; charset=utf-8'}.get(file.suffix,'application/octet-stream')
        assets[route]={'type':mime,'base64':base64.b64encode(file.read_bytes()).decode()} if file.suffix == '.jpg' else {'type':mime,'text':file.read_text()}
out=Path('dist/server')
out.mkdir(parents=True,exist_ok=True)
manifest=Path('dist/.openai');manifest.mkdir(parents=True,exist_ok=True)
(manifest/'hosting.json').write_bytes(Path('.openai/hosting.json').read_bytes())
affiliates={p.stem:p.read_text() for p in Path('worker/affiliates').glob('*.html')}
(out/'index.js').write_text('const AFFILIATES = '+json.dumps(affiliates,ensure_ascii=False)+';\n'+'const BASE = '+json.dumps(assets,ensure_ascii=False)+';\n'+Path('worker/index.js').read_text())
