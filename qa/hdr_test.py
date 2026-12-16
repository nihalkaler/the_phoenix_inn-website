from playwright.sync_api import sync_playwright
fs='/home/claude/phoenix/qa/node_modules/@fontsource/'
css=''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['cormorant-garamond/500.css','cormorant-garamond/600.css','jost/400.css','jost/500.css','playfair-display/600.css'])
files={'phoenix-logo-white.png':'out/upload/phoenix-logo-white.png','phoenix-sprig.png':'out/upload/phoenix-sprig.png','phoenix-pattern.png':'out/upload/phoenix-pattern.png'}
def route(r):
    u=r.request.url
    for k,v in files.items():
        if u.endswith(k): return r.fulfill(status=200, body=open('/home/claude/phoenix/'+v,'rb').read(), headers={'Content-Type':'image/png','Access-Control-Allow-Origin':'*'})
    if u.startswith('http'): return r.abort()
    return r.continue_()
html=open('/home/claude/phoenix/out/preview/index.html').read().replace('</head>',css+'</head>')
open('/home/claude/phoenix/qa/qa-hdr.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in [320,360,375,390,414,520,600,768,1024,1280]:
        pg=b.new_page(viewport={'width':w,'height':700}, device_scale_factor=2); pg.route('**/*',route)
        pg.goto('file:///home/claude/phoenix/qa/qa-hdr.html'); pg.wait_for_timeout(400)
        r=pg.evaluate("""(()=>{const q=s=>document.querySelector('#phx .phx-top '+s).getBoundingClientRect();const wr=q('>.phx-wrap'.slice(1)) ;
          const bar=document.querySelector('#phx .phx-top>.phx-wrap').getBoundingClientRect(); const br=q('.phx-brand b'), bt=q('.phx-btn'), bu=q('.phx-burger');
          const btn=document.querySelector('#phx .phx-top .phx-btn');
          return {bar:[Math.round(bar.left),Math.round(bar.right),Math.round(bar.height)], brandR:Math.round(br.right), brandW:Math.round(br.width), btn:[Math.round(bt.left),Math.round(bt.width),Math.round(bt.height)], burgerR:Math.round(bu.right), textR:(()=>{const b=document.querySelector('#phx .phx-brand b');const rg=document.createRange();rg.selectNodeContents(b);return Math.round(rg.getBoundingClientRect().right)})(), btnText: btn.innerText, overflow: document.documentElement.scrollWidth>innerWidth}})()""")
        print(w, r)
        if w in (320,360,375,1280): pg.screenshot(path=f'hdr-{w}.png', clip={'x':0,'y':0,'width':w,'height':80})
        pg.close()
    b.close()
