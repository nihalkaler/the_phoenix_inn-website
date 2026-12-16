from playwright.sync_api import sync_playwright
exec(open('/home/claude/phoenix/qa/shot_new.py').read().split("html=open")[0])
pages={'home':'index.html','book':'book.html','work':'work.html','privacy':'privacy.html'}
import os
for k,f in pages.items():
    src='/home/claude/phoenix/out/preview/'+f
    if not os.path.exists(src): print('missing',src); continue
    open(f'/home/claude/phoenix/qa/hdr/p-{k}.html','w').write(open(src).read().replace('</head>',css+'</head>'))
FIT="""()=>{const t=document.querySelector('#phx .phx-top>.phx-wrap');const b=t.querySelector('.phx-brand b').getBoundingClientRect();const btn=t.querySelector('.phx-btn').getBoundingClientRect();const bg=t.querySelector('.phx-burger').getBoundingClientRect();const r=t.getBoundingClientRect();
 return {gapNameBtn:Math.round(btn.left-b.right),rightEdge:Math.round(r.right-bg.right),btnH:Math.round(btn.height),oneLine:Math.round(btn.height)<46&&Math.abs(btn.top-bg.top)<6,h:Math.round(document.querySelector('#phx .phx-top').getBoundingClientRect().height),scrollW:document.documentElement.scrollWidth}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in pages:
        for w in [1440,1280,1024,800,761,760,600,430,390,375,360,340,320]:
            pg=b.new_page(viewport={'width':w,'height':800})
            pg.route('**/*',route); pg.goto(f'file:///home/claude/phoenix/qa/hdr/p-{k}.html'); pg.wait_for_timeout(400)
            r=pg.evaluate(FIT)
            flag='' if r['gapNameBtn']>=8 and r['oneLine'] and r['scrollW']<=w else '  <-- CHECK'
            if k=='home' or flag: print(k,w,r,flag)
            pg.close()
    # screenshots: computer + phone, closed and open
    for w,h,tag in [(1280,560,'d'),(390,620,'m')]:
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
        pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/hdr/p-home.html'); pg.wait_for_timeout(600)
        pg.add_style_tag(content='#phx .phx-hero{background:linear-gradient(180deg,#6a5a52,#3b2d34)!important}#phx .phx-hero img{display:none!important}')
        pg.screenshot(path=f'/home/claude/phoenix/qa/hdr/dark-{tag}-closed.png',clip={'x':0,'y':0,'width':w,'height':140})
        pg.click('#phx .phx-burger'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/home/claude/phoenix/qa/hdr/dark-{tag}-open.png',clip={'x':0,'y':0,'width':w,'height':h})
        pg.close()
    b.close()
