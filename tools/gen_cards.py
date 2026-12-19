"""Builds the project cards shown on the GitHub profile (assets/cards/*.png)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
S=2  # draw at 2x, then downscale for smooth edges
W,H=900,640
def font(n,s): return ImageFont.truetype(F+n,s*S)
PROJ=[
 ('judgetrust','JudgeTrust','Tests LLM answers — and the LLM judges grading them.','Python · FastAPI · React · Ollama',True,'/home/claude/portfolio/public/projects/judgetrust.webp'),
 ('stayiq','StayIQ','Guests ask once. The right hotel team gets it live.','Next.js · Supabase · Three.js',True,'/home/claude/portfolio/public/projects/stayiq.webp'),
 ('nmc','NMC Kumbh 2027','Tenders, budgets and projects for Kumbh Mela works.','Express · Prisma · PostgreSQL · React',False,'/tmp/nmc_proj.jpg'),
 ('krishisaathi','KrishiSaathi','Crop advice for farmers in English, Hindi and Marathi.','React · Express · OpenAI',True,'/home/claude/portfolio/public/projects/krishisaathi.webp'),
 ('kalsepakka','Kal Se Pakka','A max heap picks your next task. Delays get logged.','React · Supabase · DSA',False,'/home/claude/portfolio/public/projects/kal-se-pakka.webp'),
 ('luna','Luna','A calm planner and journal. A little plan, a lighter mind.','React · Vite',True,'/home/claude/portfolio/public/projects/luna.webp'),
]
def rounded(size,r):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
for slug,name,line,tech,live,img in PROJ:
    c=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
    card=Image.new('RGBA',(W*S,H*S),(10,11,15,255))
    d=ImageDraw.Draw(card)
    # soft blue glow behind the shot
    g=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.ellipse((W*S*0.15,-H*S*0.25,W*S*0.85,H*S*0.55),fill=(143,168,255,60)); g=g.filter(ImageFilter.GaussianBlur(60*S))
    card=Image.alpha_composite(card,g); d=ImageDraw.Draw(card)
    pad=28*S; sw=W*S-2*pad; sh=int(sw*0.5)
    shot=Image.open(img).convert('RGB'); r=shot.width/shot.height
    if r>sw/sh: nw=int(shot.height*sw/sh); shot=shot.crop(((shot.width-nw)//2,0,(shot.width-nw)//2+nw,shot.height))
    else: nh=int(shot.width*sh/sw); shot=shot.crop((0,0,shot.width,nh))
    shot=shot.resize((sw,sh),Image.LANCZOS)
    card.paste(shot,(pad,pad),rounded((sw,sh),14*S))
    d.rounded_rectangle((pad,pad,pad+sw-1,pad+sh-1),14*S,outline=(255,255,255,28),width=1*S)
    y=pad+sh+30*S
    d.text((pad,y),name,font=font('InterDisplay-Bold.otf',38),fill=(236,238,244))
    if live:
        f=font('Inter-SemiBold.otf',16); tw=d.textlength('LIVE',font=f)
        x1=W*S-pad; x0=x1-tw-36*S
        d.rounded_rectangle((x0,y+8*S,x1,y+38*S),15*S,fill=(143,168,255,40),outline=(143,168,255,150),width=1*S)
        d.ellipse((x0+12*S,y+19*S,x0+20*S,y+27*S),fill=(143,168,255))
        d.text((x0+26*S,y+12*S),'LIVE',font=f,fill=(200,212,255))
    d.text((pad,y+56*S),line,font=font('Inter-Regular.otf',22),fill=(174,179,194))
    d.text((pad,y+98*S),tech,font=font('Inter-Medium.otf',17),fill=(143,168,255))
    m=rounded((W*S,H*S),22*S); c.paste(card,(0,0),m)
    ImageDraw.Draw(c).rounded_rectangle((0,0,W*S-1,H*S-1),22*S,outline=(255,255,255,30),width=1*S)
    c.resize((W,H),Image.LANCZOS).save(f'/home/claude/profile/assets/cards/{slug}.png')
print('ok')
