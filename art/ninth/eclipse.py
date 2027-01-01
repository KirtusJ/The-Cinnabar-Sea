"""Eight bells ring. Under the red eclipse the creature asks a question."""
from coasts import *
start()
rng.seed(321)
K='#0c121f';N='#112736';B='#164354';L='#227375';Z='#56a497';T='#9dc8a7'
I='#fff2b6';G='#f4ba53';A='#c37332';R='#da3920';O='#fc6a2e';P='#5b2024';D='#2d1724';M='#8a2820'
def gradient(id,*cols):return style(id,*cols,circular=True)
sky=style('pyre',P,'#a2281c','#e35425','#f99837','#fec357')
sea=style('goldsea',A,P,D,B,N,K)
flare=gradient('flare',I,(G,.46),(O,0))
spark=gradient('spark',I,G,(O,.35),(R,0))
halo=gradient('rim',K,D,D,P)
carapace=style('bronze',G,A,P,D,K)
patina=style('patina',B,N,N,K)
veil=style('veil',L,B,N)
onyx=style('onyx',N,K,K,D)
shimmer=style('shimmer',A,G,I,G)
ash=style('ash',T,Z,B,N)
blade=style('blade',G,A,P,N)
red=style('stair',P,R,M,D)
redmouth=style('mouth',K,D,M,O)
box(0,0,690,321,sky)
# Eclipse and hieratic calendar halos
for j in range(178):
    t=pi*2*j/178
    begin(345+cos(t)*148,159+sin(t)*148,U(.9,1.7),degrees(t))
    p(f'M0 -6 L{U(10,198):.0f} 0 L0 5 Z',G if j%3==0 else R,None,1,U(.12,.36))
    end()
paper(-40,0,750,282,482,G,.26)
c(345,159,237,flare)
for j,r in enumerate((202,193,173,165,160,151)):
    c(345,159,r,None,G if j not in (1,5) else I,1+j*.13,.65)
for j in range(96):
    begin(345,159,1,j*3.75)
    line('M0 -166 V-173',I,.94,.72)
    if j%4==0:p('M0 -176 L4 -181 L0 -190 L-4 -181 Z',O,G,.95)
    if j%8==0:c(0,-193,2.65,I)
    end()
c(345,159,156,G)
c(345,159,151,I)
c(345,160,142,halo,I,3.3)
c(345,164,130,D,M,1.55)
c(345,159,121,K,D,1.5)
for k in range(112):
    t=U(0,2*pi);r=U(73,136)
    c(345+cos(t)*r,160+sin(t)*r,U(.43,1.22),G,None,1,U(.44,.8))
# Funeral clouds in layered curls
def bank(x,y,sz,ud,fg,edge):
    begin(x,y,sz,0,ud)
    p('M-186 -1 L-74 -4 Q-62 -20 -43 -16 Q-38 -29 -20 -25 C-3 -60 28 -32 38 -22 Q54 -25 64 -12 Q83 -16 93 -8 L180 -7 L87 -2 L134 -1 L83 4 L114 6 L35 8 L10 13 L-13 9 L-52 13 L-129 11 L-67 5 L-194 3 Z',fg,edge,1.3)
    for j in range(4):
        v=j*2.4
        line(f'M{-132+8*j} 1 L{-70+j*2} {v-2} Q-52 {-20+v} -39 {-8+v} Q-34 {-24+v} -16 {-18+v} Q-5 {-37+v} 20 {-27+v} Q42 {-17+v} 23 {-6+v} Q12 {v} 6 {-8+v}',edge,1.3,.75)
    line('M-51 -8 C-33 -2 -29 -15 -29 -8 Q-28 -3 -36 -3 M34 3 Q54 -17 64 -8 L83 -3 L60 -4 L54 1',edge,1.3)
    end()
for v in ((12,47,1.38,1,D,A),(191,17,.76,-1,P,O),(599,34,.96,1,P,O),(688,89,1.22,-1,D,A),(154,86,.6,1,M,G),(8,140,.82,1,P,A),(497,91,.48,-1,M,O),(620,149,.75,-1,M,G),(85,182,.51,-1,M,O)):
    bank(*v)
# Lightning threads catch the procession
for x,y,sz,side in ((124,-9,1,-1),(601,20,.88,1)):
    begin(x,y,sz,0,side)
    d='M0 -10 L22 56 L10 52 L63 129 L36 109 L70 191 L17 93 L42 109 L-7 41 L15 49 Z'
    p(d,G,I,1.55)
    line('M35 113 L12 129 L17 133 L-10 162 M16 48 L53 56 L48 62 L100 91 L73 82 L83 98',G,1.35)
    end()
# Low fortified shores
for j in range(3):
    for m in range(-2,17):
        x=m*45+U(-5,7);y=198+20*j+U(-22,19)
        begin(x,y,.75)
        p('M-52 139 L-43 26 L-19 21 L-11 -3 L11 9 L26 34 L42 41 L59 150 Z',[M,P,D][j],D,1.7)
        line('M-35 43 V32 L-13 27 L-8 4 L4 9',A,1.1)
        end()
box(0,272,690,140,sea)
for j in range(233):
    box(U(-26,690),U(273,412),U(3,57),U(.3,1.7),[O,G,I,B][j%4],o=U(.21,.63))
# Sinking coastal villages
for x,y,h,sz in [(5,226,3,.48),(99,260,3,.53),(143,246,4,.46),(556,217,3,.49),(576,237,3,.71),(644,233,4,.91),(676,201,3,.5)]:
    tile(x,y,h,sz,D,P,A,G,O,R)
# A row of houses rises from an impossibly steep horizon
for n in range(17):
    x=148+n*24;y=128+.00161*(x-345)**2+U(-7,7)
    tile(x,y,rng.randrange(1,5),U(.29,.49),K,P,A,G,O,R)
# Spine towers
for x,y,h,sz in ((215,156,4,.79),(258,146,4,.9),(298,125,3,.79),(345,126,4,1.02),(394,124,3,.73),(434,145,4,.89),(478,153,3,.76)):
    c(x,y-13*h*sz,54*sz,flare,o=.4)
    tile(x,y,h,sz,K,N,A,G,I,R)
for x0,y0,x1,y1 in ((214,64,258,39),(258,39,345,13),(345,13,434,39),(434,39,478,74)):
    d=f'M{x0} {y0} q{(x1-x0)/2} {(y1-y0)/2+36} {x1-x0} {y1-y0}'
    line(d,K,1.87)
    line(d,G,.66)
    for j in range(5):
        t=(j+1)/6
        x=x0+(x1-x0)*t;y=y0+(y1-y0)*t+72*t*(1-t)
        line(f'M{x:.1f} {y:.1f}v6',A,.92)
        c(x,y+5,8,flare)
        c(x,y+5,2.9,O,G,.7)
# Back wakes
for x,y,sz,sd in ((117,215,.86,1),(602,212,1.03,-1),(1,195,1.51,1),(708,219,1.69,-1)):
    curl(x,y,sz,sd,B,L,Z,T,K)
# Body, grouped from its central spine
begin(345,0)
p('M-222 271 Q-220 189 -153 142 L-123 143 Q-72 88 0 98 Q62 90 116 139 L145 126 Q213 168 221 274 L137 339 L-147 354 Z',patina,K,5)
for side in (-1,1):
    begin(0,0,1,0,side)
    # Wings reach out of the deluge
    wing='M150 207 C184 125 252 151 301 93 Q293 156 238 178 Q265 181 289 166 Q266 215 223 219 Q239 224 245 222 C234 249 211 259 193 249 Z'
    p(wing,veil,K,4)
    cut(wing,'wing'+str(side))
    for j in range(19):
        line(f'M151 {203+j*2} Q192 {152+j*8} 239 {147+j*5} T306 {90+j*8}',[Z,B,K][j%3],1.79)
    p('M196 183 Q277 148 298 102 Q275 162 196 183',G)
    p('M197 206 Q257 197 284 173 Q257 198 197 206',G)
    end()
    line('M173 185 C214 145 260 141 300 96',G,2)
    # Horn crescent, riveted and inlaid
    outer='M62 124 C132 122 181 90 191 15 C206 58 199 133 141 172 L89 165 Z'
    p(outer,blade,K,4.7)
    cut(outer,'horn'+str(side))
    for j in range(9):
        line(f'M{198-j*2} {22+j*2} Q{218-j*9} {137-j*5} {97-j*7} {175-j*8}',[G,A,K][j%3],1.59)
    end()
    p('M89 127 Q171 121 191 24 Q198 123 103 150 Z',K,G,1.66)
    p('M126 125 Q173 108 188 46 Q170 113 131 136 Z',O)
    p('M115 131 Q165 121 186 67 Q160 128 124 138',T)
    for x,y,sz in ((185,74,.91),(175,96,1),(159,115,1.12),(136,131,1.21)):
        begin(x,y,sz,28)
        p('M0 -7 L4 0 L0 7 L-4 0 Z',G,K,1)
        c(0,0,2.18,R)
        end()
    # Collar and great charcoal cheek fins
    p('M65 132 Q136 102 172 144 L200 136 L196 187 L228 187 L214 222 L236 240 L224 267 L248 304 Q204 316 184 296 L170 330 L101 297 Z',veil,K,4)
    for j in range(5):
        begin(143+j*6,125+j*30,1,1+j*6)
        p('M-35 10 Q-12 -2 7 5 L49 3 L32 23 L65 21 L43 47 L0 46 Z',N,K,2.84)
        p('M-9 8 L42 8 L23 29 L56 25 L35 39 L4 36 Z',L)
        p('M-13 10 L31 11 L10 28 L30 32 L11 33 Z',K)
        line('M-11 9 L39 8 L19 31 L52 27',T,1.23)
        c(8,19,3.5,A,K,1.4)
        end()
    # Midface
    p('M-2 108 L59 101 Q122 112 148 169 L170 182 Q190 222 169 274 L130 321 L-2 295 Z',patina)
    p('M-3 103 Q77 98 119 138 L144 171 L160 225 Q147 217 124 222 L103 189 L7 155 Z',veil,K,3.4)
    for j in range(10):
        line(f'M0 {107+j*3} Q{72-j*2} {99+j*3} {100+j*2} {123+j*7}',Z,1.25)
    end()
# Cavity
aperture='M-165 240 C-159 196 -89 186 -51 181 Q0 172 51 181 C89 186 159 196 165 240 Q178 303 94 329 Q4 351 -99 333 Q-178 313 -165 240 Z'
p(aperture,redmouth,K,8)
cut(aperture,'maw')
for j in range(5):
    line(f'M{-165+j*5} 338 Q{-203+j*22} {182+j*9} 0 {182+j*10} Q{203-j*22} {182+j*9} {165-j*5} 338',[R,M,D,P,K][j],7)
p('M-89 329 Q-121 217 0 222 Q116 217 89 329 Z',K)
# An unlit tide runs out of a gate in the throat
c(0,300,92,spark)
c(0,287,57,None,O,1.3,.76)
c(0,287,53,None,G,1.03,.78)
for j in range(8):
    for side in (-1,1):
        x=side*(9+j*7.3)
        y=216+.0053*x*x
        line(f'M{x} {y-18} V{y}',A,.9)
        c(x,y,2.56,G,K,.78)
        c(x,y,1.14,I)
for j in range(9):
    line(f'M{-76+j*2} {302+j*3} Q0 {293-j} {76-j*2} {302+j*3}',G,1)
for x in (-51,51):
    c(x,261,22,flare)
    tile(x,279,2,.32,K,D,A,G,G,R)
tile(0,277,3,.66,K,D,M,G,I,R)
for x in (-16,16):
    box(x-1.5,269,3,24,P,G,.56)
    line(f'M{x-1} 266 V284',K,1.6)
for j in range(9):
    t=11+j*3
    box(-t,280+j*3,t*2,3,P,G,.64)
end()
for side in (-1,1):
    begin(0,0,1,0,side)
    # Underlip
    p('M164 227 Q196 303 139 333 Q109 350 -1 367 L-1 317 Q123 319 164 227',ash,K,4)
    for j in range(14):
        line(f'M{4+j*11} {322-j*2} l{28-j} {40-j}',K,2.17)
    for j in range(10):
        begin(77+j*9.6,328-6*j,1,-5+j*1.25)
        p(f'M0 0 L-4 -{14+j%3*6} L14 0 Z',T,K,1.6)
        end()
    p('M129 310 Q144 295 166 237 Q138 256 139 254 Q135 267 129 310',I,K,3.5)
    p('M141 264 Q130 281 130 302 Q142 299 158 248 Q146 271 136 282 Z',A)
    line('M135 300 L145 274',G,1.93)
    # Amber hanging baleen
    for j in range(14):
        x=4+j*10.9;y=177+.00181*x*x
        begin(x,y,1,j*.31)
        h=40-(j%3)*4
        p(f'M-6 0 L-6 {h-10} L4 {h} L6 -3 Z',G,K,1.75)
        line(f'M2 0 L1 {h-7}',I,2.05)
        end()
    for x,y,h in ((93,201,38),(119,206,56),(143,222,46)):
        begin(x,y)
        p(f'M-7 -5 Q-3 {int(h*.45)} -20 {h} Q11 {int(h*.59)} 10 -5 Z',I,K,2.4)
        p(f'M5 5 Q6 {int(h*.54)} -18 {h-1} Q0 {int(h*.54)} 5 5',A)
        end()
    # Angular submerged brow blades
    p('M9 122 Q84 81 172 109 L145 123 Q99 165 51 161 L29 148 Z',K,G,1.85)
    p('M25 141 Q70 119 162 112 Q80 171 42 147 L39 154 Z',N)
    p('M37 138 Q97 129 145 118 Q111 149 58 147 L74 152 Z',Z,K,2)
    p('M73 110 Q107 99 153 113 Q108 115 67 134 L37 137 Z',N,B,1.4)
    line('M75 122 Q108 105 151 111 M45 133 L127 114',L,1.1)
    for j in range(5):c(72+j*12,114-2.22*sin(j*.65),1.9,G,K,1.16)
    line('M42 138 Q99 133 143 119',I,1.54)
    p('M37 150 Q66 149 121 130 Q150 124 172 138 Q140 143 111 162 Q78 180 56 166 Z',K)
    # Narrow slit eyes
    p('M52 155 Q99 145 134 137 Q89 191 52 155',O,G,2.5)
    c(92,155,43,spark,o=.75)
    c(92,153,13,G,K,2.68)
    c(92,153,9,I)
    p('M92 143 Q99 154 92 163 Q85 155 92 143 Z',P)
    c(87,149,3,'#fffade')
    c(96,158,1.6,'#fffade')
    c(94,149,1.2,I)
    line('M99 155 L133 151',I,1.22,.86)
    p('M48 161 C78 193 115 161 147 142 Q120 190 94 184 Q63 187 48 161',L,K,2.4)
    line('M69 172 Q107 185 143 147',T,1.86)
    for j in range(4):c(107+j*10,183-6*j,2.07,G,K,1)
    for j in range(3):
        line(f'M{122+j*6} {157+j*3} l6 -7',K,1.32)
    line('M61 182 Q79 187 96 185',T,1.16)
    # Greaves and tusk joints on the face
    p('M130 173 Q146 156 180 147 L159 183 L197 164 L175 205 L191 199 Q181 250 166 274 L148 203 L124 192 Z',B,K,2.82)
    p('M140 175 L168 156 L151 197 L184 179 L170 200 L157 207 Z',L)
    line('M136 176 L172 155 L152 191 L187 175 L161 211',T,1.7)
    # A broad jaw crest
    p('M-3 149 Q33 140 59 166 Q74 182 105 188 Q141 195 154 219 Q104 200 58 197 L-3 184 Z',B,K,3)
    line('M0 178 Q91 188 148 213',G,2.77)
    p('M95 204 Q151 220 161 239 Q139 224 103 215',L,K,2.13)
    line('M107 212 Q135 220 147 227',T,1.4)
    for j in range(4):line(f'M{41+j*12} {183+j*2} l3 3',K,1.37)
    p('M30 164 Q58 162 72 186 Q52 166 34 179 Z',K)
    p('M24 168 Q32 146 53 169 Q34 157 31 174 Z',T)
    # Flaring cirri witness a tide in reverse
    d='M70 185 Q114 180 161 204 C222 238 314 164 271 93 C257 69 219 73 220 110 Q236 147 245 112'
    line(d,K,7.5)
    line(d,A,4.51)
    line(d,I,1.75)
    p('M245 112 Q229 105 233 89 Q249 97 245 112 Z',R,G,1.38)
    d='M144 210 Q206 230 247 211 Q266 203 286 175 Q276 221 226 228 Q194 234 144 210'
    p(d,shimmer,K,1.8)
    # Four gill bells on either side of the mask
    stitch('M157 123 Q214 223 295 107',[K,A,G],8)
    for j,(x,y) in enumerate(((177,150),(208,166),(242,163),(271,138))):
        bell(x,y,1.03+j*.027,-4+j*3,K,G,I,R,P)
    p('M270 141 Q284 128 294 108 Q288 135 282 145 Z',R,K,1.5)
    line('M272 137 Q288 120 292 113',G,1.48)
    end()
# The ninth boss bell sits on the lintel
p('M-50 109 L-30 93 Q0 89 30 93 L50 109 L26 144 L0 171 L-29 141 Z',N,K,3.3)
p('M-41 109 L-12 100 L12 100 L41 109 L12 130 L0 158 L-12 130 Z',carapace,G,1.52)
for side in (-1,1):
    begin(0,0,1,0,side)
    p('M11 107 Q37 102 55 77 Q55 110 31 125 L12 148 Z',B,K,2.82)
    line('M11 112 Q33 111 51 87 Q47 110 27 124',G,2)
    line('M19 117 Q33 115 46 99',T,1.1)
    end()
c(0,119,21,P,G,2.9)
c(0,119,16,K,A,1.1)
bell(0,104,1.38,0,K,G,I,R,P)
p('M-22 149 L0 166 L22 149 L10 179 L0 185 L-10 179 Z',K,G,1.8)
# Nostril plates
p('M-34 175 L0 180 L34 175 L41 187 L0 196 L-41 187 Z',B,K,2.78)
line('M-33 187 Q0 184 33 187',T,1.41)
for side in (-1,1):
    begin(0,0,1,0,side)
    p('M5 177 Q24 156 48 176 Q27 169 17 180 Z',K)
    line('M10 169 Q32 151 52 174',T,1.71)
    end()
end()
# Rupture and foam
for x,y,sz,side in ((62,268,1.25,1),(624,287,1.39,-1),(224,323,.92,1),(492,313,.82,-1)):
    curl(x,y,sz,side,N,B,Z,T,K)
# A crimson stair reaches the dry terrace under the drowned city
for j in range(25):
    y=296+j*2.31+j*j*.11;wd=24+j*1.39+j*j*.096
    h=2.31+j*.22+.8
    p(f'M{345-wd} {y} h{2*wd} l4 {h} H{341-wd} Z',R if j%3==1 else M,K,1.23)
    line(f'M{345-wd} {y} h{2*wd}',G,1.18)
for side in (-1,1):
    begin(345,0,1,0,side)
    p('M29 296 L115 412 H151 L37 296 Z',K,A,1.15)
    for j in range(7):
        y=302+j*9+j*j*1.1;t=30+(y-296)*.86
        box(t,y-19-j*2,4+j,23+j*2,M,K,1)
        c(t+3+j*.41,y-20-j*2,2+j*.55,G,K,.83)
    p('M31 282 L119 368 V376 L30 285 Z',R,K,2)
    end()
# Temple levees flooded at once
for x,y,k,sz in ((25,309,2,1.26),(128,348,2,1.04),(566,352,2,1.16),(658,324,3,1.11)):
    tile(x,y,k,sz,K,P,A,G,I,R)
for x,y,sz,side in ((31,344,1.3,1),(191,347,.82,-1),(598,363,1.25,-1),(477,379,.72,1)):
    curl(x,y,sz,side,N,B,L,I,K)
for side in (-1,1):
    begin(345,0,1,0,side)
    # Side gate of Red Stair, disappearing in foam
    p('M148 314 L347 287 V397 L143 409 Z',N,K,4)
    for j in range(9):
        x=158+24*j;y=318-3*j
        p(f'M{x} {y} v62 h20 v-65 Z',K,A,1)
        p(f'M{x} {y} l5 -21 8 1 6 17 Z',P,K,1.4)
    for j in range(2):
        beam(145,317+32*j,355,282+32*j,12,4,R,K,5.22)
    begin(35,72,.924,-1 if side>0 else 4)
    p('M197 380 L191 242 H218 L237 380 Z',R,K,4)
    p('M158 281 L265 261 L265 283 L155 294 Z',R,K,2.84)
    line('M158 282 L260 265',G,1.72)
    p('M202 375 L198 243 H205 L217 375 Z',M)
    line('M209 243 L228 365',G,2.04)
    for j in range(4):
        p(f'M{190+3*j} {253+33*j} h33 l1 7 h-33 Z',K,G,1)
    # Slanted temple eaves
    p('M161 215 Q176 222 198 177 Q236 223 272 219 Q236 237 171 231 Z',N,K,4)
    p('M161 212 Q177 217 199 182 Q233 216 263 216 L248 223 Q224 221 198 191 Q179 219 164 220 Z',L,G,1.82)
    line('M171 229 L247 231',G,2.41)
    p('M175 232 H238 L228 250 H184 Z',M,K,2.5)
    for i in range(7):box(183+i*7,235,4,9,G,K,.99)
    c(198,180,5.86,G,K,2)
    for i in range(3):
        line(f'M{194+i*4} 157 V175',K,1.5)
    # Brass warning lantern and braids
    line('M181 226 V276',K,2)
    c(181,268,27,flare)
    c(181,267,10,R,K,2.43)
    c(181,267,6,G)
    line('M181 258 V277 M174 263 H188 M174 271 H188',I,1.2)
    # Pennants torn in the wall of spray
    line('M198 177 V158',K,3)
    c(198,158,3.6,G,K,1.3)
    begin(0,35,1,0)
    p('M198 127 Q215 118 238 132 Q253 142 282 123 L275 134 L287 132 Q278 143 265 144 L268 148 Q250 154 230 141 Q217 133 199 144 Z',R,K,2)
    line('M203 132 Q216 122 235 134 Q253 145 275 131',G,1.3)
    c(213,134,5,K,G,1)
    p('M210 133 L213 130 L216 133 L213 137 Z',G)
    end()
    end()
    end()
for x,y,sz,sd in ((66,369,1.47,-1),(598,389,1.46,1)):
    curl(x,y,sz,sd,K,B,Z,I,K)
# Broken rafts in the white water
for x,y,an,sz in ((148,376,-23,.75),(77,412,28,1.2),(522,339,37,.99),(606,387,-11,1.18)):
    begin(x,y,sz,an)
    p('M-22 -4 L18 -6 L25 -2 L12 -1 L16 1 L-14 6 Z',A,K,2.55)
    line('M-19 -3 L12 -4 M-13 1 L9 -2',G,1.24)
    end()
for x,y,sz,sd in ((125,391,1.09,1),(570,371,.86,-1)):
    curl(x,y,sz,sd,K,B,Z,I,K)
# The house guard moves aside
for side in (-1,1):
    begin(345,0,1,0,side)
    begin(78,406,.79)
    p('M-13 0 L-15 -21 L-9 -42 L10 -40 L17 0 Z',K,G,1.8)
    p('M-8 -24 L-8 -10 H9 L9 -27 Z',B)
    box(-10,-4,7,10,K)
    box(6,-4,7,10,K)
    for j in range(3):line(f'M-8 {-11-j*5} H7',L,1.88)
    line('M-16 -34 V-1',A,2.1)
    c(0,-44,11,I,K,2.1)
    p('M-11 -48 Q2 -45 -9 -38 L-13 -39 Z',K)
    c(-7,-44,1.6,I)
    p('M-20 -49 L0 -63 L18 -49 Z',N,G,2.4)
    c(9,-47,3.72,K)
    line('M-9 -49 H13',A,1.55)
    c(0,-62,4,R,K,1.6)
    p('M-12 -34 Q-6 -40 13 -36 L15 -27 Q0 -33 -12 -30',R,K,1.65)
    line('M4 -33 Q24 -40 35 -30',R,3)
    line('M12 -29 L19 -20 L20 -19',K,3.89)
    line('M16 -26 L19 -22',A,1.35)
    line('M18 -4 V-78',K,5.8)
    line('M16 -4 V-78',G,1.84)
    p('M18 -110 L23 -83 L18 -71 L12 -83 Z',I,K,2.12)
    line('M18 -99 V-76',A,1.4)
    p('M18 -79 Q31 -74 17 -61 Q13 -58 18 -53 Q3 -60 14 -76 Z',R,K,1.18)
    end()
    end()
# The red bowl at the head of the stairs
begin(345,371)
c(0,-35,55,spark)
p('M-15 -21 L-25 3 L-16 3 L-6 0 L13 2 L22 6 L12 -24 Z',K,K,2.36)
p('M-10 -22 L-16 -4 L-8 0 L12 -2 L14 -16 L8 -24 Z',P,A,1.22)
p('M-12 -22 Q-3 -31 13 -22 L9 -8 L2 -8 L4 -13 L-6 -8 Z',R,K,1.8)
line('M-10 -23 L0 -15 L9 -23',G,1.75)
p('M-8 -21 Q-20 -16 -23 -25 L-25 -33 L-30 -30 L-29 -17 L-9 -10 Z',K,G,1.4)
p('M10 -24 Q19 -23 26 -30 L30 -27 L28 -18 L14 -11 Z',K,G,1.5)
c(0,-33,11,I,K,2.2)
for x in (-8,8):c(x,-40,5,K)
p('M-17 -37 Q-23 -44 -25 -51 H25 Q24 -43 17 -37 Z',R,K,2.6)
line('M-22 -48 H22',G,2.3)
line('M-15 -40 H15',M,1.5)
p('M-13 -20 Q-36 -19 -52 -20 Q-67 -20 -76 -12 Q-64 -32 -45 -27 Q-31 -28 -21 -34 L-15 -27 Z',R,K,1.78)
line('M-68 -18 Q-51 -24 -42 -24 L-19 -29',G,1.18)
p('M-25 -28 Q-26 -48 -15 -46 L-13 -40 L-19 -36 L-22 -27 Z',K,G,1.3)
p('M20 -24 Q27 -46 15 -45 L12 -37 L17 -37 L18 -26 Z',K,G,1.3)
p('M-10 -3 L-15 2 L-16 8 L-5 8 L-4 0 L5 0 L7 8 L16 8 L14 1 Z',K)
p('M11 -19 Q23 -15 50 -31 C39 -16 25 -16 24 -3 L12 -5 Z',P,K,1.4)
line('M15 -16 Q31 -18 43 -26',O,1.2)
p('M-26 -51 Q-14 -57 -2 -54 Q10 -60 25 -51 Z',I,K,1)
line('M-6 -55 Q-13 -61 -5 -67 Q0 -71 -3 -75 M6 -53 Q1 -60 8 -67',I,1.42)
end()
for x,y,radius in ((200,297,54),(485,319,66),(643,371,45),(76,309,66),(126,381,48),(551,360,42)):
    for j in range(45):
        v=U(-2.91,.5);r=U(10,radius)
        c(round(x+1.25*cos(v)*r),round(y+sin(v)*r),round(U(.42,1.73),2),I)
for j in range(196):
    x=U(-2,690);y=U(-4,412)
    if 185<x<505 and y<310:continue
    line(f'M{x:.1f} {y:.1f} l{U(-4,3):.1f} {-U(1,5):.2f}',G,U(.4,2.4),U(.42,1))
dotgrain(5300,K,I)
finish('ninth3')
