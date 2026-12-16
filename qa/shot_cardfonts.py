from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
exec(open('/home/claude/phoenix/qa/shot_new.py').read().split("html=open")[0])  # css (fonts) + route()
fs='/home/claude/phoenix/qa/node_modules/@fontsource/'
extra=''.join(f'<link rel="stylesheet" href="file://{fs}{f}">' for f in ['playfair-display/500.css','playfair-display/700.css','marcellus/400.css','old-standard-tt/700.css'])
html=open('/home/claude/phoenix/out/preview/index.html').read().replace('</head>',css+extra+'</head>')
open('/home/claude/phoenix/qa/qa-cardfonts.html','w').write(html)
OPTS=[
 ('Now', 'Bodoni Moda (label) + Cormorant Garamond (title)', ''),
 ('A', 'Playfair Display: matches "THE PHOENIX INN" in the header and footer',
  '#phx .phx-plate b{font-family:"Playfair Display",Georgia,serif!important;font-weight:600!important;letter-spacing:.16em!important;padding-left:.16em!important} #phx .phx-cardtxt h3{font-family:"Playfair Display",Georgia,serif!important;font-weight:500!important;font-size:23px!important}'),
 ('B', 'Cinzel + Old Standard: matches the headings and dishes inside each open menu',
  '#phx .phx-plate b{font-family:Cinzel,Georgia,serif!important;font-weight:600!important;letter-spacing:.14em!important;padding-left:.14em!important} #phx .phx-cardtxt h3{font-family:"Old Standard TT",Georgia,serif!important;font-weight:400!important;font-size:23px!important}'),
 ('C', 'Marcellus: softer engraved capitals, like a classic pub sign',
  '#phx .phx-plate b{font-family:Marcellus,Georgia,serif!important;font-weight:400!important;letter-spacing:.16em!important;padding-left:.16em!important} #phx .phx-cardtxt h3{font-family:Marcellus,Georgia,serif!important;font-weight:400!important;font-size:23px!important}'),
 ('D', 'Cormorant Garamond: lighter and more delicate, same as the section headings',
  '#phx .phx-plate b{font-family:"Cormorant Garamond",Georgia,serif!important;font-weight:600!important;letter-spacing:.18em!important;padding-left:.18em!important;font-size:24px!important}'),
]
shots=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':1000},device_scale_factor=2)
    pg.route('**/*',route); pg.goto('file:///home/claude/phoenix/qa/qa-cardfonts.html'); pg.wait_for_timeout(900)
    pg.add_style_tag(content='#phx .phx-top{position:static!important}')
    # show one row: The Menu, Sandwiches, Steak Night, and the Cocktails card (drinks colour) in place of Puddings
    for key,label,cssx in OPTS:
        pg.evaluate("document.querySelectorAll('style.opt').forEach(s=>s.remove())")
        if cssx: pg.evaluate("c=>{const s=document.createElement('style');s.className='opt';s.textContent=c;document.body.appendChild(s)}", cssx)
        pg.evaluate("""()=>{const cs=[...document.querySelectorAll('#phx-menus .phx-card')];
          cs.forEach(c=>c.hidden=true); ['main','sandwiches','steak','cocktails'].forEach(id=>{const c=document.querySelector(`#phx-menus .phx-card[data-menu="${id}"]`); if(c) c.hidden=false;});}""")
        pg.wait_for_timeout(400)
        f=f'/home/claude/phoenix/qa/cf-{key}.png'; pg.query_selector('#phx-menus .phx-cards').screenshot(path=f); shots.append((key,label,f))
    b.close()
# stitch with captions
W=2304; pad=40; cap=110
ims=[(k,l,Image.open(f).convert('RGB')) for k,l,f in shots]
ims=[(k,l,i.resize((W, round(i.height*W/i.width)))) for k,l,i in ims]
H=sum(i.height+cap for _,_,i in ims)+pad*(len(ims)+1)
out=Image.new('RGB',(W+2*pad,H),(252,250,240)); d=ImageDraw.Draw(out)
try: fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46); fr=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',36)
except: fb=fr=ImageFont.load_default()
y=pad
for k,l,i in ims:
    d.text((pad,y+18),('Current' if k=='Now' else 'Option '+k),fill=(206,71,32),font=fb)
    d.text((pad+(260 if k=='Now' else 300),y+26),l,fill=(74,58,64),font=fr)
    y+=cap; out.paste(i,(pad,y)); y+=i.height+pad
out=out.resize((out.width//2,out.height//2),Image.LANCZOS)
out.save('/home/claude/phoenix/out/menu-card-fonts.png'); print(out.size)
