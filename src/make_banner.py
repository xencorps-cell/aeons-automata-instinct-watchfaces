from PIL import Image, ImageDraw, ImageFont
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W,H=1280,640
bg=(216,210,192); ink=(74,70,60); dark=(52,50,44); mid=(150,143,125)
img=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(img)
# faint diagonal hatch
for x in range(-H,W,28): d.line([(x,H),(x+H,0)],fill=(206,199,179),width=1)
# frame + rules
d.rectangle([28,28,W-29,H-29],outline=ink,width=2)
d.rectangle([40,40,W-41,H-41],outline=mid,width=1)
def diamond(cx,cy,r,fill=ink):
    d.polygon([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],fill=fill)
for cx,cy in [(28,28),(W-28,28),(28,H-28),(W-28,H-28)]: diamond(cx,cy,7)
F='/usr/share/fonts/truetype/dejavu/'
title=ImageFont.truetype(F+'DejaVuSans-Bold.ttf',64)
sub=ImageFont.truetype(F+'DejaVuSansMono.ttf',24)
lab=ImageFont.truetype(F+'DejaVuSansMono-Bold.ttf',19)
small=ImageFont.truetype(F+'DejaVuSansMono.ttf',19)
# header row
d.text((70,62),'◆ SYSTEM',font=sub,fill=ink)
t='NO ERROR'; d.text((W-70-d.textlength(t,font=sub),62),t,font=sub,fill=ink)
d.line([(70,104),(W-70,104)],fill=ink,width=2)
# dotted rule
for x in range(70,W-70,14): d.ellipse([x,112,x+3,115],fill=mid)
# title
t='ÆONS INSTINCT FACES'
d.text(((W-d.textlength(t,font=title))/2,128),t,font=title,fill=dark)
t='six 1-bit watchfaces for the original Garmin Instinct · OpenInstinct'
d.text(((W-d.textlength(t,font=sub))/2,212),t,font=sub,fill=ink)
diamond(105,224,6); diamond(W-105,224,6)
# faces row: circular masks
names=[('matrix','MATRIX'),('podmenu','POD MENU'),('graph','GRAPH'),('graph-dark','GRAPH-DARK'),('status','STATUS'),('status-dark','STATUS-DARK')]
S=168; gap=(W-140-6*S)//5; y=268
for i,(fn,label) in enumerate(names):
    x=70+i*(S+gap)
    p=Image.open(f'{R}/previews/{fn}.png').convert('RGB').resize((S,S),Image.NEAREST)
    mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).ellipse([0,0,S-1,S-1],fill=255)
    img.paste(p,(x,y),mask)
    d.ellipse([x,y,x+S-1,y+S-1],outline=ink,width=3)
    d.ellipse([x+6,y+6,x+S-7,y+S-7],outline=mid,width=1)
    diamond(x+S//2,y-14,5)
    d.text((x+(S-d.textlength(label,font=lab))/2,y+S+16),label,font=lab,fill=dark)
# footer menu rows
fy=520
for x in range(70,W-70,14): d.ellipse([x,fy,x+3,fy+3],fill=mid)
rows=[('◆ 128×128 · 1-BIT · REAL DATA ONLY','LIGHT SETTING · USB SWAP'),('◆ VIBE CODED, HUMAN DIRECTED, WRIST-TESTED','ÆONS — HAND-MADE, MATH-MOVED')]
for i,(a,b) in enumerate(rows):
    yy=fy+22+i*34
    d.text((70,yy),a,font=small,fill=ink)
    d.text((W-70-d.textlength(b,font=small),yy),b,font=small,fill=ink)
img.save(f'{R}/banner.png')
print('banner',img.size,os.path.getsize(f'{R}/banner.png'))
