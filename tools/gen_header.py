import math, random
random.seed(7)
W,H=1000,320
cx0,cy0,R=790,160,118
N=240; K=30; DUR=24
tilt=math.radians(22)
pts=[]
ga=math.pi*(3-math.sqrt(5))
for i in range(N):
    y=1-2*(i+.5)/N; r=math.sqrt(1-y*y); th=ga*i
    pts.append((r*math.cos(th),y,r*math.sin(th)))
def proj(p,a):
    x,y,z=p
    x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a)
    y,z=y*math.cos(tilt)-z*math.sin(tilt),y*math.sin(tilt)+z*math.cos(tilt)
    return cx0+R*x, cy0-R*y, z
out=[]
o=out.append
o(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Pragati Suryawanshi, aspiring AI/ML engineer">')
o('''<defs>
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#C9CDD8"/><stop offset="1" stop-color="#7C8191"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#8FA8FF" stop-opacity=".28"/><stop offset="1" stop-color="#8FA8FF" stop-opacity="0"/></radialGradient>
<linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="#8FA8FF"/><stop offset="1" stop-color="#8FA8FF" stop-opacity="0"/></linearGradient>
</defs>''')
o(f'<rect width="{W}" height="{H}" rx="18" fill="#050505"/>')
# faint star dust
for _ in range(70):
    x,y=random.uniform(10,W-10),random.uniform(10,H-10); a=random.uniform(.08,.35)
    d=random.uniform(3,7)
    o(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([.6,.8,1]):g}" fill="#DCE3FF" opacity="{a:.2f}"><animate attributeName="opacity" values="{a:.2f};{a/4:.2f};{a:.2f}" dur="{d:.1f}s" repeatCount="indefinite"/></circle>')
o(f'<circle cx="{cx0}" cy="{cy0}" r="{R*1.55:.0f}" fill="url(#glow)"/>')
# orbit ring
o(f'<ellipse cx="{cx0}" cy="{cy0}" rx="{R*1.32:.0f}" ry="{R*0.36:.0f}" fill="none" stroke="#8FA8FF" stroke-opacity=".22" stroke-width="1" transform="rotate(-14 {cx0} {cy0})"/>')
o(f'<g transform="rotate(-14 {cx0} {cy0})"><circle r="3.2" fill="#8FA8FF"><animateMotion dur="9s" repeatCount="indefinite" path="M {cx0-R*1.32:.1f} {cy0} a {R*1.32:.1f} {R*0.36:.1f} 0 1 0 {2*R*1.32:.1f} 0 a {R*1.32:.1f} {R*0.36:.1f} 0 1 0 {-2*R*1.32:.1f} 0"/></circle></g>')
for p in pts:
    xs,ys,rs,os_=[],[],[],[]
    for k in range(K+1):
        X,Y,Z=proj(p,2*math.pi*k/K)
        xs.append(f'{X:.1f}');ys.append(f'{Y:.1f}')
        rs.append(f'{1.0+1.1*(Z+1)/2:.2f}');os_.append(f'{.15+.85*((Z+1)/2)**1.6:.2f}')
    col='#8FA8FF' if random.random()<.16 else '#E6E9F2'
    v=lambda a:';'.join(a)
    o(f'<circle cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" fill="{col}" opacity="{os_[0]}">'
      f'<animate attributeName="cx" values="{v(xs)}" dur="{DUR}s" repeatCount="indefinite"/>'
      f'<animate attributeName="cy" values="{v(ys)}" dur="{DUR}s" repeatCount="indefinite"/>'
      f'<animate attributeName="r" values="{v(rs)}" dur="{DUR}s" repeatCount="indefinite"/>'
      f'<animate attributeName="opacity" values="{v(os_)}" dur="{DUR}s" repeatCount="indefinite"/></circle>')
F="font-family=\"'Inter Tight','Inter','Segoe UI',Helvetica,Arial,sans-serif\""
o(f'<text x="64" y="98" {F} font-size="17" font-weight="600" fill="#8FA8FF" letter-spacing=".5">Hi, I&#8217;m</text>')
o(f'<text x="60" y="166" {F} font-size="66" font-weight="900" fill="url(#chrome)" letter-spacing="-1.5">PRAGATI</text>')
o(f'<text x="62" y="208" {F} font-size="30" font-weight="800" fill="#AEB3C2" letter-spacing="1">SURYAWANSHI</text>')
o(f'<rect x="64" y="228" width="220" height="2" fill="url(#line)"><animate attributeName="width" values="0;220;220" keyTimes="0;.25;1" dur="6s" repeatCount="indefinite"/></rect>')
o(f'<text x="64" y="260" {F} font-size="16" fill="#C9CDD8">Aspiring AI/ML Engineer &#183; Computer Engineering student</text>')
o('</svg>')
open('assets/header.svg','w').write('\n'.join(out))
