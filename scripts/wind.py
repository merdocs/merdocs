from art import *

def wind():
    """Draw tapering silver locks and silk tails with delayed gusts."""
    out=''
    for j in range(12):
        hair=j<8
        x,y=(791,58+j*2) if hair else (791,128+(j-8)*25)
        length=(128+j*10) if hair else (149+(j-8)*12)
        width=1+j%3 if hair else 8+j%3*2
        color=('#f7fbff','#98b2d8','#dae5f4')[j%3] if hair else ('#7793b5','#14223b')[j%2]
        curves=[]
        for k in range(61):
            phase=math.pi*k/30
            amp=(10 if hair else 14)*(1+.85*math.exp(-((k-40)/8)**2))
            a,b,c=[int(amp*math.sin(phase*5-j*.42-p)) for p in (0,1.4,2.8)]
            drop=24+j%4*8 if hair else 35
            curves.append(f'M{x} {y} c53 {a} 75 {drop+b} {length} {drop+c} Q{x+length*.62:.1f} {y+drop+b+width} {x+49} {y+13+a} Z')
        out+=f'<path fill="{color}" opacity=".69" d="{curves[0]}">{anim(";".join(curves),12,"d")}</path>'
    out+='<g transform="translate(791 126)"><g>'+motion('-9;15;-9',2,'rotate')+'<path d="M0 0v34" stroke="#ded9bd"/><path d="M0 27l4 7-4 8-4-8Z" fill="#9df3ff" stroke="#caae6f"/></g></g>'
    return out

def pulse():
    b=''
    for i in range(3):
        b+='<g transform="translate(784 340)"><ellipse rx="100" ry="13" stroke="#9fdfff" stroke-width="2" fill="none" opacity="0">'+anim('0;0;0;0;.8;.3;0;0;.8;.3;0;0;0',12,start=i*.32)+motion('.2;.2;.2;.2;.6;1.3;1.7;.2;.6;1.3;1.7;.2;.2',12,'scale',i*.32)+'</ellipse></g>'
    return b
