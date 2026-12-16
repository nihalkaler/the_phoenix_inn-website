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
open('/home/claude/phoenix/qa/qa-menus.html','w').write(html)
Q='/home/claude/phoenix/qa/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,tag in [(1280,900,'d'),(390,844,'m')]:
        pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=2)
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/qa-menus.html'); pg.wait_for_timeout(800)
        pg.add_style_tag(content='html{scroll-behavior:auto!important} #phx .phx-top{position:static!important}')
        pg.query_selector('#phx-menus .phx-cards').screenshot(path=f'{Q}new-{tag}-cards.png')
        pg.query_selector('#phx-whatson .phx-week').screenshot(path=f'{Q}new-{tag}-week.png')
        for mid in ['sandwiches','steak']:
            pg.evaluate(f"document.querySelector('#phx .phx-card[data-menu=\"{mid}\"]').click()"); pg.wait_for_timeout(400)
            pg.add_style_tag(content=f'#phx-menu-{mid} .phx-pbody{{max-height:none!important;overflow:visible!important}} #phx-menu-{mid} .phx-more{{display:none!important}} #phx-menu-{mid} .phx-pscroll::after,#phx-menu-{mid} .phx-pscroll::before{{display:none!important}} #phx-menu-{mid} .phx-pscroll{{-webkit-mask:none!important;mask:none!important}}')
            pg.wait_for_timeout(400)
            if tag=='m':  # open every fold-away section on the phone so the whole menu shows
                pg.evaluate(f"document.querySelectorAll('#phx-menu-{mid} .phx-sec.is-shut .phx-sechead, #phx-menu-{mid} .phx-sec.is-shut button').forEach(b=>b.click())"); pg.wait_for_timeout(300)
                pg.add_style_tag(content=f'#phx-menu-{mid} .phx-pbody{{max-height:none!important;overflow:visible!important}}')
            pg.query_selector(f'#phx-menu-{mid}').screenshot(path=f'{Q}new-{tag}-{mid}.png')
        # the What's on link opens Steak Night
        pg.evaluate("document.querySelectorAll('#phx .phx-close').forEach(c=>{if(c.offsetParent) c.click()})")
        pg.evaluate("document.querySelector('#phx-whatson .phx-daylink').click()"); pg.wait_for_timeout(500)
        print(tag, 'errors', errs, 'steak open:', pg.evaluate("!document.querySelector('#phx-menu-steak').hidden"), 'scrollW', pg.evaluate('document.documentElement.scrollWidth'))
        pg.close()
    b.close()
