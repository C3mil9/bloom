#!/usr/bin/env python3
"""BLOOM: a procedural, colorful ASCII flower and heart. No dependencies."""
import colorsys
import math
import shutil
import sys
import time

TAU = math.tau
CHARS = ' .,:;*oO#%@'


def smooth(a, b, v):
    x = max(0.0, min(1.0, (v-a)/(b-a)))
    return x*x*(3-2*x)


def rgb(h, s, v):
    return tuple(int(c*255) for c in colorsys.hsv_to_rgb(h%1, s, max(0,min(1,v))))


def scene(t, cols, rows):
    phase = t % 12
    grow = smooth(0, 1.9, phase)
    bloom = smooth(1.25, 4.15, phase)
    reveal = smooth(4.0, 5.65, phase)
    rise = smooth(4.4, 7.5, phase)
    fade = 1-smooth(10.4, 12, phase)
    cy = -.18
    sway = .018*math.sin(t*1.7)
    petals = []
    for k in range(10):
        angle = TAU*k/10 + .08*math.sin(t*.8)
        opening = smooth(1.25+k*.065, 3.45+k*.065, phase)
        petals.append((math.cos(angle), math.sin(angle), opening, k))
    pulse = 1+.055*math.sin(t*4.4)
    heart_scale = .30*reveal*pulse
    hy = cy + .94*rise
    sparks = []
    for k in range(28):
        a = k*2.399963 + t*.14
        r = .24 + ((k*37)%100)/100*.68 + .035*math.sin(t*2+k)
        sparks.append((r*math.cos(a), hy + .65*r*math.sin(a), k))
    output=[]
    for j in range(rows):
        line=[]
        y = (rows/2-j-.5)*2.3/rows
        for i in range(cols):
            x = (i-cols/2+.5)*2.3/rows*.5
            val=0.; hue=0.; sat=.8; symbol=None
            def paint(v,h,s=.8,ch=None):
                nonlocal val,hue,sat,symbol
                if v>val:
                    val,hue,sat,symbol=v,h,s,ch
            stem_top=-1.07+(cy+1.07)*grow
            sx=sway*math.sin((y+1.07)*3)
            if -1.07 <= y <= stem_top and abs(x-sx)<.027:
                paint(.82,.34,.76,'|')
            for side,ly,start in [(-1,-.77,.7),(1,-.59,1.0)]:
                leaf=smooth(start,start+1.15,phase)
                if leaf>.02:
                    dx=x*side-.19*leaf; dy=y-ly-.07*leaf
                    u=dx*.91+dy*.41; v=-dx*.41+dy*.91
                    q=(u/(.22*leaf))**2+(v/(.088*leaf))**2
                    if q<1: paint(.44+.49*(1-q),.31+.09*q,.83)
            if grow>.80:
                dx=x; dy=y-cy
                for ca,sa,o,k in petals:
                    if o<.015: continue
                    u=dx*ca+dy*sa-(.06+.25*o)
                    v=-dx*sa+dy*ca
                    q=(u/(.07+.245*o))**2+(v/(.038+.115*o))**2
                    if q<1:
                        light=.40+.54*(1-q)+.08*math.sin(u*25+t*1.3+k)
                        paint(light,.91+k*.105+t*.018,.76)
                rr=math.hypot(dx,dy)
                if rr<.095+.035*bloom:
                    paint(.76+.22*math.cos(rr*31),.12+.035*math.sin(t*2),.88)
            if reveal>.02:
                for px,py,k in sparks:
                    if abs(x-px)<.014 and abs(y-py)<.027:
                        v=(.24+.55*max(0,math.sin(t*3+k*4)))*reveal*rise
                        paint(v,.85+k*.035,.52,'+' if k%4==0 else '.')
                hx=x/heart_scale; yy=(y-hy)/heart_scale
                f=(hx*hx+yy*yy-1)**3-hx*hx*yy**3
                if f<=0:
                    light=.65+.19*math.sin(hx*4-yy*3-t*2)+.16*max(0,1-abs(f)*4)
                    # The heart is drawn over the flower while emerging.
                    val,hue,sat,symbol=light,.96+.035*math.sin(yy*3+t),.65,None
                elif f<.55 and abs(hx)<1.6 and abs(yy)<1.6:
                    paint(.22*(1-f/.55)*reveal,.95,.7,'.')
            val*=fade
            if val<.13:
                line.append((' ',None))
            else:
                ch=symbol or CHARS[max(1,min(len(CHARS)-1,int(val*(len(CHARS)-1))))]
                line.append((ch,rgb(hue,sat,val)))
        output.append(line)
    return output


def render(t, cols, rows):
    lines=[]
    for line in scene(t,cols,rows):
        parts=[]; previous=None
        for ch,color in line:
            if color!=previous and color is not None:
                parts.append(f'\x1b[38;2;{color[0]};{color[1]};{color[2]}m')
            previous=color
            parts.append(ch)
        lines.append(''.join(parts)+'\x1b[0m\x1b[K')
    return '\n'.join(lines)


def main():
    if not sys.stdout.isatty():
        print('Run bloom.py in a terminal to see the animation.')
        return
    print('\x1b[?1049h\x1b[?25l\x1b[2J',end='',flush=True)
    start=time.monotonic()
    try:
        while True:
            size=shutil.get_terminal_size((100,35))
            rows=min(42,size.lines-3); cols=min(108,size.columns-1)
            if rows<15 or cols<35:
                sys.stdout.write('\x1b[H\x1b[2JMake your terminal larger. Ctrl+C to exit.')
                sys.stdout.flush(); time.sleep(.2); continue
            frame=render(time.monotonic()-start,cols,rows)
            sys.stdout.write('\x1b[H'+frame+'\n\x1b[0m'+ 'B L O O M  /  Ctrl+C to exit'.center(cols)+'\x1b[K')
            sys.stdout.flush(); time.sleep(.045)
    except KeyboardInterrupt:
        pass
    finally:
        print('\x1b[0m\x1b[?25h\x1b[?1049l',end='',flush=True)


if __name__=='__main__':
    main()
