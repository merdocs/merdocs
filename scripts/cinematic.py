from art import *
def silk(x,y,length,bend,width,col,phase):
    def frame(a):
        return f'M{x} {y} q{length*.39} {bend+a} {length*.65} {bend} t{length*.35} {a} q{-length*.21} {-a+width} {-length*.36} {-a+width} Q{x+length*.35} {y+bend+a+width} {x} {y}Z'
    frames=[frame(a*width) for a in [0,1,0,-1,0,2,-2,1,0,-1,1,0,0]]
    return f'<path d="{frames[0]}" fill="{col}" opacity=".8">{anim(";".join(frames),12,"d",phase)}</path>'
def logo():
    return text(290,185,'MERDOC',107,'url(#metal)',spacing=3)+text(287,230,'THE HEAVEN DEFYING PATH',18,silver,spacing=4)+seal(504,69)+flight('M42 191Q292 191 532 155',12)
from gesture import cast
def hero():
    b=pic('sky',0,0,1000,375)+dragon(85)+mist(257)
    b+=f'<g opacity=".42">{anim(".42;.42;.5;.8;.8;.66;.58;.58;.56;.63;.48;.42;.42")}{ring(784,114,111,white,12)}{ring(784,114,96,blue,-12,32)}</g>'
    b+='<g opacity="0">'+anim('0;0;0;0;0;0;0;.72;.12;0;0;0;0')+'<path d="M576 0l-31 58 21 -4 -52 72 21 -9 -36 65 27 -80 -18 10 43 -49 -18 2Z" fill="#d9d3ff"/><ellipse cx="540" cy="75" rx="160" ry="167" fill="url(#fog)"/></g>'
    b+=rect(0,0,1000,375,'url(#shade)')
    for j in range(42):
        x=460+j*37%540;y=j**3%360
        b+=f'<g opacity="0">{anim("0;0;0;0;0;0;0;0;.3;.85;0;0;0",12,start=j*.017)}{motion(f"{x} {y};{x} {y};{x} {y};{636+(x-636)*.3} {220+(y-220)*.3};636 220;{x} {y}",12,start=0)}<path d="M-22 0L2 -1.8L9 0L2 1.8Z" fill="#cbefff" transform="rotate({math.degrees(math.atan2(220-y,636-x))})"/></g>'
    b+=cast()+mist(346)+snow(375)
    b+=logo()+text(289,91,'Nghịch Thiên Kiếm Tu',25,blue,spacing=2)+text(290,292,'「一念成仙，一劍開天」',28,white,font='Noto Serif CJK SC, serif')
    b+='<g opacity="0">'+anim('0;0;0;0;0;0;0;0;0;1;.2;0;0')+motion('-600 0;-600 0;-600 0;-600 0;0 0;780 0;-600 0')+'<path d="M0 194L500 165L680 150L506 171Z" fill="#d6fbff"/></g>'
    b+=f'<g opacity="0">{anim("0;0;0;.3;.7;.8;1;.7;.5;.8;.35;0;0")}{ring(784,114,134,blue,12,36)}</g>'
    return re.sub(r'(dur="|begin="-)([0-9.]+)s',lambda m:m[1]+f'{float(m[2])*1.25:.5g}s',svg(375,b))
def profile():
    b=rect(0,0,1000,365,'#edece4')+pic('map',0,0,1000,365,.11)+pic('face',0,0,365,365)+snow(355,11)
    b+=ring(181,167,161,silver,-48,24)
    for j in range(5):
        b+=silk(149,89+j*5,-106,86+j*6,1.1,'#c0d7ed',j*.37)
    for x,y in [(175,137),(222,137)]:
        b+=f'<g transform="translate({x} {y})"><ellipse rx="2.3" ry="1.6" fill="#c8f4ff" opacity=".32">{anim(".1;.48;.1",4)}</ellipse><path d="M-10 -3Q0 -7 10 -3Q0 -7 -10 -3Z" fill="#9c796b"><animate attributeName="d" values="M-10 -3Q0 -7 10 -3Q0 -7 -10 -3Z;M-10 -3Q0 -7 10 -3Q0 -7 -10 -3Z;M-10 -3Q0 -7 10 -3Q0 10 -10 -3Z;M-10 -3Q0 -7 10 -3Q0 -7 -10 -3Z;M-10 -3Q0 -7 10 -3Q0 -7 -10 -3Z" keyTimes="0;.59;.61;.63;1" dur="5.8s" repeatCount="indefinite"/></path></g>'
    b+=text(414,58,'01    /    THIÊN ĐẠO MỆNH THƯ',20,'#385375','start',spacing=2)+text(410,140,'Mặc Trần',62,navy,'start')+seal(899,100)
    b+=text(414,188,'MERDOC   ·   @merdocs',25,'#325174','start')+text(414,230,'Nghịch Thiên Kiếm Tu   /   Vạn Kiếm Tông',24,navy,'start')
    b+=rect(414,255,523,1,'#68849b')+text(414,298,'Giữa vạn dòng mã,',26,navy,'start')+text(414,333,'ta tìm đạo của riêng mình.',26,navy,'start')
    return svg(365,b)
def skills():
    b=pic('sky',0,0,1000,248,.28)+chapter(3,'Tàng Kinh Các')
    for j,(name,m) in enumerate(zip(['HTML','CSS','JavaScript','Git','GitHub','Vercel'],['5','3','JS','git','GH','▲'])):
        x=113+j*155
        b+='<g>'+motion('0 3;0 -3;0 3',6,start=j)+f'<path d="M{x-64} 79h128v112l-64 23 -64 -23Z" fill="#0d2034" stroke="#8cb6d9"/>'+text(x,140,m,42,blue)+text(x,179,name,21)+'</g>'
    return svg(248,b)
def footer():
    b=pic('dusk',0,0,1000,375)+mist(241)
    b+='<g>'+motion('0 0;0 0;0 0;0 0;0 0;0 0;0 0;131 -51;247 -90;353 -109;353 -109;0 0;0 0')
    b+='<g>'+anim('1;1;1;1;1;1;1;1;1;.15;0;0;1')+'<g transform="translate(221 302)"><g>'+motion('1;1;1;1;1;1;1;.64;.39;.11;.11;1;1',12,'scale')
    b+=pic('back',-88,-232,176,232)+silk(0,-193,93,21,4,silver,.3)+silk(4,-123,118,47,10,'#1c3048',.7)+'<g>'+motion('0 25;0 25;0 25;0 25;0 15;0 7;0 0;0 0;0 0;0 0;0 0;0 25;0 25')+'<g transform="rotate(90)">'+blade(3,0,1.16)+'</g></g></g></g></g></g>'
    b+=mist(291)+snow(360,23)+rect(0,265,1000,110,navy,.66)+text(500,311,'Đường tu vô tận, đạo tâm bất diệt.',32)+text(500,350,'MERDOC   /   THE HEAVEN DEFYING PATH',17,silver,spacing=3)+seal(920,299)
    return svg(375,b)
if __name__=='__main__':
    save('hero',hero());save('profile',profile());save('skills',skills());save('footer',footer())
    save('forge',svg(182,ring(126,91,77,gold)+pic('relic2',65,30,122,122)+text(577,70,'05   /   THƯỢNG CỔ THẦN BINH',20,silver,spacing=2)+text(577,124,'Thần binh đang được luyện hóa.',33)))
    save('contact',svg(103,ring(75,52,36)+text(502,63,'08   /   Truyền Âm Phù     ·     GitHub   @merdocs',29,blue)))
    for name,s in [('logo',svg(268,logo(),580)),('M',svg(200,ring(100,100,89)+text(100,128,'M',82))),('sword',svg(220,blade(100,116),200)),('seal',svg(80,seal(22,20),80))]:
        Path('assets/icons/'+name+'.svg').write_text(s)
