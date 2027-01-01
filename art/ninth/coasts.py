"""Shared tools for the second and third woodblock plates of The Ninth Mouth.
All shapes use the scene coordinates of the original 690 by 412 panel.
Python standard library. Optional headless Chrome rasterization on Windows.
"""
import os,sys,subprocess
from random import Random
from math import sin,cos,pi,atan2,degrees
from pathlib import Path

rng=Random(29629)
U=rng.uniform
a=[]
w=a.append
def start():
    w('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 412" width="690" height="412" stroke-linejoin="round" stroke-linecap="round">')
def finish(name):
    w('</svg>')
    base=Path(__file__).resolve().parent
    svg=base/(name+'.svg')
    svg.write_text('\n'.join(a),'utf8')
    if '--svg-only' not in sys.argv:
        chrome=Path(os.environ.get('PROGRAMFILES','C:/Program Files'))/'Google/Chrome/Application/chrome.exe'
        cmd=[str(chrome),'--headless','--disable-gpu','--hide-scrollbars','--disable-background-networking','--no-first-run','--no-default-browser-check','--disable-extensions','--user-data-dir='+str(base/'raster-profile'),'--window-size=690,412','--force-device-scale-factor=1','--screenshot='+str(base/(name+'.png')),svg.as_uri()]
        subprocess.run(cmd,check=True,capture_output=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
def begin(x,y=0,sz=1,angle=0,mirror=1):
    w(f'<g transform="translate({x:.2f} {y:.2f}) scale({mirror*sz:.3f} {sz:.3f}) rotate({angle:.2f})">')
def end():w('</g>')
def attrs(fill,stroke,sw,op):return f'fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw:.2f}" opacity="{op:.2f}"'
def p(d,f=None,s=None,h=1,o=1):w(f'<path d="{d}" {attrs(f,s,h,o)}/>')
def line(d,s,h=1,o=1):p(d,None,s,h,o)
def c(x,y,r,f=None,s=None,h=1,o=1):w(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" {attrs(f,s,h,o)}/>')
def box(x,y,l,h,f,s=None,sw=1,o=1):w(f'<rect x="{x:.2f}" y="{y:.2f}" width="{l:.2f}" height="{h:.2f}" {attrs(f,s,sw,o)}/>')
def cut(d,id):w(f'<defs><clipPath id="{id}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{id})">')
def style(id,*cols,circular=False):
    tag='radialGradient'if circular else 'linearGradient'
    if circular:w(f'<{tag} id="{id}">')
    else:w(f'<{tag} id="{id}" x2="0%" y2="100%">')
    for i,col in enumerate(cols):
        op=1
        if type(col)==tuple:col,op=col
        w(f'<stop offset="{i/(len(cols)-1):.3f}" stop-color="{col}" stop-opacity="{op}"/>')
    w(f'</{tag}>')
    return 'url(#'+id+')'
def dotgrain(k,dark,light):
    for j in range(k):
        x=rng.randrange(690);y=rng.randrange(412)
        line(f'M{x} {y}l{U(.3,3.25):.1f} -.28',dark if j%2 else light,.58,U(.05,.23))
def paper(x,y,dx,dy,k,color,alpha):
    for j in range(k):
        line(f'M{U(x,x+dx):.1f} {U(y,y+dy):.1f}h{U(3,53):.1f}',color,U(.4,1.24),alpha*U(.16,1))
def beam(x0,y0,x1,y1,k,z,light,dark,sw):
    line(f'M{x0} {y0} L{x1} {y1}',dark,sw+2)
    line(f'M{x0} {y0} L{x1} {y1}',light,sw)
    ln=((x1-x0)**2+(y1-y0)**2)**.5
    for n in range(k):
        v=(n+.5)/k
        begin(x0+(x1-x0)*v,y0+(y1-y0)*v,1,degrees(atan2(y1-y0,x1-x0)))
        line(f'M0 -{z} l1 {z*2}',dark,1.2)
        end()
def stitch(d,palette,width):
    for j,col in enumerate(palette):line(d,col,width/(2**j))
def tile(x,y,k,sz,ink,stone,light,gold,window,red,snow=0,ang=0):
    begin(x,y,sz,ang)
    p('M-36 15 L-28 -5 H28 L36 15 Z',ink,gold,1)
    for j in range(k):
        begin(0,-j*21,1)
        w(f'<g transform="scale({1-j*.086:.2f},1)">')
        box(-21,-16,42,20,ink,ink,2)
        for i in range(7):
            box(i*5.6-18.5,-11,3.5,8.5,window if i not in [0,6] else red)
        line('M-21 -6 H20 M-25 -1 H25',red,1.45)
        line('M-22 -1 H22 M-18 -14 V-1 M18 -14 V-1',gold,.75)
        p('M-36 -19 Q-18 -12 0 -31 Q16 -12 36 -19 L28 -10 Q2 -8 -28 -10 Z',stone,ink,1.7)
        line('M-30 -13 Q-1 -10 30 -13',gold,1.4)
        for i in range(-6,7):
            line(f'M{i*1.35} {-27+abs(i)*1.6:.2f} L{i*3.8} -14',light,.8)
        line('M-36 -19 Q-17 -12 0 -31 Q16 -12 36 -19',snow or gold,2.5 if snow else 1.7)
        if snow:
            line('M-34 -17 Q-9 -16 0 -30 L16 -18',snow,1.3)
        for side in (1,-1):
            line(f'M{30*side} -13 v9',gold,1)
            c(30*side,-3,2,red,window,.5)
        end();end()
    begin(0,-k*21-10)
    p('M-6 4 L0 -31 L6 4 Z',ink,gold,1.23)
    for i in range(4):c(0,-23+i*6,1.4+i*.55,gold,ink,.68)
    end()
    end()
def bell(x,y,sz,ang,ink,gold,light,red,shadow):
    begin(x,y,sz,ang)
    c(0,0,3.7,ink,gold,1.8)
    p('M-3 22 Q2 29 -4 38 L1 32 L1 39 Q8 29 2 21 Z',red,ink,1.2)
    c(0,21,4,gold,ink,1.6)
    p('M-10 19 Q-7 15 -7 9 Q-1 -3 7 9 Q7 15 10 19 Z',gold,ink,1.7)
    p('M1 5 Q-3 8 -2 17 L-6 17 Q-7 7 1 5 Z',shadow)
    p('M4 6 Q1 10 3 15 L6 15 L4 8',light)
    line('M-9 16 H8 M-5 10 H5',ink,1)
    line('M-9 18 H9',light,1)
    end()
def ship(x,y,sz,ang,mirror,ink,light,gold,sail,wake):
    begin(x,y,sz,ang,mirror)
    p('M-54 -15 Q-27 -8 15 -13 L53 -19 L41 0 L-35 2 Z',ink,light,1.7)
    line('M-46 -11 Q-1 -6 48 -16',gold,2)
    for j in range(14):c(-34+j*5.4,-6-j*.26,1.3,light)
    p('M-35 -16 L-31 -26 L-12 -26 L-9 -15 Z',ink)
    for t in range(3):box(-29+t*5,-23,3,6,gold)
    for ix,iy,ss in [(7,-20,1),(-23,-28,.55)]:
        begin(ix,iy,ss)
        p('M-12 -1 Q-27 -38 -7 -55 L14 -65 Q9 -36 24 -5 Z',sail,ink,2.2)
        for i in range(6):
            u=i*8.8
            line(f'M{-15-i*.55} {-u-4} l{40-i*2} {-2-i}',ink,2.6)
            line(f'M{-16-i*.55} {-u-5} l{40-i*2} {-2-i}',gold,.9)
        line('M0 0 V-76',ink,2.4)
        p('M0 -68 Q-25 -73 -34 -61 Q-22 -67 1 -61 Z',gold,ink,1)
        end()
    line('M-45 -11 L-23 -68 L-10 -26 L7 -94 L46 -14',ink,1.4)
    p('M-71 -1 Q-55 -2 -57 -7 Q-55 -2 -45 -5 L-37 -2 Q-29 -7 -22 -2 Q-10 -6 -4 -3 Q14 -7 27 -4 Q34 -9 45 -8 Q56 -15 64 -9 Q52 -9 47 -4 Q32 3 -2 3 Q-49 7 -71 -1',wake)
    line('M-81 7 Q-8 10 44 0',wake,1.5)
    end()
def curl(x,y,sz,side,deep,blue,light,foam,ink):
    begin(x,y,sz,0,side)
    p('M-163 75 C-66 83 -56 -20 8 -28 C44 -32 69 -4 52 17 C58 -14 24 -18 12 1 Q-20 53 132 84 L168 165 H-173 Z',deep,ink,2)
    for j in range(9):
        line(f'M-152 {81+j*3} C-54 {75+j*6} -50 {-13+j*3} 11 {-23+j*1.6} Q37 {-24+j} 49 {4+j}',[blue,light,ink][j%3],2.5-j*.07)
    for j in range(8):
        line(f'M{-8-j*4} {12+j*5} Q{-30+j*2} {74+j*7} 147 {81+j*5}',blue if j%2 else light,2 if j%2 else 1)
    p('M-103 70 Q-88 61 -78 40 Q-81 53 -70 41 Q-58 18 -51 23 Q-61 18 -54 8 Q-52 14 -48 9 Q-45 -9 -34 -8 Q-34 -17 -25 -13 Q-19 -31 -3 -27 Q2 -40 12 -33 Q35 -45 37 -30 Q55 -30 57 -17 Q71 -19 68 -5 Q63 -12 58 -8 Q70 16 53 20 Q63 8 48 3 Q56 20 38 26 Q48 12 31 6 Q28 17 16 13 Q29 6 18 -1 Q3 -2 -4 9 Q-4 -5 6 -7 Q-18 -5 -28 14 Q-27 7 -19 0 Q-35 6 -40 21 Q-42 12 -45 21 Q-51 39 -68 49 Q-62 45 -64 39 Q-83 72 -103 70 Z',foam,ink,1.25)
    line('M-66 41 Q-38 -2 -9 -13 Q28 -29 38 -1 Q26 -18 2 -6 M9 -27 Q40 -34 51 0 M-31 -5 Q-16 -25 -4 -20',light,1.6)
    for j in range(42):
        v=U(-3.14,.6);r=U(37,58)
        c(5+1.52*cos(v)*r,sin(v)*r,U(.38,2.45),foam)
    end()
