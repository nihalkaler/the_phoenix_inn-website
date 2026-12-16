import sys; sys.path.insert(0,'/home/claude/phoenix/qa/xmas')
from themes import A,B,C,CARDS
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
html=open('/home/claude/phoenix/out/preview/index.html').read().replace('</head>',css+'</head>')
open('/home/claude/phoenix/qa/xmas/page.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,th in [('now',''),('A',A),('B',B),('C',C)]:
        for w,h,tag in [(1280,900,'d'),(390,844,'m')]:
            pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=2)
            pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/xmas/page.html'); pg.wait_for_timeout(600)
            pg.add_style_tag(content='html{scroll-behavior:auto!important} #phx .phx-top{position:static!important} #phx .phx-float{display:none!important}'+th+CARDS.get(k,''))
            pg.evaluate("document.querySelector('#phx .phx-tab[data-group=\"xmas\"]').click()"); pg.wait_for_timeout(200)
            pg.query_selector('#phx .phx-cards').screenshot(path=f'/home/claude/phoenix/qa/xmas/{k}-{tag}-cards.png')
            pg.evaluate("document.querySelector('#phx .phx-card[data-menu=\"festive\"]').click()"); pg.wait_for_timeout(300)
            if tag=='m': pg.evaluate("document.querySelectorAll('#phx-menu-festive .phx-fold')[1].click()"); pg.wait_for_timeout(200)
            pg.query_selector('#phx-menu-festive').screenshot(path=f'/home/claude/phoenix/qa/xmas/{k}-{tag}-panel.png')
            pg.close()
    b.close()
