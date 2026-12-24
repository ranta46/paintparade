"""Build a portal copy of Paint Parade (CrazyGames etc.): no external links, no install prompt,
no share/challenge links to our own site, no manifest. Usage: python3 build_portal.py <out_dir>"""
import os, re, shutil, sys
src = os.path.join(os.path.dirname(__file__), '..')
out = sys.argv[1]
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
for f in ['icon-192.png', 'icon-180.png']:
    shutil.copy(os.path.join(src, f), out)
shutil.copytree(os.path.join(src, 'fonts'), os.path.join(out, 'fonts'))
h = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
def rep(old, new, count=1, regex=False):
    global h
    n = len(re.findall(old, h)) if regex else h.count(old)
    assert n >= 1, 'missing: ' + old[:60]
    h = re.sub(old, new, h) if regex else h.replace(old, new)
rep(r'<meta property="og:[^>]*>\n?', '', regex=True)
rep('<link rel="manifest" href="manifest.webmanifest">', '')
rep('<link rel="apple-touch-icon" href="icon-180.png?v=2">', '')
rep(r'<meta name="twitter:image"[^>]*>\n?', '', regex=True)
# body: no text selection (CrazyGames mobile rule)
rep('body{background:', 'body{-webkit-user-select:none;-moz-user-select:none;-ms-user-select:none;user-select:none;background:')
# no install prompt, no challenge/share links to our own site
rep("function installTip(){", "function installTip(){return '';")
rep('<div class="duo"><button class="btn b" data-a="share">Challenge a friend</button><button class="btn g" data-a="home">Home</button></div>',
    '<button class="btn g" data-a="home">Home</button>')
rep("const base='https://ranta46.github.io/paintparade/';", "const base='';")
rep("x.fillText('ranta46.github.io/paintparade',540,1230);", "")
rep("x.fillStyle=col;x.fillText('ranta46.github.io/paintparade',620,1230);", "")   # member card (M3)
rep(" Play free: https://ranta46.github.io/paintparade/?s=mcard", "")
# friend invite links point to our own site (12-25): hide the button, no URL
rep("const PP_URL='https://ranta46.github.io/paintparade/';", "const PP_URL='';")
rep('${(S.ch1||0)>=1?`<button class="tile" data-a="invite"', '${false?`<button class="tile" data-a="invite"')
# before/after picture card (12-25 03:41): no URL in the portal copy
rep("x.fillStyle='#ff4d5e';x.fillText('ranta46.github.io/paintparade',620,1240);", "")
rep(" Play free: https://ranta46.github.io/paintparade/?s=pic", "")
# Plink stickers (12-25 06:41): no URL in the portal copy
rep(" Help Plink paint Hue Town (free): https://ranta46.github.io/paintparade/?s=stk", "")
# challenge links are our own feature only
rep("function route(){", "function route(){return false;")
assert 'ranta46.github.io' not in h.split('</head>',1)[1].replace("track(",""), 'external link left'
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h)
print('ok', out)
