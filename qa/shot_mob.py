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
src,w,h,prefix=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
html=open(f'/home/claude/phoenix/out/preview/{src}').read().replace('</head>',css+'</head>')
open('/home/claude/phoenix/qa/qa-mob.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=1)
    pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/qa-mob.html'); pg.wait_for_timeout(700)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.click('#phx .phx-burger'); pg.wait_for_timeout(200)
    pg.screenshot(path=f'{prefix}-nav.png', clip={'x':0,'y':0,'width':w,'height':min(h,620)})
    print('nav', pg.evaluate("[...document.querySelectorAll('#phx-nav a')].map(a=>{const r=a.getBoundingClientRect();return a.textContent+':'+Math.round(r.left)+','+Math.round(r.top)+','+Math.round(r.width)})"))
    pg.click('#phx .phx-burger')
    if src=='index.html':
        pg.evaluate("document.querySelector('#phx .phx-card[data-menu=\"main\"]').click()"); pg.wait_for_timeout(500)
        pg.evaluate("document.getElementById('phx-menu-main').scrollIntoView()"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{prefix}-menu.png')
        print('menu', pg.evaluate("(()=>{const p=document.getElementById('phx-menu-main');const r=p.getBoundingClientRect();const b=p.querySelector('.phx-pbody');const f=p.querySelector('.phx-filter');return {left:Math.round(r.left),width:Math.round(r.width),bodyH:Math.round(b.getBoundingClientRect().height),bodyScroll:b.scrollHeight,filterH:Math.round(f.getBoundingClientRect().height),filterScroll:f.scrollWidth,docW:document.documentElement.scrollWidth}})()"))
    b.close()
