import sys, glob, os
from playwright.sync_api import sync_playwright
src = open('/home/claude/phoenix/out/preview/book.html').read()
fs = '/home/claude/phoenix/qa/node_modules/@fontsource/'
css = ''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['bodoni-moda/500.css','bodoni-moda/600.css','bodoni-moda/700.css','cormorant-garamond/500.css','cormorant-garamond/600.css','cormorant-garamond/500-italic.css','jost/400.css','jost/500.css'])
css += '<style>#phx{--display:"Bodoni Moda",serif;--serif:"Cormorant Garamond",serif;--sans:"Jost",sans-serif}</style>'
html = src.replace('</head>', css + '</head>')
open('/home/claude/phoenix/qa/qa-book.html','w').write(html)
w, h, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
actions = sys.argv[4] if len(sys.argv) > 4 else ''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h})
    pg.route('**/*', lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file:///home/claude/phoenix/qa/qa-book.html'); pg.wait_for_timeout(600)
    if actions: pg.evaluate(actions); pg.wait_for_timeout(500)
    pg.screenshot(path=f'/home/claude/phoenix/qa/{name}.png', full_page=True)
    print('errors', errs, 'scrollW', pg.evaluate('document.documentElement.scrollWidth'), 'H', pg.evaluate('document.documentElement.scrollHeight'))
    b.close()
