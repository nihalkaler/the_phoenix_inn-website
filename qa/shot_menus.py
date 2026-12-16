import sys
from playwright.sync_api import sync_playwright
fs='/home/claude/phoenix/qa/node_modules/@fontsource/'
css=''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['bodoni-moda/600.css','bodoni-moda/700.css','cormorant-garamond/500.css','cormorant-garamond/600.css','cormorant-garamond/500-italic.css','jost/400.css','jost/500.css','playfair-display/600.css','cinzel/600.css','old-standard-tt/400.css','old-standard-tt/400-italic.css'])
files={'phoenix-logo-white.png':'out/upload/phoenix-logo-white.png','phoenix-sprig.png':'out/upload/phoenix-sprig.png','phoenix-pattern.png':'out/upload/phoenix-pattern.png'}
def route(r):
    u=r.request.url
    for k,v in files.items():
        if u.endswith(k): return r.fulfill(status=200, body=open('/home/claude/phoenix/'+v,'rb').read(), headers={'Content-Type':'image/png','Access-Control-Allow-Origin':'*'})
    if u.startswith('http'): return r.abort()
    return r.continue_()
w,h=int(sys.argv[1]),int(sys.argv[2]); ids=sys.argv[3].split(','); prefix=sys.argv[4]
html=open('/home/claude/phoenix/out/preview/index.html').read().replace('</head>',css+'</head>')
open('/home/claude/phoenix/qa/qa-menus.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=2)
    pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/qa-menus.html'); pg.wait_for_timeout(700)
    pg.add_style_tag(content='html{scroll-behavior:auto!important} #phx .phx-top{position:static!important} #phx .phx-float{display:none!important}')
    for mid in ids:
        pg.evaluate(f"(()=>{{const c=document.querySelector('#phx .phx-card[data-menu=\"{mid}\"]'); if(c.closest('[hidden]')){{}} document.querySelectorAll('#phx .phx-tab').forEach(t=>{{if(t.dataset.group===c.dataset.group) t.click()}}); c.click();}})()"); pg.wait_for_timeout(400)
        el=pg.query_selector(f'#phx-menu-{mid}')
        el.screenshot(path=f'{prefix}-{mid}.png')
    b.close()
