import sys
from playwright.sync_api import sync_playwright
fs = '/home/claude/phoenix/qa/node_modules/@fontsource/'
css = ''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['bodoni-moda/500.css','bodoni-moda/600.css','cormorant-garamond/500.css','cormorant-garamond/600.css','cormorant-garamond/500-italic.css','jost/400.css','jost/500.css'])
logo = open('/home/claude/phoenix/out/upload/phoenix-logo-white.png','rb').read()
src, w, h, name = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
html = open(f'/home/claude/phoenix/out/preview/{src}').read().replace('</head>', css + '</head>')
open('/home/claude/phoenix/qa/qa-logo.html','w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h})
    def route(r):
        u = r.request.url
        if 'phoenix-logo-white.png' in u: return r.fulfill(status=200, body=logo, headers={'Content-Type':'image/png','Access-Control-Allow-Origin':'*'})
        if u.startswith('http'): return r.abort()
        return r.continue_()
    pg.route('**/*', route)
    pg.goto('file:///home/claude/phoenix/qa/qa-logo.html'); pg.wait_for_timeout(800)
    print(pg.evaluate("[...document.querySelectorAll('#phx .phx-logo')].map(e=>{const r=e.getBoundingClientRect();return [e.parentElement.className, Math.round(r.width), Math.round(r.height), getComputedStyle(e).backgroundColor, getComputedStyle(e).display]})"))
    for i, sel in enumerate(['.phx-brand', '.phx-loc', '.phx-photo', '.phx-voucher', '.phx-footlogo']):
        el = pg.query_selector(f'#phx {sel}')
        if el and el.is_visible():
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(200); el.screenshot(path=f'/home/claude/phoenix/qa/{name}-{i}.png')
    b.close()
