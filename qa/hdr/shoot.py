import sys
sys.path.insert(0,'/home/claude/phoenix/qa/hdr')
from options import OPTIONS
from playwright.sync_api import sync_playwright
exec(open('/home/claude/phoenix/qa/shot_new.py').read().split("html=open")[0])  # css + route()
html=open('/home/claude/phoenix/out/preview/index.html').read().replace('</head>',css+'</head>')
open('/home/claude/phoenix/qa/hdr/page.html','w').write(html)
CTX='#phx .phx-hero{background:radial-gradient(90% 120% at 50% 110%,rgba(206,71,32,.35),transparent 60%),linear-gradient(180deg,#5a4a44,#2c2127)!important}#phx .phx-hero img{display:none!important}'
res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for key,o in [('now',None)]+list(OPTIONS.items()):
        for w,h,tag in [(1280,300,'d'),(390,230,'m'),(360,230,'s')]:
            pg=b.new_page(viewport={'width':w,'height':900},device_scale_factor=2)
            pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/hdr/page.html'); pg.wait_for_timeout(700)
            pg.add_style_tag(content=CTX)
            if o:
                pg.evaluate("([h,c])=>{const old=document.querySelector('#phx .phx-top');const t=document.createElement('template');t.innerHTML=h.trim();const nh=t.content.firstChild;nh.appendChild(old.querySelector('#phx-nav'));old.replaceWith(nh);const s=document.createElement('style');s.textContent=c;document.body.appendChild(s);}",[o['html'],o['css']])
            pg.wait_for_timeout(300)
            # does everything fit on one row?
            res[(key,tag)]=pg.evaluate("""()=>{const t=document.querySelector('#phx .phx-top');const row=t.querySelector('.hx-main')||t.querySelector(':scope>.phx-wrap');const kids=[...row.children].filter(k=>k.offsetParent);const tops=kids.map(k=>Math.round(k.getBoundingClientRect().top));const r=row.getBoundingClientRect();const over=kids.some(k=>{const q=k.getBoundingClientRect();return q.right>r.right+1||q.left<r.left-1});return {oneRow:Math.max(...tops)-Math.min(...tops)<30,over,book:(t.querySelector('.phx-btn--ember')||{}).textContent}}""")
            pg.screenshot(path=f'/home/claude/phoenix/qa/hdr/{key}-{tag}.png',clip={'x':0,'y':0,'width':w,'height':h})
            pg.close()
    b.close()
for k,v in res.items(): print(k,v)
