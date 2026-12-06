"""Render public SoloKit educational graphics from JSON briefs."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans"
def font(size,bold=False): return ImageFont.truetype(FONT+("-Bold" if bold else "")+".ttf",size)
def wrap(draw,text,f,width):
    lines=[]; line=""
    for word in text.split():
        trial=(line+" "+word).strip()
        if draw.textlength(trial,font=f)>width and line:
            lines.append(line);line=word
        else: line=trial
    if line: lines.append(line)
    return lines
def block(draw,text,x,y,size,width,color,bold=False,spacing=12):
    f=font(size,bold)
    for line in wrap(draw,text,f,width):
        draw.text((x,y),line,font=f,fill=color,anchor="lt")
        y+=size+spacing
    return y
def render(src):
    b=json.loads(src.read_text())
    img=Image.new("RGB",(1080,1080)); d=ImageDraw.Draw(img)
    for y in range(1080):
        t=y/1079; d.line((0,y,1080,y),fill=tuple(int(a+(z-a)*t) for a,z in zip((22,15,46),(54,26,93))))
    d.rounded_rectangle((56,56,1024,1024),radius=38,outline="#8C68D9",width=2)
    d.text((92,92),"SOLOKIT STUDIO",font=font(27,True),fill="#C4B5FD")
    d.rounded_rectangle((92,153,988,159),radius=3,fill="#A78BFA")
    y=block(d,b["title"],92,205,76,896,"#FFFFFF",True,13)
    y=block(d,b["subtitle"],92,y+24,36,896,"#DED5F8",False,12)
    if y>475: raise ValueError("Headline too long")
    for i,(label,value) in enumerate(b["rows"]):
        top=490+i*115
        d.rounded_rectangle((92,top,988,top+95),radius=20,fill="#33245D")
        d.text((120,top+30),label,font=font(34),fill="#F4F0FF")
        d.text((960,top+30),value,font=font(36,True),fill="#D8B4FE",anchor="rt")
    d.rounded_rectangle((92,875,988,977),radius=26,fill="#B8A0F5")
    d.text((540,895),b["cta"],font=font(33,True),fill="#21163C",anchor="mt")
    d.text((540,943),"payhip.com/b/TFkLc",font=font(24),fill="#21163C",anchor="mt")
    out=ROOT/"media"/(src.stem+".jpg");out.parent.mkdir(exist_ok=True)
    img.save(out,quality=93,optimize=True)
for p in sorted((ROOT/"briefs").glob("*.json")): render(p)
