from art import *
from wind import wind,pulse

def cast():
    atlas=base64.b64encode(Path('assets/artwork/cast.webp').read_bytes()).decode()
    poses=[0,1,2,3,4,5,6,7,8,9,10,11,10,9,8,7,6,5,4,3,2,1,0,0]
    times=[0,2.4,2.65,2.9,3.15,3.4,3.65,3.9,4.8,5.1,5.32,5.5,9.6,9.8,10,10.2,10.4,10.6,10.8,11,11.2,11.4,11.6,12]
    ticks=';'.join(f'{n/12:.6f}' for n in times)
    boxes=';'.join(f'{-271.5*(i%4)} {-(i//4)*482.667:.3f}' for i in poses)
    b=f'''<g>{motion("0 0;0 -2;0 0;0 -3;0 -6;0 -9;0 -12;0 -10;0 -12;0 -12;0 -7;0 -2;0 0",12)}
    <g transform="translate(706 15) scale(.721)" ><clipPath id="crop"><rect width="271.5" height="482.667"/></clipPath><g clip-path="url(#crop)"><g>
    <animateTransform type="translate" attributeName="transform" calcMode="discrete" values="{boxes}" keyTimes="{ticks}" dur="12s" repeatCount="indefinite"/>
    <image width="1086" height="1448" href="data:image/webp;base64,{atlas}"/></g></g></g>'''
    b+=wind()
    for x in (780,789):
        b+=f'<ellipse cx="{x}" cy="53" rx="1.7" ry=".94" opacity="0" fill="#88f6ff">{anim("0;0;0;.2;.36;.6;.74;.8;.8;1;.5;0;0",12)}</ellipse>'
    b+='</g>'
    b='<g id="actor">'+b+'</g>'+pulse()+'<g>'+motion('0 0;0 -2;0 0;0 -3;0 -6;0 -9;0 -12;0 -10;0 -12;0 -12;0 -7;0 -2;0 0',12)
    points=[(46,116),(43,108),(42,99),(51,85),(66,71),(61,55),(53,45),(48,42),(38,44),(26,47),(6,43),(3,42)]
    positions=';'.join(f'{706+points[i][0]*1.45:.1f} {15+points[i][1]*1.45:.1f}' for i in poses)
    b+=f'''<g opacity="0">{anim("0;0;0;.35;.83;1;1;.8;1;1;.7;.4;0",12)}
    <animateTransform attributeName="transform" type="translate" values="{positions}" keyTimes="{ticks}" dur="12s" repeatCount="indefinite"/>
    <circle r="30" fill="url(#fog)"/><circle r="7" fill="#62cbff" opacity=".54"/><circle r="4" fill="white"/><path d="M-32 0L0 -2L21 0L0 2Z" fill="{blue}"/></g></g>'''
    keys='0;.18;.29;.4;.46;.52;.78;.83;.9;.96;1'
    def move(k,v):
        return f'<animateTransform attributeName="transform" type="{k}" keyTimes="{keys}" values="{v}" dur="12s" repeatCount="indefinite"/>'
    b+='<g transform="translate(644 219)">'+move('translate','644 219;644 207;661 165;673 126;642 89;618 79;618 79;651 122;644 193;644 221;644 219')
    b+='<g>'+move('rotate','0;4;21;12;-67;-80;-80;-40;8;0;0')+blade(0,0,.77)+'</g></g>'
    b+='<g opacity="0">'+anim('0;0;0;0;0;0;.9;.5;.7;1;.3;0;0',12)+ring(707,66,38,blue,6,12)+'<path d="M708 66L536 95L702 70Z" fill="#d6fbff"/></g>'
    return b
