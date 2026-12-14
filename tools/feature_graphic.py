import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/Users/gk42m/Library/Fonts/Pretendard-%s.ttf"
def font(w,s):
    try: return ImageFont.truetype(F%w,s)
    except OSError: return ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeo.ttc",s)
def make(out,icon,shot,title,tag,c1,c2,ink=(255,255,255)):
    W,H=1024,500
    bg=Image.new("RGB",(W,H),c1); d=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    # phone with screenshot, bottom-cropped, right side
    s=Image.open(shot).convert("RGB"); pw=300; ph=int(s.height*pw/s.width); s=s.resize((pw,ph),Image.LANCZOS)
    px,py=W-pw-70,70
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([px-8,py-8+12,px+pw+8,py+ph+40],40,fill=(0,0,0,110))
    bg.paste(sh.filter(ImageFilter.GaussianBlur(18)),(0,0),sh.filter(ImageFilter.GaussianBlur(18)))
    frame=Image.new("RGB",(pw+20,ph+20),(20,20,24)); m=Image.new("L",frame.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,pw+19,ph+19],38,fill=255)
    bg.paste(frame,(px-10,py-10),m)
    m2=Image.new("L",s.size,0); ImageDraw.Draw(m2).rounded_rectangle([0,0,pw-1,ph-1],30,fill=255); bg.paste(s,(px,py),m2)
    ic=Image.open(icon).convert("RGBA").resize((120,120),Image.LANCZOS); mi=Image.new("L",(120,120),0); ImageDraw.Draw(mi).rounded_rectangle([0,0,119,119],28,fill=255)
    bg.paste(ic,(64,86),mi)
    d=ImageDraw.Draw(bg); y=236
    for i,line in enumerate(title.split("\n")):
        f=font("ExtraBold",56); d.text((64,y),line,font=f,fill=ink); y+=66
    f=font("Medium",26); y+=10
    for line in tag.split("\n"):
        d.text((64,y),line,font=f,fill=tuple(int(v*0.85+ (255 if ink[0]<128 else 0)*0.0) for v in ink)); y+=36
    bg.save(out); print(out)
