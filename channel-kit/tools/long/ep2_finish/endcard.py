from PIL import Image, ImageDraw, ImageFont
import sys
W,H=1920,1080; NAVY=(30,39,97); GREEN=(78,158,95); AMBER=(245,197,24); WHITE=(255,255,255); SOFT=(200,205,225)
F='/usr/share/fonts/truetype/crosextra/Carlito-'
f=lambda s,w='Regular':ImageFont.truetype(F+w+'.ttf',s)
im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
d.rectangle([1815,30,1845,60],fill=AMBER); d.rectangle([1860,30,1890,60],fill=GREEN)
x=85
d.text((x,150),'N E X T   E P I S O D E',font=f(28,'Bold'),fill=AMBER)
d.text((x,210),'Episode 3',font=f(96,'Bold'),fill=WHITE)
d.text((x,335),'Connect HRSD to the HRIS',font=f(50,'Bold'),fill=WHITE)
d.text((x,395),'over REST',font=f(50,'Bold'),fill=WHITE)
d.rectangle([x,485,x+215,497],fill=GREEN); d.rectangle([x+225,485,x+335,497],fill=AMBER)
y=530
for ln in ['The manual HRIS step disappears:','Scripted REST API, Basic Auth,','then OAuth 2.0.']:
    d.text((x,y),ln,font=f(36),fill=SOFT); y+=48
d.polygon([(x,752),(x,778),(x+20,765)],fill=AMBER); d.text((x+32,745),'Subscribe so you don\'t miss it',font=f(32,'BoldItalic'),fill=AMBER)
logo=Image.open(sys.argv[1]).convert('RGBA'); lw=420; logo=logo.resize((lw,int(logo.height*lw/logo.width)))
card=Image.new('RGB',(lw+40,logo.height+30),WHITE); card.paste(logo,(20,15),logo)
im.paste(card,(x,830)); d.text((x+card.width+40,850),'Krushikesh Bhude',font=f(34,'Bold'),fill=WHITE)
d.text((x+card.width+40,895),'ServiceNow Consultant',font=f(26,'Italic'),fill=SOFT)
# guides for YouTube end-screen elements (right half)
vx,vy,vw=1060,170,760; vh=vw*9//16
d.rounded_rectangle([vx,vy,vx+vw,vy+vh],radius=14,outline=SOFT,width=3)
d.text((vx+vw//2,vy+vh//2),'Watch next',font=f(40,'Bold'),fill=SOFT,anchor='mm')
cx,cy,r=vx+vw//2,vy+vh+180,120
d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=SOFT,width=3)
d.text((cx,cy),'Subscribe',font=f(32,'Bold'),fill=SOFT,anchor='mm')
im.save(sys.argv[2]); print('ok')
