"""Draw The Ninth Mouth. Python standard library, Chrome only for optional raster."""
from pathlib import Path
from random import Random
from math import sin,cos,pi
import subprocess,sys,os
rng=Random(91471)
U=rng.uniform
INK='#091c28';DEEP='#123243';BLUE='#18586a';JADE='#2b8983';MINT='#70b3a3';SKIN='#beb788';IVORY='#fae7ad';GOLD='#f2bc57';RUST='#a35127';RED='#df472e';LAVA='#ff8240';MAROON='#591e23'
a=[]
w=a.append
def begin(t):w('<g transform="'+t+'">')
def end():w('</g>')
def attrs(fill,stroke,sw,op):return f'fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}" opacity="{op}"'
def p(d,f=None,s=None,h=1,o=1):w(f'<path d="{d}" {attrs(f,s,h,o)}/>')
def c(x,y,r,f,s=None,h=1,o=1):w(f'<circle cx="{x}" cy="{y}" r="{r}" {attrs(f,s,h,o)}/>')
def box(x,y,l,h,f,s=None,sw=1,o=1):w(f'<rect x="{x}" y="{y}" width="{l}" height="{h}" {attrs(f,s,sw,o)}/>')
def cut(d,id):w(f'<defs><clipPath id="{id}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{id})">')
def style(id,*cols):
    w(f'<linearGradient id="{id}" x2="0%" y2="100%">')
    for i,col in enumerate(cols):w(f'<stop offset="{i/(len(cols)-1):.3f}" stop-color="{col}"/>')
    w('</linearGradient>')
def wind(x,y,sc,flip=1):
    begin(f'translate({x},{y}) scale({sc*flip},{sc})')
    d="M-120 3 Q-88 -2 -52 -2 Q-43 -13 -30 -9 Q-20 -28 1 -22 C18 -28 35 -22 41 -10 Q57 -13 64 -6 L138 -3 L49 0 L94 4 L22 3 Q18 11 -8 7 Q-17 12 -29 5 Z"
    p(d,DEEP,SKIN,1.1)
    for i in range(4):p(f'M{-71+i*11} {1+i*.5} q16 -3 35 -1 q5 -9 14 -6 q12 -19 31 -11 q17 -5 26 10 q6 -2 16 1 h26',None,SKIN,.65)
    end()
def sail(x,y,sc,ang):
    begin(f'translate({x},{y}) rotate({ang}) scale({sc})')
    p('M-42 -12 Q-8 -4 47 -12 L33 1 L-29 2 Z',INK,IVORY,1.6)
    p('M-37 -9 Q6 -2 44 -10',None,RED,3)
    for n in range(14):box(n*4.5-30,-6,2,2,GOLD)
    p('M-35 -12 l2 -12 l19 0 l8 14 Z',INK)
    for j in range(3):box(-30+6*j,-21,3,5,IVORY)
    p('M6 -10 L6 -80 L44 -11 M-17 -11 L-17 -56 L-40 -12',None,INK,2)
    for ix,iy,ss in [(6,-15,1),(-17,-23,.56)]:
        begin(f'translate({ix},{iy}) scale({ss})')
        p('M-13 -2 Q-24 -36 -7 -53 L12 -63 Q8 -42 23 -4 Z',RED,INK,2)
        for i in range(6):
            t=i*8.5
            p(f'M{-14-i} {-5-t} l{37-i*1.5} {-2-i}',None,INK,2)
            p(f'M{-14-i} {-7-t} l{37-i*1.5} {-2-i}',None,GOLD,1)
        p('M0 -66 v65',None,INK,2)
        p('M0 -65 Q-13 -68 -35 -63 Q-8 -75 0 -71 Z',RED,INK,1)
        end()
    end()
def pagoda(x,y,sc,n):
    begin(f'translate({x},{y}) scale({sc})')
    p('M-27 12 L-20 -6 L19 -6 L27 12 Z',INK,GOLD,1)
    for j in range(n):
        begin(f'translate(0,{-j*19}) scale({1-j*.085},1)')
        box(-18,-14,36,17,RUST,INK,2)
        for t in range(6):box(-15+t*5.35,-10,3,8,GOLD if t>1 else RED)
        for t in range(3):box(-20,-12+t*5,41,1.3,INK)
        p('M-30 -8 Q-6 -12 0 -28 Q6 -12 30 -8 L7 -7 L0 -11 L-7 -7 Z',INK)
        p('M-31 -17 Q-17 -10 -1 -28 Q12 -12 30 -17 Q22 -8 0 -11 Q-22 -7 -31 -17 Z',INK,GOLD,1.45)
        p('M-23 -14 Q-10 -12 -1 -24 Q10 -12 21 -14',None,JADE,1.7)
        p('M0 -26 L-12 -14 M0 -24 L10 -14 M0 -25 V-13',None,SKIN,.8)
        end()
    yy=-19*n-26
    p(f'M-2 {yy+23} L0 {yy-4} L2 {yy+23} Z',GOLD,INK,.85)
    for j in range(4):c(0,yy+4*j,j*.6+.6,GOLD)
    p(f'M0 {yy+1} q-15 -6 -34 0 l13 0 l-5 4 q15 -4 26 0 Z',RED,INK,.75)
    end()
def whitecap(x,y,sz,mirror,fg,top):
    begin(f'translate({x},{y}) scale({mirror*sz},{sz})')
    d='M-131 92 C-53 78 -42 -20 12 -23 C51 -27 45 8 31 11 C5 15 9 -25 -17 21 Q-32 59 65 88 L116 115 L-127 114 Z'
    p(d,fg,INK,1.95)
    for j in range(11):
        p(f'M-111 {84+j*3} C-52 {78+j*2} -40 {-10+j*3} {4+j} {-14+j*1.2} Q23 {-19+j*2} 29 {1+j}',None,[JADE,MINT,IVORY][j%3],1.2 if j%3 else 2,.95)
    for j in range(7):
        p(f'M{-18-j*3} {26+j*4} Q{-20-j*5} {63+j*3} {90-j*5} {96+j*3}',None,JADE,1.8)
    p('M-92 76 Q-70 56 -69 46 l5 1 q4 -18 14 -20 q-1 -16 11 -19 q4 -16 14 -16 q-2 -6 4 -13 q-1 10 4 7 q10 -21 19 -10 q8 -11 15 0 q12 -11 19 3 q7 -2 9 6 q14 1 13 12 l-7 -6 q5 15 -9 18 q7 -15 -3 -17 q9 16 -9 27 q4 -12 -3 -10 q-4 -12 -11 -17 q-14 -9 -22 1 q0 -7 -15 2 q7 -10 14 -10 q-15 2 -23 15 q5 -8 -2 -5 q-16 5 -25 35 q3 -21 -12 4 Z',top,INK,1)
    p('M-44 19 Q-25 -10 2 -16 C21 -22 38 -13 37 2 M17 -20 Q29 -22 34 -13',None,MINT,1.2)
    for j in range(29):
        v=U(-2.91,.5);r=U(27,57)
        c(round(14+1.35*cos(v)*r,1),round(6+sin(v)*r,1),round(U(.45,2.4),1),top)
    end()
def bell(x,y,sz,ang):
    begin(f'translate({x} {y}) rotate({ang}) scale({sz})')
    p('M0 -7 L0 14',None,INK,5)
    p('M0 -7 L0 14',None,GOLD,2)
    c(0,17,4,RED,INK,1.7)
    c(0,0,3,GOLD,INK,1.4)
    p('M-9 14 Q-6 13 -6 7 Q0 -5 6 7 Q6 13 9 14 Z',GOLD,INK,1.7)
    p('M-2 4 Q-4 11 -1 13 L-7 13 Q-6 5 -2 4 Z',RUST)
    p('M2 5 L3 11',None,IVORY,2.5)
    p('M-8 12 H8',None,INK,1.3)
    p('M0 19 Q6 23 -3 34 L-2 23 L-5 30 Z',RED,INK,1)
    end()
w('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 412" width="690" height="412" stroke-linejoin="round" stroke-linecap="round">')
style("sky",INK,BLUE,MINT,'#efcc83','#f9c168')
style("flame",'#c82e25','#ed4328','#fb8844')
style("sea",BLUE,INK)
style("face",JADE,BLUE,DEEP,INK)
style("patina",GOLD,RUST,DEEP)
style("bronze",INK,DEEP,BLUE)
box(0,0,690,362,'url(#sky)')
for j in range(300):
    x=round(U(-30,690),1);y=round(U(0,280),1)
    box(x,y,round(U(1,90),1),round(U(.2,1.3),1),IVORY,o=round(U(.06,.22),2))
for j in range(104):
    c(round(U(0,690)),round(U(0,168)),round(U(.2,1.05),2),IVORY)
for r,sw in [(129,.8),(122,.5),(116,1),(109,2.3)]:c(419,151,r,None,GOLD,sw,.83)
c(419,151,104,'url(#flame)',IVORY,1.8)
for j in range(20):
    y=round(U(75,230),1)
    box(410-(106**2-(151-y)**2)**.5,y,U(80,215),U(.25,1.3),IVORY,o=.38)
for params in [(20,86,1.2),(115,65,.69),(582,45,1),(684,89,.94),(364,89,.56),(529,103,.47),(634,154,.81),(118,145,.63)]:wind(*params)
# Sheets of pale lightning and diving swifts
p('M-15 1 L42 27 L30 30 L101 65 L86 65 L126 101 L79 64 L88 63 L21 30 L33 28 Z',GOLD,None,1,.6)
p('M47 44 L62 80 L45 72 L70 115 L38 66 L57 75 Z',GOLD,None,1,.47)
def swift(x,y,sz,ang,col):
    begin(f'translate({x} {y}) scale({sz}) rotate({ang})')
    p('M-17 -7 Q-7 -7 -1 -2 Q6 -8 15 -6 Q8 -6 0 3 Q-7 -4 -17 -7',col)
    end()
for v in ((48,139,.77,18),(92,119,.72,-22),(74,155,.38,-21),(146,104,.47,17),(164,83,.36,-24),(624,107,.52,14),(667,135,.55,-40),(649,126,.31,-19)):
    swift(*v,INK)
for v in ((472,69,.44,24),(449,55,.51,-23),(436,74,.35,-17)):
    swift(*v,IVORY)

# Far shore
for j in range(3):
    for x in range(-16,740,39):
        y=round(U(180+j*26,236+j*20));p(f'M{x-90} 291 L{x-23} {y+39} l22 -39 12 17 12 -6 L{x+108} 291 Z',[JADE,BLUE,DEEP][j],SKIN,.65,.75)
box(0,272,690,140,'url(#sea)')
for j in range(138):
    box(round(U(0,690)),round(U(273,371)),round(U(4,80)),.9,SKIN,o=.45)
sail(641,285,.39,-7)
whitecap(666,230,.65,-1,DEEP,MINT)
whitecap(51,232,1.2,1,BLUE,MINT)
# Flooded city
for j in range(16):
    x=150+j*16
    pagoda(x,194+(220-x)*.15+U(-12,6),U(.28,.5),rng.randrange(2,6))
for x,y,s,n in [(154,206,.58,4),(196,188,.75,4),(219,179,.63,2),(241,189,.8,4),(288,159,1.04,6),(339,159,.79,4),(365,169,.58,5),(394,163,.5,3)]:pagoda(x,y,s,n)
p('M124 232 L145 188 L172 190 L177 173 L210 176 L228 165 L245 165 L258 145 L312 143 L321 150 L340 148 L360 157 L399 145 L429 189 L180 266 Z',INK,INK,3)
for x in range(170,391,13):
    y=int(168+(300-x)*.12)
    p(f'M{x-7} {y} l11 -4 5 26 -21 32 Z',DEEP,JADE,1)
for x,y,s,n in [(188,210,.53,3),(226,190,.69,3),(275,173,.7,2),(325,179,.54,3),(366,161,.47,3)]:pagoda(x,y,s,n)
# Seawall, flying eaves and cliff steps
p('M124 230 Q130 211 142 199 L147 184 L164 184 L167 199 L181 192 L185 184 L202 184 L208 196 L220 196 L225 215 Z',INK)
for x,y,bays in ((146,185,3),(183,177,4),(230,173,3)):
    begin(f'translate({x} {y}) rotate(-7)')
    p('M-6 -6 Q6 -3 25 -5 L21 -1 L-2 0 Z',INK,GOLD,.9)
    for j in range(bays):
        box(j*5,1,3.5,5,RUST,INK,.5)
        box(j*5,1,2,3.5,GOLD)
    end()
for x,y in [(146,195),(142,200),(137,205),(134,210)]:
    p(f'M{x} {y} L{x+10} {y-3}',None,SKIN,1.1)

# Great body and raised head
body='M48 344 Q92 256 147 215 Q194 181 257 175 L323 158 Q390 128 440 136 C486 120 527 91 563 91 Q606 95 597 145 Q595 172 556 196 Q515 210 475 232 L466 284 C407 358 297 385 151 374 Z'
p(body,'url(#face)',INK,6)
cut(body,'hide')
for j in range(30):
    p(f'M{50+j*4} 313 Q{144+j*3} {174+j*2} 324 {152+j*4} T636 {100+j*3}',None,MINT if j%4 else IVORY,U(.35,1.4),.46)
for j in range(8):
    for k in range(10):
        x=303-k*29+j%2*11;y=163+13*j+(300-x)**2*.0017
        begin(f'translate({x},{y}) rotate({-12-k*3})')
        p('M13 0 Q15 8 -21 18 L-12 5 L-16 4 L-7 -1 Z',[JADE,BLUE,BLUE,DEEP,DEEP,DEEP,INK,INK][j],INK,1.7)
        p('M10 3 Q0 9 -17 15 L-10 10',None,MINT,1.1)
        end()
end()
# Deep aperture and upper comb. Cut the profile dark within.
p('M550 156 Q412 132 373 232 Q329 313 425 307 Q486 297 574 241 Q486 239 493 225 Q527 203 579 169 Z',MAROON,INK,4)
p('M500 184 Q601 128 566 155 Q534 204 468 240 L402 228 Z',INK)
p('M529 210 Q466 247 454 251 L400 255 L393 220 Z',MAROON)
p('M568 241 Q515 242 491 229 Q454 216 411 247 Q419 295 553 264 Z',RED,INK,2)
p('M561 242 Q498 255 458 239 Q477 239 490 234 Q514 246 561 242',LAVA)
for j in range(13):
    x=467+j*7.9
    y=218-3.8*j
    h=16+(j%3)*4
    p(f'M{x:.1f} {y:.1f} q4 {h-4} -2 {h} l12 -{h+4} Z',SKIN,INK,1.6)
for j,(x,y,h) in enumerate([(564,165,35),(544,174,31),(521,187,29),(493,201,27),(468,218,21)]):
    p(f'M{x} {y} q3 {h*.5:.1f} -11 {h} q19 -9 25 -{h+6} Z',IVORY,INK,2)
    p(f'M{x+7} {y-2} q-4 {h*.7:.1f} -15 {h-2}',None,RUST,.95)
for j in range(14):
    x=457+j*6;y=275-j*1.3
    p(f'M{x} {y} l-7 {-U(12,21)} l14 19 Z',SKIN,INK,1.45)
for x,y,h in ((534,265,32),(549,255,32),(478,272,23)):
    p(f'M{x} {y} q0 -10 -13 -{h} q20 9 28 {h-4}',IVORY,INK,1.8)
    p(f'M{x+3} {y-2} q-4 -10 -16 -{h-2}',None,RUST,1.3)

jaw='M237 357 Q373 265 435 274 Q529 272 570 237 Q586 238 574 258 C524 312 417 375 300 387 Z'
p(jaw,SKIN,INK,4)
cut(jaw,'jaw')
for i in range(15):p(f'M{610-i*7} 239 Q{499-i*6} {342-i*4} {365-i*11} 380',None,INK if i%2 else IVORY,2.1)
end()
p('M330 297 Q362 242 431 253 Q476 276 570 238 L566 252 Q492 295 425 288 Q375 288 330 297 Z',JADE,INK,3)
p('M352 284 Q458 302 568 243',None,GOLD,3)
# Horned visor
p('M346 218 Q397 140 430 133 Q510 96 558 91 Q578 87 594 109 C618 137 593 166 580 170 Q523 183 475 219 Q456 243 394 238 Z','url(#face)',INK,4)
p('M389 175 Q427 131 478 124 Q572 73 591 111 Q572 101 538 116 L455 162 Z',JADE,INK,1.9)
p('M433 139 Q464 133 527 104 Q578 81 596 118 Q585 86 536 103 Q473 136 433 139',GOLD)
for j in range(6):
    p(f'M{542+j*9} {166-j*2} q26 -58 {-15+j*3} {-53-2*j}',None,INK,1.6)
p('M574 152 Q577 125 567 119 Q579 118 585 126 Q585 143 574 152',INK,GOLD,1)
p('M440 218 Q486 183 520 173 Q591 162 600 136 Q587 174 548 181 Q490 200 445 236',JADE,INK,3)
p('M453 218 Q506 186 547 177 T599 148',None,IVORY,2.4)
# Paired tidal horns and jacquard stripes
p('M475 123 Q505 118 538 69 Q538 102 523 112 Q493 122 475 123 Z',INK,INK,3.3)
p('M494 115 Q514 103 535 78 Q529 111 494 115 Z',JADE,GOLD,1.25)
p('M510 109 Q529 93 535 83',None,INK,1.25)
p('M536 110 C562 110 599 69 606 46 Q604 92 578 116 L553 121 Z','url(#patina)',INK,3)
p('M551 110 Q584 98 603 57 Q593 91 567 111',None,IVORY,1.7)
for j in range(6):
    p(f'M{579+4*j} {107-j*7} l{4+j*.43} -1',None,INK,1.5)
p('M439 142 Q462 125 493 125 L475 134 Z',GOLD,INK,1)
p('M489 144 Q503 119 553 115 Q526 122 516 144',JADE,INK,2)
for j in range(6):
    p(f'M{521+j*6} {170-j*2} q21 -21 {15-j*1.4} {-45-j*.5}',None,INK,1.6)
p('M547 122 Q578 104 590 125 Q576 111 551 135 Z',JADE,INK,2)
p('M564 109 Q590 104 598 129',None,GOLD,1.45)
# Lower lip and slatted throat
p('M439 229 Q471 207 513 189 Q561 169 576 165 L570 178 Q487 205 442 242 Z',INK)
p('M447 228 Q505 194 574 174',None,GOLD,1.2)
p('M474 208 L508 192',None,IVORY,1.65)

# Eyebrow spear
p('M485 156 Q412 141 345 65 Q367 133 405 151 Q372 151 324 126 Q354 168 407 175 L463 189 Z',BLUE,INK,3.3)
p('M357 89 Q374 126 456 163 Q390 143 357 89 M344 141 Q373 162 433 172',None,GOLD,2.3)
p('M414 172 Q468 142 519 130 Q482 165 462 179 Q440 196 414 172 Z',INK,INK,2.7)
p('M423 174 Q445 164 485 156 Q450 195 423 174 Z',RED,LAVA,2.1)
c(453,170,10,GOLD,INK,2)
c(453,170,5,RED)
p('M454 162 l3 8 -5 8 -2 -8 Z',INK)
c(457,166,2.8,IVORY)
p('M425 192 Q440 208 479 177 Q453 212 416 204 Z',MINT,INK,2)
p('M446 155 Q480 145 504 133 Q487 147 465 154',GOLD)
for j in range(7):
    p(f'M{474+j*6} {187-j*2} q25 -23 30 -45',None,JADE,1.55)
# Rivets and gilt rain path
for j in range(6):
    x=445-12*j;y=157-6*j-.43*(j**2)
    c(x,y,2.4,GOLD,INK,1.1)
for j in range(13):
    x=478+8*j;y=201-3.35*j
    c(x,y,1.55,INK)
    c(x+.2,y-.5,.74,IVORY)

# Gill plates
for j in range(4):
    x=389-j*26;y=180+j*7
    begin(f'translate({x},{y}) rotate({-10-j*3})')
    p('M-33 -33 Q22 2 28 52 L36 105 L30 137 Q18 71 -6 50 L-38 18 L-5 27 L-31 3 L-10 4 Z',BLUE,INK,3.6)
    p('M-21 -20 Q23 17 24 86 L2 41 L-25 24 L6 35 L-9 15 L4 18 Z',INK)
    p('M-18 -20 Q27 18 30 95 M-23 9 L2 22',None,MINT,1.35)
    p('M0 5 Q12 18 19 44 L8 23 Z M1 34 Q17 48 20 74 L8 49 Z',RED)
    p('M3 37 Q10 45 16 61',None,LAVA,1.1)
    p('M15 50 Q31 80 31 130 Q28 78 15 50',GOLD)
    for t in range(4):c(24+t*1.7,36+t*9.4,1.5,GOLD,INK,.95)

    end()

# Pelagic wing
wing='M319 266 Q264 218 209 229 Q133 243 64 235 Q119 267 156 267 L108 276 Q150 295 226 287 L166 313 Q237 308 293 285 Z'
p(wing,BLUE,INK,5)
cut(wing,'wing')
for j in range(10):
    p(f'M{57+j*10} {234+j*10} Q{149+j*15} {248+j*6} 294 {251+j*3}',None,[MINT,INK,JADE][j%3],2)
end()
p('M78 238 Q121 245 192 233 Q256 218 312 261',None,GOLD,2.5)
p('M260 237 Q294 248 318 267 Q268 283 241 295 Q275 281 298 268 Q269 252 260 237',DEEP)
p('M268 241 Q294 257 314 266 Q286 273 245 295',None,JADE,1.2)
# Carved leading edge
for j in range(11):
    x=136+j*11;y=245-7*sin(j*.27)
    p(f'M{x} {y} l7 1 10 12 -9 -2 Z',INK,JADE,1)
    c(x+5,y+3,1.2,IVORY)
p('M130 243 Q161 241 202 233 Q250 224 284 246',None,IVORY,1.3)

# Whiskers streaming in the offshore gale
def cord(d,tone,h):
    p(d,None,INK,h+2.5)
    p(d,None,tone,h)
cord('M441 224 Q419 241 400 236 C348 204 290 277 226 241 C190 218 119 266 109 203 Q108 180 133 160',GOLD,2)
p('M113 187 Q117 168 144 145 Q145 163 120 178 Z',RED,INK,1.5)
p('M138 156 Q135 164 114 182',None,GOLD,1.4)
cord('M442 229 Q422 246 401 241 C328 212 293 285 214 246 Q188 234 116 232',SKIN,1.15)


# Short beard roots
p('M436 228 Q422 245 390 234 Q423 238 441 220',JADE,INK,1.3)
# Chain catches a lantern at the city's gate
c(171,158,7,INK,GOLD,1)
c(171,158,4,RED,IVORY,.75)
p('M171 163 L164 184 L172 179 L174 186 L175 169',RED,INK,1)

# Tendons
for j in range(8):
    p(f'M{197+j*12} {298+j*3} Q{270+j*6} {294+j*3} {284+j*11} {279+j*2}',None,JADE,.84)

# Nine bells strung around the branchial frill
rope=[(220,148),(247,162),(272,175),(295,190),(317,207),(338,226),(358,248),(376,272),(391,297)]
d='M176 154 Q193 132 221 148 Q319 190 358 248 Q386 278 391 297 L414 345'
p(d,None,INK,10)
p(d,None,RUST,6)
p(d,None,GOLD,3)
for j,(x,y) in enumerate(rope):bell(x,y,1.14+j*.011,-6+j*2)
p('M583 166 Q619 184 648 166 Q627 188 582 170',GOLD,INK,1)
p('M573 171 Q610 202 652 187 Q603 210 573 175',GOLD,INK,1)

# spray and boats
for j in range(2):
    p(f'M0 {334+j*36} q41 -30 80 -9 t90 0 t90 -8 t90 14 t90 0 t79 -19 t121 19 l55 -12 v180 h-702 Z',[BLUE,DEEP][j],MINT,2)
for x,y,sz,m in [(14,277,1,1),(159,316,.69,1),(276,340,.94,-1),(531,302,.84,-1),(677,292,1.26,-1)]:
    whitecap(x,y,sz,m,BLUE,MINT)
sail(113,360,.69,10)
sail(437,359,.51,-12)
sail(568,378,1.07,-13)
for x,y,sz,m in [(0,336,.97,1),(209,371,.73,-1),(321,364,1.12,1),(679,366,1.12,-1)]:
    whitecap(x,y,sz,m,DEEP,IVORY)
# Hairline surf
p('M-1 380 Q65 380 88 374 Q150 374 183 379 Q247 402 315 393 Q390 362 488 389 Q525 411 619 377 Q664 350 694 373 V430 H-1 Z',DEEP,INK,1.7)
for j in range(3):p(f'M-1 {384+j*3} q46 15 89 0 q39 -13 95 -5 q64 23 132 -1 q75 -18 166 4 q37 29 137 -5 q45 -27 75 -4',None,[JADE,MINT,INK][j],1.1)

# Foreground rip currents
for x,y,sc in [(113,361,.7),(436,360,.5),(575,376,1.12)]:
    begin(f'translate({x} {y}) scale({sc})')
    p('M-50 -12 q24 16 60 4 q23 -9 43 -4 q-12 1 -19 9 q-32 13 -64 6 Z',JADE,INK,1)
    p('M-57 -10 q5 -2 10 2 l9 -2 q9 -4 10 3 q10 -3 19 0 q5 -5 11 -1 q9 -6 14 -2 l7 -2 q8 -5 16 -1 q12 -7 20 -3 l-13 5 q-3 7 -22 6 q-23 12 -57 5 Z',IVORY)
    p('M-48 -6 Q-10 4 39 -10',None,MINT,1.5)
    end()
for j in range(17):
    y=396+j*2.15
    d=f'M-21 {y:.1f}'
    for k in range(5):
        d+=f' q23 -{(13+10*sin(k*2.27)+j*.1):.2f} 72 0 t78 1'
    d+='v140H-21 Z'
    p(d,DEEP if not j else None, [INK,MINT,JADE,INK][j%4],1.4)


# Streaks of white water
for j in range(32):
    x=round(U(-24,714));y=round(U(389,410))
    p(f'M{x} {y}q6 -2 18 0',None,IVORY,.75,.8)
for x,y,radius in [(337,338,56),(670,319,50),(45,302,57),(223,346,35),(589,363,33),(138,354,34),(610,293,36),(62,233,54)]:
    for j in range(38):
        v=U(-2.91,.5);r=U(10,radius)
        c(round(x+1.37*cos(v)*r),round(y+.7*sin(v)*r),round(U(.42,1.54),2),IVORY)

# Gilt salt stains
for j in range(8):
    p(f'M{485+j*7} {225-j*3} l8 -5 -6 6 Z',GOLD)

# Backlit sailors and running rigging
begin('translate(568 378) rotate(-13) scale(1.07)')
for x,y in ((-9,-10),(30,-12),(-2,-9)):
    c(x,y-7,1.9,INK)
    p(f'M{x} {y} l0 -5 l-2 2',None,INK,2.15)
    p(f'M{x-2} {y-9} l2 -1 3 1',None,GOLD,1.1)
p('M-29 -10 L5 -72 L37 -10 M-40 -10 L-16 -50',None,INK,.8)
end()

# Block grain and gilt sparks
for j in range(4500):
    x=rng.randrange(690);y=rng.randrange(412);l=round(U(.3,3.5),1)
    p(f'M{x} {y}l{l} -.35',None,INK if j%2 else IVORY,.56,U(.06,.25))
w('</svg>')
root=Path(__file__).resolve().parent
(root/'ninth.svg').write_text('\n'.join(a),'utf8')
if '--svg-only' not in sys.argv:
    chrome=Path(os.environ.get('PROGRAMFILES','C:/Program Files'))/'Google/Chrome/Application/chrome.exe'
    cmd=[str(chrome),'--headless','--disable-gpu','--hide-scrollbars','--disable-background-networking','--no-first-run','--no-default-browser-check','--disable-extensions','--user-data-dir='+str(root/'raster-profile'),'--window-size=690,412','--force-device-scale-factor=1','--screenshot='+str(root/'ninth.png'),(root/'ninth.svg').as_uri()]
    subprocess.run(cmd,check=True,capture_output=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
