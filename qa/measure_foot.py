import sys
from playwright.sync_api import sync_playwright
fs = '/home/claude/phoenix/qa/node_modules/@fontsource/'
css = ''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['cormorant-garamond/500.css','cormorant-garamond/600.css','cormorant-garamond/500-italic.css','jost/400.css','jost/500.css','playfair-display/600.css'])
src = open('/home/claude/phoenix/out/preview/work.html').read()
open('/home/claude/phoenix/qa/qa-work.html','w').write(src.replace('</head>', css + '</head>'))
JS = """() => { const a=[...document.querySelectorAll('.phx-foot a[href^="mailto"]')][0]; const col=a.closest('.phx-footcol');
  const r=document.createRange(); r.selectNodeContents(a); const rects=r.getClientRects().length;
  const s=a.style.whiteSpace; a.style.whiteSpace='nowrap'; const natural=a.getBoundingClientRect().width; a.style.whiteSpace=s;
  const cols=[...document.querySelectorAll('.phx-foottop>div')].map(d=>Math.round(d.getBoundingClientRect().width));
  return {colW:Math.round(col.getBoundingClientRect().width), natural:Math.round(natural), lines:rects, cols} }"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.route('**/*', lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
    pg.goto('file:///home/claude/phoenix/qa/qa-work.html'); pg.wait_for_timeout(500)
    for w in [320,360,390,760,761,900,1100,1101,1180,1280,1440,1920]:
        pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(100)
        print(w, pg.evaluate(JS))
    b.close()
