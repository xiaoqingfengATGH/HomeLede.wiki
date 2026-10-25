"""Build an offline manual from the canonical Wiki pages; no duplicate prose source.
Dependencies: python -m pip install Markdown Pillow
Usage: python maintenance/homepublish/build_manual.py OUTPUT_DIRECTORY
"""
from pathlib import Path
import base64, hashlib, html, json, re, sys, zipfile
import markdown
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
PAGES = ['HomePublish-家庭服务直连发布', 'HomePublish-主路由配置', 'HomePublish-从路由与旁路由配置', 'HomePublish-RDP远程桌面共入口', 'HomePublish-日常管理与故障排查']
WIKI = 'https://github.com/xiaoqingfengATGH/HomeLede/wiki/'
RAW = 'https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/'

def build(output):
    output.mkdir(parents=True, exist_ok=True)
    assets = set()
    chapters = []
    for i, name in enumerate(PAGES):
        text = (ROOT / (name + '.md')).read_text(encoding='utf-8')
        body = markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])
        for j, page in enumerate(PAGES):
            body = body.replace('href="' + WIKI + page + '"', f'href="#chapter-{j}"')
        def embed(m):
            url = html.unescape(m.group(1))
            if not url.startswith(RAW):
                raise ValueError('Unexpected image source: ' + url)
            rel = url[len(RAW):]
            path = (ROOT / rel).resolve()
            if not path.is_file() and rel.startswith('images/'):
                path = (ROOT / 'images/homepublish/screenshots' / Path(rel).name).resolve()
            assert path.is_relative_to(ROOT) and path.is_file(), rel
            with Image.open(path) as image:
                image.verify()
            assets.add(str(path.relative_to(ROOT)).replace('\\', '/'))
            return 'src="data:image/png;base64,' + base64.b64encode(path.read_bytes()).decode('ascii') + '"'
        body = re.sub(r'src="([^"]+)"', embed, body)
        chapters.append(f'<section id="chapter-{i}">{body}</section>')
    nav = ' · '.join(f'<a href="#chapter-{i}">{html.escape(name)}</a>' for i, name in enumerate(PAGES))
    css = 'body{max-width:1100px;margin:30px auto;padding:0 24px;font:16px/1.8 system-ui,sans-serif;color:#18294f}img{max-width:100%;height:auto}table{border-collapse:collapse;display:block;overflow:auto}td,th{border:1px solid #ccd5e0;padding:10px}pre{overflow:auto;background:#eef2f8;padding:16px}section{margin:48px 0}a{overflow-wrap:anywhere}'
    result = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>HomePublish 用户手册</title><style>' + css + '</style><nav>' + nav + '</nav>' + ''.join(chapters) + '</html>'
    assert not re.search(r'src="https?://', result), 'Unresolved external image resource'
    manual = output / 'HomePublish-用户手册.html'
    manual.write_text(result, encoding='utf-8')
    package = output / 'HomePublish-离线手册.zip'
    with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(manual, manual.name)
        for name in PAGES:
            z.write(ROOT / (name + '.md'), name + '.md')
        for rel in sorted(assets):
            z.write(ROOT / rel, rel)
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None
    report = {'pages': len(PAGES), 'unique_images': len(assets), 'html': str(manual), 'zip': str(package), 'zip_crc': 'PASS', 'embedded_assets': 'PASS', 'html_sha256': hashlib.sha256(manual.read_bytes()).hexdigest()}
    (output / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python maintenance/homepublish/build_manual.py OUTPUT_DIRECTORY')
    build(Path(sys.argv[1]).resolve())
