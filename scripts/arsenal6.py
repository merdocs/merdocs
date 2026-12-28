"""The two scrolls of the armory. Run this file once to rebuild the static gallery."""
from pathlib import Path
from bisect import bisect_right
from base64 import b64encode
from art import svg, text, anim, motion, still, ring, mist, rect
from calculate_cultivation import history, rank, steps
from genesis import WEAPONS, COMPANIONS, LIMITS

DIR=Path("assets/arsenal")
BLADE_EN=("Mortal Blade","Jade Spirit","Cold Moon","Thunderbolt","Starfall","Void","Heavenbreaker","Imperial Wayseeker")
BEAST_EN=("Spirit Fox","Celestial Crane","White Tiger","Black Tortoise","Vermilion Bird","Azure Dragon","Qilin","Black Dragon","Primordial Dragon")
BLADE_COLOR=('#efba7f','#84f4d3','#a5d4ff','#ceb1ff','#92bcff','#b699ff','#ff9289','#ffdf98')
BEAST_COLOR=('#ffcbe8','#bde4ff','#93caff','#9ee7e3','#ffb483','#67ecd4','#ffda91','#ca92ff','#b0dcff')
TECH=('HTML','CSS','JavaScript','Python','Git','GitHub')
NAMES=('Xích Viêm','Hàn Băng','Kim Lôi','Thanh Xà','Luân Hồi','Thiên Cơ')
ALIASES=('Scarlet Flame','Glacial Ice','Golden Thunder','Jade Serpent','Rebirth','Heavenly Loom')
STEEL=(6,2,7,1,5,4)
CSS="""<style>
text{fill:#e3eefb}
text[fill="#D4B978"]{fill:#dcc18c}
text[fill="#A7D8FF"]{fill:#a7d8ff}
@media (prefers-color-scheme:light){
 #deep stop:first-child{stop-color:#fffdf5}
 #deep stop:last-child{stop-color:#c4d6e8}
 text{fill:#122740}
 text[fill="#D4B978"]{fill:#765027}
 text[fill="#A7D8FF"]{fill:#2c4e71}
 .axis{stroke:#537297}
 .moon{fill:#cb985d}
 .wash{fill:#cbdae9}
}
</style>"""
gold='#D4B978'; ice='#A7D8FF'

def plate(name,x,y,w):
    data=b64encode((DIR/(name+'.jpg')).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{w}" href="data:image/jpeg;base64,{data}"/>'

def heading(x,label):
    return text(x,55,label,23,gold,'middle',spacing=2)

def scene(h,body):
    return svg(h,CSS+body)

def dotted(x,y,count,j,c):
    """Nodes represent unlocked forms, not invented player attributes."""
    body=f'<path class="axis" d="M{x} {y}h{(count-1)*45}" stroke="#8ca5bd" opacity=".48"/>'
    for k in range(count):
        fill=c if k<=j else '#324e70'
        p=x+k*45
        if j==k:
            body+=f'<circle cx="{p}" cy="{y}" r="13" stroke="#889eac" fill="none">{anim("1;.4;1",4)}</circle>'
        body+=f'<path d="M{p-6} {y}l6 -7 6 7 -6 7Z" stroke="#55799a" fill="{fill}"/>'
    return body

def flecks(x,y,c,j):
    out=''
    for a in range(13):
        p=6+(j+a*5)%10
        out+=f'<circle cx="{x+(a*97+39)%350}" cy="{y+(a*53+139)%323}" r="{1+a%3*.65}" fill="{c}" opacity=".5">{anim("0;1;0",p,start=a*.97)}{motion("0 23;13 -20;30 -68",p,start=a*.97)}</circle>'
    return out

def state(en,animal,j):
    if animal:
        name=(BEAST_EN if en else COMPANIONS)[j]
        title='06   /   SPIRIT COMPANION' if en else '06   /   THƯỢNG CỔ LINH THÚ'
        limits=steps[:9]; color=BEAST_COLOR[j]
    else:
        name=(BLADE_EN if en else WEAPONS)[j]
        title='05   /   SOULBOUND BLADE' if en else '05   /   BẢN MỆNH THẦN BINH'
        limits=LIMITS; color=BLADE_COLOR[j]
    tx=300 if animal else 700
    ix=592 if animal else 28
    pin=ix+190
    b='<g opacity=".28">'+mist(302)+'</g>'
    b+=f'<g opacity=".14">{ring(tx,162,176,color,79 if animal else -84,18+j)}</g>'
    b+=f'<clipPath id="edge"><path d="M{ix} 328V165Q{ix} 8 {pin} 8T{ix+380} 165V328Z"/></clipPath>'
    b+='<g clip-path="url(#edge)">'
    b+=plate(('beast' if animal else 'blade')+str(j),ix,-11,380)
    b+=flecks(ix,15,color,j)
    if not animal:
        b+=f'<g opacity="0">{anim("0;0;.84;.85;0;0;0",6+j)}{motion(f"{ix+127} 222;{ix+363} 1",6+j)}<circle r="37" fill="url(#fog)"/><path fill="white" d="M-25 0L-2 -2L0 -13L2 -2L25 0L2 2L0 13L-2 2Z"/></g>'
    b+='</g>'
    b+=f'<path fill="none" stroke="{gold}" opacity=".65" d="M{ix-6} 310V165Q{ix-6} 2 {pin} 2T{ix+386} 165V310"/>'
    b+=heading(tx,title)
    b+=text(tx,139,name,44 if len(name)>16 else 51)
    b+=dotted(tx-22.5*(len(limits)-1),192,len(limits),j,color)
    caption=f'Form {j+1:02} / {len(limits):02}    ·    From {limits[j]:,} XP' if en else f'Hình thái {j+1:02} / {len(limits):02}    ·    Từ {limits[j]} tu vi'
    b+=text(tx,255,caption,26,ice)
    return scene(328,b)

def library(en):
    b=heading(500,'07   /   THE ARCHIVE' if en else '07   /   TÀNG KINH CÁC')
    labels=['Frontend','Scripting','Development tools'] if en else ['Kiếm pháp','Đạo pháp','Pháp bảo']
    for i,(name,group) in enumerate(zip(labels,('HTML · CSS · JavaScript','Python','Git · GitHub'))):
        x=(218,556,831)[i]
        b+=f'<g opacity=".2">{ring(x,150,89,ice,48+6*i,18)}</g>'
        b+=text(x,135,name,30)
        b+=text(x,190,group,26,ice)
    for x in (419,694):
        b+=f'<path class="axis" d="M{x} 95v101" stroke="{ice}" opacity=".6"/><circle class="moon" cx="{x}" cy="99" r="4" fill="{gold}">{motion("0 0;0 92;0 0",8)}</circle>'
    return scene(249,b)

def rack(en):
    b=heading(500,'08   /   THE SWORD REGISTER' if en else '08   /   THIÊN KIẾM PHỔ')
    for i,(name,k) in enumerate(zip(TECH,STEEL)):
        x=42+320*(i%3);y=100+144*(i//3)
        b+=f'<g transform="translate({x} {y})"><g>{motion("0 2;0 -4;0 2",6,start=i*.58)}'
        b+=plate('blade'+str(k),0,0,106)
        b+=f'<path d="M0 20V0H20 M84 106H106V86" stroke="{BLADE_COLOR[k]}" fill="none" stroke-width="1.6"/></g>'
        b+=text(126,42,name,30,a='start')
        b+=text(126,82,(ALIASES if en else NAMES)[i],22,ice,'start')+'</g>'
    return scene(388,b)

def images(d,en=False):
    points,_=history(d['days'],d['joined'],d['end'])
    return {'weapon':state(en,False,bisect_right(LIMITS,points)-1),
            'beast':state(en,True,min(8,rank(points)[0])),
            'library6':library(en),'rack':rack(en)}

def cycles(en):
    """Independent SMIL vignette. All six phases fit the same looping clock."""
    names=('Sleeping','Awakening','Guardian','Battle','Breakthrough','Meditation') if en else ('Ngủ say','Thức tỉnh','Hộ chủ','Chiến đấu','Đột phá','Nhập định')
    ink='#88d4ff'
    def sequence(attr,values,kind=None):
        tag='animateTransform' if kind else 'animate'
        typ=f' type="{kind}"' if kind else ''
        return f'<{tag}{typ} attributeName="{attr}" dur="24s" values="{values}" repeatCount="indefinite"/>'
    b=heading(500,'THE WAYSEEKER   /   VI' if en else 'VẤN ĐẠO KIẾM   /   VI')
    b+='<g opacity=".34">'+ring(675,224,172,ink,24,30)+ring(675,224,130,gold,-24,12)+'</g>'
    for j,label in enumerate(names):
        vals=[0]*25
        for t in range(1,4):vals[4*j+t]=1
        if j==0:vals[0]=vals[-1]=1
        y=103+53*j
        b+=text(81,y,f'{j+1:02}   /   {label}',26,ice,'start')
        b+=f'<g opacity="{int(j==0)}">'+sequence('opacity',';'.join(map(str,vals)))+f'<path d="M42 {y-9}l7 -8 7 8 -7 8Z" fill="{gold}"/>'+text(81,y,f'{j+1:02}   /   {label}',26,gold,'start')+'</g>'
    b+=f'<g opacity=".9">{sequence("opacity","1;1;0;0;0;0;0;0;0;0;0;1;1")}<path d="M658 176L666 325L675 341L684 325L692 176Z" fill="#0f2137" stroke="{gold}" stroke-width="2"/><path d="M659 186H691M665 309H685M665 315H685" stroke="{ice}"/></g>'
    b+='<g transform="translate(675 224)"><g opacity=".1">'+sequence("opacity","0;0;.3;.4;.6;.4;.5;.75;1;1;.4;.2;0")+'<circle r="145" fill="url(#fog)"/>'+ring(0,0,152,ink,-12,36)+'</g>'
    for j in range(11):
        b+=f'<g transform="rotate({j*360/11})" opacity="0">'+sequence("opacity","0;0;0;0;0;0;0;.4;1;.9;0;0;0")+'<g>'+sequence("transform","0 0;0 0;0 -30;0 0;0 0;0 0;0 0;0 0;0 -19;0 0;0 0;0 0;0 0","translate")+'<path d="M0 44L3 109L10 116L2 113L0 137L-2 113L-10 116L-3 109Z" fill="url(#metal)"/></g></g>'
    b+='<g>'+sequence("transform","0 0;0 0;0 -20;0 -35;0 -48;36 -26;48 2;26 38;0 51;-40 31;-48 0;-37 -38;0 -49;0 -40;0 -30;0 -17;0 -20;0 -18;0 -12;0 10;0 23;0 23;0 23;0 0;0 0","translate")
    b+='<g>'+sequence("transform","0;0;0;0;0;0;10;45;90;135;180;225;270;325;430;255;315;350;360;360;360;360;360;360;360","rotate")
    b+=f'<g>{sequence("opacity","0;0;.35;1;1;1;1;1;1;1;1;0;0")}<path d="M-10 -47H10L8 82L0 126L-8 82Z" fill="url(#metal)" stroke="{ink}"/><path d="M0 -46L7 74L0 124Z" fill="#4f7cad"/><path d="M0 -28V96" stroke="white" stroke-width="2"/><ellipse rx="21" ry="40" fill="url(#fog)">{motion("0 -25;0 88;0 -25",3)}</ellipse></g>'
    b+=f'<path d="M0 -123L9 -110L5 -105V-57L18 -50L36 -35L10 -40L0 -27L-10 -40L-36 -35L-18 -50L-5 -57V-105L-9 -110Z" fill="url(#metal)" stroke="{gold}"/><path d="M-5 -103L5 -96L-5 -89L5 -82L-5 -75L5 -68L-5 -61M0 -55L-9 -45L0 -34L9 -45Z" fill="#35a2b4" stroke="#334954"/></g></g></g>'
    return scene(432,b)

def gallery(en=False):
    suffix='.en' if en else ''
    path=DIR/('cycles'+suffix+'.svg')
    out=cycles(en)
    path.write_text(out)
    static=path.with_suffix('.still.svg')
    static.write_text(still(out))
    title='The Armory' if en else 'Kiếm Các'
    md=[f'# {title} · MERDOC',f'[Studio](STUDIO{suffix}.md) · [VI](ARMORY.md) · [EN](ARMORY.en.md)',
        'Six states of the Wayseeker in a 24-second loop. This collection shows every form, including those still sealed.' if en else 'Sáu trạng thái của Vấn Đạo Kiếm trong một vòng 24 giây. Bộ sưu tập có cả những hình thái còn phong ấn.',
        f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{static}"><img width="100%" src="{path}" alt="{title}"></picture>']
    for folder,header,names,limits in (
        ('blade','Divine blades' if en else 'Bản mệnh thần binh',BLADE_EN if en else WEAPONS,LIMITS),
        ('beast','Spirit companions' if en else 'Thượng cổ linh thú',BEAST_EN if en else COMPANIONS,steps[:9])):
        md.append('## '+header)
        for j in range(0,len(names),2):
            cells=[]
            for i in range(j,min(len(names),j+2)):
                unit='XP' if en else 'tu vi'
                filename=f'assets/arsenal/{folder}{i}.jpg'
                cells.append(f'<td width="50%"><a href="{filename}"><img width="100%" src="{filename}" alt="{names[i]}"></a><br><strong>{names[i]}</strong> · {limits[i]} {unit}</td>')
            md.append('<table><tr>'+''.join(cells)+'</tr></table>')
    Path('ARMORY'+suffix+'.md').write_text('\n\n'.join(md)+'\n')

if __name__=='__main__':
    gallery()
    gallery(True)
