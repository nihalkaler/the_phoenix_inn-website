import sys; sys.path.insert(0,'.')
from options import OPTIONS
from PIL import Image, ImageDraw, ImageFont
import textwrap
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
fr=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
W=2560; pad=60
rows=[('now','Now: the current header','Name on the left; on phones the button shortens to “Book”. (The dark area underneath is where the photo sits.)')]+[(k,o['title'],o['blurb']) for k,o in OPTIONS.items()]
blocks=[]
for key,title,blurb in rows:
    d=Image.open(f'{key}-d.png').convert('RGB'); m=Image.open(f'{key}-m.png').convert('RGB')
    d=d.crop((0,0,d.width,(220 if key!='A' else 260)*2)); m=m.crop((0,0,m.width,170*2))
    lines=textwrap.wrap(blurb,150); capH=70+len(lines)*36+20
    dd=d.resize((W,round(d.height*W/d.width)))
    im=Image.new('RGB',(W,capH+dd.height+30+m.height+20),(252,250,240)); dr=ImageDraw.Draw(im)
    dr.text((0,10),title,fill=(206,71,32),font=fb)
    for i,l in enumerate(lines): dr.text((0,70+i*36),l,fill=(74,58,64),font=fr)
    im.paste(dd,(0,capH)); y=capH+dd.height+30
    im.paste(m,(0,y)); dr.text((m.width+30,y+20),'on a phone',fill=(118,102,107),font=fs)
    blocks.append(im)
H=sum(b.height for b in blocks)+pad*(len(blocks)+1)
out=Image.new('RGB',(W+2*pad,H),(252,250,240)); y=pad
for b in blocks:
    out.paste(b,(pad,y)); y+=b.height+pad
    ImageDraw.Draw(out).line([(pad,y-pad//2),(W+pad,y-pad//2)],fill=(220,210,195),width=3)
out.resize((out.width//2,out.height//2),Image.LANCZOS).save('/home/claude/phoenix/out/header-ideas.png')
