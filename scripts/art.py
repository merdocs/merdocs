from pathlib import Path
from html import escape
import base64,math,re
silver='#CAD8E8';blue='#74E3FF';white='#F0F5FA';navy='#081321';gold='#D4B978'
def text(x,y,s,size=26,c=white,a='middle',font='Georgia, Noto Serif, serif',spacing=0):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="{font}" text-anchor="{a}" letter-spacing="{spacing}">{escape(str(s))}</text>'
def pic(n,x,y,w,h,o=1):
    suffix='png' if n in ['figure','dragon','back'] else 'jpg'
    b=base64.b64encode(Path(f'assets/artwork/{n}.{suffix}').read_bytes()).decode()
    mode='meet' if suffix=='png' else 'slice'
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" opacity="{o}" preserveAspectRatio="xMidYMid {mode}" href="data:image/{"png" if suffix=="png" else "jpeg"};base64,{b}"/>'
def rect(x,y,w,h,c,o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{o}"/>'
def motion(vals,t=12,kind='translate',start=0):
    return f'<animateTransform attributeName="transform" type="{kind}" values="{vals}" begin="-{start}s" dur="{t}s" repeatCount="indefinite"/>'
def anim(vals,t=12,key='opacity',start=0):
    return f'<animate attributeName="{key}" values="{vals}" dur="{t}s" begin="-{start}s" repeatCount="indefinite"/>'
def ring(x,y,r,c=silver,t=48,count=24):
    ticks=''.join(f'<path transform="rotate({i*360/count})" d="M0 -100v{9 if i%3 else 17}M2 -97h3"/>' for i in range(count))
    return f'<g transform="translate({x} {y}) scale({r/100})"><g fill="none" stroke="{c}" stroke-width=".8"><circle r="100"/><circle r="95"/><circle r="80"/>{ticks}<path d="M0 -80L80 0 0 80 -80 0ZM-56 -56H56V56H-56Z" opacity=".46"/>{motion("0;"+str(360 if t>0 else -360),abs(t),"rotate")}</g></g>'
def svg(h,b,w=1000):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
    <defs><linearGradient id="metal" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".38" stop-color="#b8d6f4"/><stop offset=".55" stop-color="white"/><stop offset="1" stop-color="#8099bd"/></linearGradient>
    <radialGradient id="fog"><stop stop-color="#d4ebff" stop-opacity=".6"/><stop offset="1" stop-color="#acd3ff" stop-opacity="0"/></radialGradient>
    <radialGradient id="deep"><stop stop-color="#173352"/><stop offset="1" stop-color="#07101f"/></radialGradient>
    <linearGradient id="shade"><stop stop-color="#040d1b" stop-opacity=".94"/><stop offset=".38" stop-color="#061226" stop-opacity=".7"/><stop offset=".69" stop-color="#091225" stop-opacity="0"/></linearGradient></defs>
    {rect(0,0,w,h,'url(#deep)')}{b}</svg>"""
def chapter(i,s):
    return text(500,48,f'{i:02}   /   {s}',29,silver,spacing=1)
def mist(y):
    return ''.join(f'<ellipse cx="{i*340}" cy="{y+i%2*24}" rx="330" ry="46" fill="url(#fog)" opacity=".48">{motion("-80 0;80 -12;-80 0",12,start=i*3)}</ellipse>' for i in range(4))
def snow(h,n=45):
    return ''.join(f'<circle cx="{i*167%1000}" cy="{i**3%h}" r="{1+i%3*.45}" fill="white" opacity=".55">{motion("55 -"+str(h)+";-45 "+str(h),12,start=(i*3.71)%12)}{anim("0;.8;0",6,start=i%6)}</circle>' for i in range(n))
def blade(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><g>{motion("0 4;0 -4;0 4",4)}<path fill="url(#metal)" stroke="{blue}" d="M0 -97L7 -71L5 39H-5L-7 -71Z"/><path fill="#326393" d="M0 -94L5 -70L3 35H0Z"/><path fill="{gold}" d="M-26 31L0 37L26 31L15 44H3V70L7 77L0 85L-7 77L-3 70V44H-15Z"/><circle r="4" cy="40" fill="{blue}"/><ellipse rx="13" ry="33" fill="url(#fog)">{motion("0 38;0 -72;0 38",6)}</ellipse></g></g>'
def flight(path,t=24):
    return f'<path d="{path}" stroke="{blue}" opacity=".7" stroke-width="2" fill="none"/><g opacity="0">{anim("0;1;1;1;1;1;1;0",t)}<animateMotion path="{path}" rotate="auto" dur="{t}s" repeatCount="indefinite"/><path d="M-96 0L0 -3L18 0L0 3Z" fill="#ddffff"/><path d="M-32 -8L-28 0L-32 8" stroke="{gold}" fill="none" stroke-width="3"/></g>'
def seal(x,y):
    return rect(x,y,35,40,'#B83B45')+text(x+17,y+29,'M',24)
def still(s):
    return re.sub(r'<animate(?:Transform|Motion)?\b[^>]*/>', '',s)
def save(name,s):
    Path(f'assets/generated/{name}.svg').write_text(s)
    Path(f'assets/fallback/{name}.svg').write_text(still(s))
def dragon(y):
    return f'<g opacity=".18">{anim(".18;.16;.15;.24;.75;.91;.58;.26;.14;.12;.13;.16;.18")}{motion("240 8;207 -5;180 4;120 -6;50 4;-20 -15;-100 2;-180 -10;-200 6;-90 -5;75 4;183 -5;240 8")}{pic("dragon",535,y,455,151)}</g>'
def world(projects):
    b=pic('map',0,0,1000,520)+rect(0,0,1000,520,navy,.19)+dragon(60)+mist(310)+mist(389)
    b+=rect(229,14,542,56,navy,.83)+chapter(9,'Cửu Thiên Sơn Hà Đồ')
    pts=[(103,207),(283,131),(411,324),(563,163),(731,307),(889,147)]
    path='M103 207Q150 107 283 131Q314 260 411 324Q519 316 563 163Q676 173 731 307Q865 290 889 147'
    for x,y in [(306,155),(495,170),(544,163),(815,164),(862,295),(344,370)]:
        b+=f'<path d="M{x} {y}v67" stroke="#deefff" stroke-width="3" stroke-dasharray="8 13" opacity=".47">{anim("0;-42",3,"stroke-dashoffset")}</path>'
    for i in range(5):
        b+=f'<path d="M0 0Q6 -3 9 3Q11 -4 18 -1" stroke="#162c43" stroke-width="2" fill="none">{motion(f"-25 {97+i*6};1030 {120+i*6}",35,start=i*.86)}</path>'
    b+=flight(path,30)
    b+='<g opacity="0">'+anim('0;1;1;1;1;1;1;0',30)+f'<animateMotion path="{path}" dur="30s" repeatCount="indefinite"/><g transform="translate(-16 -3)"><circle cy="-31" r="4" fill="#eaf6ff"/><path d="M0 -28Q-5 -15 -23 -3L6 0L3 -19L10 -17Z" fill="#10253a" stroke="#d4ebff"/><path d="M0 -33Q-15 -32 -26 -22L0 -28Z" fill="white"/></g></g>'
    for i,(x,y) in enumerate(pts):
        if i<len(projects):
            b+=ring(x,y,45,blue,24)+f'<circle cx="{x}" cy="{y}" r="25" fill="{blue}" opacity=".4">{anim(".12;.7;.12",6,start=i)}</circle>'
            b+=rect(x-98,y+43,196,34,navy,.92)+text(x,y+67,projects[i][0][:13],20)
        else:
            b+=f'<circle cx="{x}" cy="{y}" r="38" fill="#10253a" fill-opacity=".85" stroke="#CAD8E8" stroke-dasharray="6 3"/>'
            b+=f'<path d="M{x-9} {y}v-7a9 9 0 0 1 18 0v7" stroke="{silver}" fill="none" stroke-width="3"/>'+rect(x-14,y-2,28,19,silver)+rect(x-2,y+4,4,8,navy)
    if not projects:b+=rect(170,434,660,59,navy,.88)+text(500,473,'Tiên đồ sơ khởi — Bí cảnh chưa khai mở.',29)
    return svg(520,b)
