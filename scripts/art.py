from pathlib import Path
from html import escape
import base64
gold='#D8B56A';jade='#85E5DA';white='#E8E5DA';ink='#34261c'
def text(x,y,s,z=26,c=white,a='middle',font='serif'):
    family='Noto Serif CJK SC' if any('\u3400' <= char <= '\u9fff' for char in str(s)) else 'Noto Serif'
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{z}" text-anchor="{a}" fill="{c}">{escape(str(s))}</text>'
def pic(n,x,y,w,h,opacity=1):
    b=base64.b64encode(Path('assets/artwork/'+n+'.jpg').read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" opacity="{opacity}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b}"/>'
def box(x,y,w,h,c,o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{o}"/>'
def pulse(t=7):
    return f'<animate attributeName="opacity" values=".4;1;.4" dur="{t}s" repeatCount="indefinite"/>'
def wheel(x,y,r,c=gold,k=12):
    ticks=''.join(f'<path transform="rotate({360*i/k})" d="M0 -100l4 9 -4 6 -4 -6Z M12 -94v5"/>' for i in range(k))
    return f'<g transform="translate({x} {y}) scale({r/100})"><g fill="none" stroke="{c}"><circle r="100"/><circle r="94"/><circle r="80"/><path d="M0 -80L69 40H-69Z M0 80L69 -40H-69Z" opacity=".38"/>{ticks}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="90s" repeatCount="indefinite"/></g></g>'
def sword(x,y,r=1,c=jade):
    return f'<g transform="translate({x} {y}) scale({r})"><g><path fill="{c}" stroke="#fff" d="M0 -83L6 -54L4 38H-4L-6 -54Z"/><path fill="#17626a" d="M0 -82V38H4L6 -54Z"/><path fill="{gold}" d="M-26 30L0 37L26 30L16 42H3V65L7 70L0 78L-7 70L-3 65V42H-16Z"/><animateTransform attributeName="transform" type="translate" values="0 -4;0 4;0 -4" dur="6s" repeatCount="indefinite"/></g></g>'
def seal(x,y):
    return box(x,y,42,46,'#B94343')+text(x+21,y+33,'M',29)
def svg(h,b,w=900):
    frame=''.join(f'<path transform="translate({x} {y}) scale({a} {d})" d="M0 58V0H58M0 32H15V15H32V0M6 6H22V22H6Z"/>' for x,a in [(9,1),(w-9,-1)] for y,d in [(9,1),(h-9,-1)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
    <defs><radialGradient id="bg"><stop stop-color="#143b40"/><stop offset="1" stop-color="#0b1522"/></radialGradient><linearGradient id="silk"><stop stop-color="#cead77"/><stop offset=".35" stop-color="#fcf2d6"/><stop offset="1" stop-color="#e6cf9e"/></linearGradient></defs>
    {box(0,0,w,h,'url(#bg)')}{b}<g stroke="{gold}" stroke-width="1.4" fill="none"><rect x="9" y="9" width="{w-18}" height="{h-18}"/>{frame}</g></svg>'''
def title(i,s):
    return ('<path d="M65 49h90M745 49h90" stroke="#D8B56A" stroke-width="1.5"/>'
            + text(450,53,str(i).zfill(2)+'   ·   '+s,31,gold))
def flight(path):
    return f'<path d="{path}" fill="none" stroke="{jade}" stroke-width="2"/><g><path d="M-58 0L-6 -4L14 0L-6 4Z" fill="#faf4cd"/><path d="M-47 -7V7" stroke="{gold}" stroke-width="3"/><animateMotion path="{path}" dur="24s" repeatCount="indefinite" rotate="auto"/></g>'
def sword_glint():
    return '<g opacity=".7"><path d="M70 236Q216 210 408 217" fill="none" stroke="#85E5DA" stroke-width="2" opacity=".7"/><path d="M-35 0L0 -3 23 0 0 3Z" fill="#e8fff8"><animateMotion path="M70 236Q216 210 408 217" dur="14s" repeatCount="indefinite"/></path></g>'
def petals():
    return ''.join(f'<path fill="#f5bdb5" d="M0 0Q2 -10 10 -5Q9 3 0 0"><animateMotion path="M{40+i*71} -10q80 80 10 200t40 300" begin="-{i*3}s" dur="{15+i}s" repeatCount="indefinite"/></path>' for i in range(12))
def hero():
    logo=text(249,160,'MERDOC',87,'#f5dfac')+flight('M44 173 Q240 174 465 128')+text(249,204,'T H E   I M M O R T A L   P A T H',19,gold)
    Path('assets/icons/logo.svg').write_text(svg(245,logo,500))
    for n,b in [('seal',seal(69,67)),('sword',sword(90,90,.9)),('M',wheel(90,90,71)+text(90,114,'M',70,gold))]:
        Path('assets/icons/'+n+'.svg').write_text(svg(180,b,180))
    return svg(338,pic('sky',0,0,900,338)+mist()+logo+sword_glint()+seal(438,71)+text(246,80,'Nghịch Thiên Kiếm Tu',24,jade)+text(249,267,'「一念成仙，一劍開天」',26)+f'<g opacity=".48">{wheel(718,67,123)}</g>'+''.join(f'<circle cx="{36+i*43}" cy="{30+i**3%245}" r="1.6" fill="white">{pulse(3+i%6)}</circle>' for i in range(20)))
def profile():
    b=box(0,0,900,390,'url(#silk)')+pic('map',0,0,900,390,.09)+box(35,37,308,316,ink)+pic('face',39,41,300,308)+seal(310,312)
    b+=text(382,68,'01   /   THIÊN ĐẠO MỆNH THƯ',22,'#933932','start')+text(380,138,'MERDOC',61,ink,'start')+text(854,134,'@merdocs',24,ink,'end')
    for i,t in enumerate(['Mặc Trần   ·   Nghịch Thiên Kiếm Tu','Vạn Kiếm Tông   /   Thiên Cơ Các','Đạo tâm   ·   Kiên định','Đạo lộ   ·   Lập trình và sáng tạo','Pháp bảo   ·   Vấn Đạo Kiếm']):
        b+=text(382,185+i*40,t,26,ink,'start')
    return svg(390,b)
def skills():
    b=title(3,'Tàng Kinh Các')
    for i,(n,m) in enumerate(zip(['HTML','CSS','JavaScript','Git','GitHub','Vercel'],['5','3','JS','⑂','GH','▲'])):
        x=100+i*140
        b+=f'<path d="M{x-60} 85h120v105l-60 22 -60 -22Z" fill="#102526" stroke="{gold}"/>'+text(x,143,m,44,[gold,'#74B9FF',gold,'#ef8367',white,jade][i])+text(x,182,n,21)
    return svg(238,b)
def world(projects):
    b=pic('map',0,0,900,450)+box(0,0,900,450,'#0D1117',.24)+box(215,21,470,54,'#0D1117',.88)+title(4,'Cửu Thiên Sơn Hà Đồ')
    b+=flight('M106 148Q148 376 270 288T450 150Q628 280 744 148T676 305Q586 395 450 311')
    for i,(x,y) in enumerate([(106,148),(270,288),(450,150),(744,148),(676,305),(450,311)]):
        if i<len(projects):
            b+=f'<circle cx="{x}" cy="{y}" r="26" fill="{jade}" opacity=".23">{pulse(5+i)}</circle>'
        b+=wheel(x,y,34,jade if i<len(projects) else white)+box(x-17,y-16,34,32,'#0D1117',.9)+text(x,y+7,str(i+1),22)
        if i<len(projects):b+=box(x-84,y+35,168,30,'#0D1117')+text(x,y+57,projects[i][0][:13],19,jade)
    if not projects:b+=box(160,378,580,48,'#0D1117',.9)+text(450,411,'Tiên đồ sơ khởi — Bí cảnh chưa khai mở.',26)
    return svg(450,b+mist())

def mist():
    return ''.join(f'<g opacity=".16"><path d="M-90 {y}q90 -21 190 0t185 0q-195 9 -375 0" fill="{jade}"/><animateTransform attributeName="transform" type="translate" values="{x} 0;{x+95} -8;{x} 0" dur="{28+i*4}s" repeatCount="indefinite"/></g>' for i,(x,y) in enumerate([(470,290),(660,265),(18,303)]))
