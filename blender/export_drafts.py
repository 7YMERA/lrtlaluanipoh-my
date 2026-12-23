"""Export draft models from stations.js to blender/draft/*.glb.
Run from blender/:  pip install playwright && playwright install chromium && python3 export_drafts.py ["Station Name"]"""
import base64, sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files']); g = b.new_page(); g.goto((here / 'draft.html').as_uri()); g.evaluate("document.fonts.load('700 20px Zilla')")
    for n in g.evaluate('names'):
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        f = here / 'draft' / (n.lower().replace(' ', '-') + '.glb'); f.parent.mkdir(exist_ok=True)
        f.write_bytes(base64.b64decode(g.evaluate('n=>ex(n)', n))); print(f.name)
