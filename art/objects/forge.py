"""The Common Table | original cut-metal miniatures. Python, Pillow and resvg-py.
Run from the script's directory. Images are supersampled and stored top down.
"""
import math, sys, random, io
from pathlib import Path
from PIL import Image
sys.path.insert(0,'lib')
from resvg_py import svg_to_bytes
for d in ('catalog','icons','source'): Path(d).mkdir(exist_ok=True)
names='seal bell bowl pearl pomander mittens threshold wedding tally moth kite scales lantern compass crown'.split()
ranks=[2,0,1,3,0,0,2,1,1,2,3,0,4,4,4]
palettes={
'g':'fff6ae e7ad50 92532e f8c46b fff1a1 9a5425',
'b':'f8c569 be6c38 6b2a26 ce7037',
's':'e4ffff a7cdce 517b8d bce1dc f9ffec 83a6b1',
'r':'ffb680 f65f39 b52630 5c1428 911a22',
'j':'d8ffc4 69ebba 208678 0c4e51 367c69',
'a':'ffd184 fe9637 d1471c 781f26',
'i':'fffde6 ffd897 c28448 ffe4ae',
'k':'487284 1b3544 06121f 334655 0c1b26',
'l':'baffff 4edeff 1f80c7 143e7a 22629f',
'w':'ffffff fff9e6 b1e0ed 5e8bb2 f9ccb5',
'gem':'ffe1b0 ff6661 f71833 70113c cb1438',
'fire':'ffffff fffab5 ffdb56 e46f24',
}
defs=''
for k,v in palettes.items():
 t=v.split()
 ring=k in ('w','gem','a')
 tag='radialGradient' if ring else 'linearGradient'
 align='cx="35%" cy="28%" r="75%"' if ring else 'x1="12%" y1="0%" x2="78%" y2="99%"'
 defs+=f'<{tag} id="{k}" {align}>'+''.join(f'<stop offset="{i/(len(t)-1)}" stop-color="#{c}"/>' for i,c in enumerate(t))+f'</{tag}>'
def color(c):return f'url(#{c})' if c in palettes else '#'+c if c else 'none'
ink='051720'; flax='ffe8a3'; warm='c88a49'; aqua='c6fffa'
def style(f,c,w,o):return f'fill="{color(f)}" stroke="{color(c)}" stroke-width="{w}" opacity="{o}"'
def p(d,f=None,c=ink,w=3,o=1):return f'<path d="{d}" {style(f,c,w,o)}/>'
def l(d,c=flax,w=2,o=1):return p(d,None,c,w,o)
def e(x,y,r,h,f,c=ink,w=3,o=1):return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{h}" {style(f,c,w,o)}/>'
def q(x,y,r,*a):return e(x,y,r,r,*a)
def t(a,transform):return f'<g transform="{transform}">{a}</g>'
def at(a,x,y):return t(a,f'translate({x} {y})')
def rot(a,r,x=128,y=128):return t(a,f'rotate({r} {x} {y})')
def reflect(a):return a+t(a,'translate(256 0) scale(-1 1)')
def star(x,y,r,c=flax):return at(t(p('M0 -10Q1 -1 7 0Q1 1 0 10Q-1 1 -7 0Q-1 -1 0 -10Z',c,None),f'scale({r/10})'),x,y)
def sun(a,n,x=128,y=128):return ''.join(rot(a,i*360/n,x,y) for i in range(n))
def glow(key,c):return f'<radialGradient id="{key}"><stop stop-color="#{c}"/><stop offset="1" stop-color="#{c}" stop-opacity="0"/></radialGradient>'
def halo(x,y,r,o=1,key='halo'):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{key})" opacity="{o}"/>'
allimages=[]
def draw(body):
 i=len(allimages)
 rank=ranks[i]
 tone=['c79d69','52e7bc','57cdfe','ffbb52','ffd459'][rank]
 if i==13:tone='14d8ff'
 if i==14:tone='ff4943'
 field='<rect width="256" height="256" fill="#102c31"/>'+halo(128,128,129,[.15,.22,.23,.32,.55][rank])
 field+=q(128,128,102,None,tone,.8,.42)+q(128,128,98,None,tone,.6,.25)
 field+=sun(l('M128 30V26',tone,.75,.53),72)
 if rank>=3:
  field+=sun(p('M125 52L128 11L131 52L128 104Z',tone,None,0,.17),24)
  field+=sun(p('M128 14L131 19L128 24L125 19Z',tone,None,0,.8),12)
 field+=sun(l('M13 65V27L27 13H65M8 34L34 8M19 43Q38 40 42 19Q22 21 19 43Z',warm,1.15,.74)+star(15,15,7)+q(29,29,2,tone,None),4)
 rnd=random.Random(i+3)
 for _ in range(24+rank*5):
  a=rnd.random()*6.28; r=rnd.uniform(60,115)
  field+=q(128+r*math.cos(a),128+r*math.sin(a),rnd.uniform(.45,1.5),tone,None,0,rnd.uniform(.25,.92))
 field+=e(128,221,67,7,'071b20',None,0,.58)
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="768" height="768" viewBox="0 0 256 256" stroke-linecap="round" stroke-linejoin="round"><defs>'+defs+glow('halo',tone)+glow('heat','ffdb78')+glow('shine','ffffff')+'</defs>'+field+body+'</svg>'
 stem=f'{i:02}-{names[i]}'
 Path('source',stem+'.svg').write_text(svg,encoding='utf-8')
 img=Image.open(io.BytesIO(svg_to_bytes(svg_string=svg))).convert('RGBA').resize((256,256),Image.Resampling.LANCZOS)
 assert img.getchannel('A').getextrema()==(255,255)
 img.convert('RGB').save('icons/'+stem+'.png')
 allimages.append(img)
def pack():
 sheet=Image.new('RGB',(1280,768))
 raw=b''
 for i,img in enumerate(allimages):
  sheet.paste(img,((i%5)*256,(i//5)*256))
  raw+=img.tobytes('raw','BGRA')
 sheet.save('contact.jpg',quality=96,subsampling=0)
 if len(allimages)==15:
  assert len(raw)==3932160
  Path('catalog/relics.bgra').write_bytes(raw)
  mini=b''.join(img.resize((128,128),Image.Resampling.LANCZOS).tobytes('raw','BGRA') for img in allimages)
  assert len(mini)==983040
  Path('catalog/mini.bgra').write_bytes(mini)
  print('Packed',len(raw),'bytes')

# 00. The red seal. Two fraying ribbons, a dripped edge and an embossed three-roof gate.
a=p('M75 127L143 139L88 233L76 207L43 214Z M115 144L173 129L207 225L176 214L158 239Z','r')
a+=l('M56 202L72 161M88 219L112 177M196 213L177 166M160 225L143 178','g',3)
a+=p('M78 45C88 28 110 36 122 31C140 17 157 36 164 40C187 34 195 53 194 63Q220 71 212 99C231 116 210 137 209 143Q219 164 195 174Q193 200 157 194Q133 212 115 195C93 207 85 186 71 185Q42 186 48 158C19 142 42 122 38 109Q27 89 50 83Q39 54 78 45Z','r')
a+=q(128,114,75,'r','6c1429',4)+q(128,114,68,None,'ff9361',3)+q(128,114,62,'a32129','641428',3)
a+=sun(p('M126 55L128 62L130 55Z','f79352',None),24,128,114)
a+=p('M94 140V105L80 109L109 87L98 88Q122 76 128 65Q134 76 158 88L147 87L176 109L162 105V140L172 145H84Z','g','651326',3)
a+=p('M102 138V112H154V138H139V124Q128 111 117 124V138Z M110 101L128 90L146 101Z','93232a',None)
a+=l('M83 54Q113 31 147 43M54 128Q50 109 56 92M45 94L48 90M79 179L85 181','ffac71',3)
a+=star(187,70,11)
draw(rot(a,-8,128,109))

# 01. Bell. An old leather hitch with two rivets, fluted brass and a tiny clapper.
a=p('M112 78C111 54 87 59 84 36Q86 16 109 27Q137 4 154 33L144 77Z','b')
a+=l('M100 30Q141 42 129 77','572c23',6)+l('M88 33Q100 20 125 50M116 31Q128 22 141 29')
a+=q(131,47,5,'g')+e(128,78,27,24,'g')+e(128,76,13,14,'54292b',None)
a+=p('M29 178C78 137 41 79 128 77C216 80 178 137 227 178L227 190H29Z','g')
a+=p('M87 99C68 106 79 140 55 166L84 160Q80 135 104 94Z','ffed9f',None)
a+=p('M145 91C188 102 163 132 195 161L169 158Q173 112 145 91Z','6d3025',None,1,.72)
a+=l('M67 117Q129 91 189 117M57 153Q128 124 199 153','7f4025',4)
a+=l('M67 121Q129 95 189 121M57 157Q128 128 199 157')
for x in range(78,188,25):
 y=122+((128-x)**2)/225
 a+=p(f'M{x} {y-10}l8 10l-8 10l-8 -10Z','b','733b29',1.5)
a+=e(128,183,101,30,'g')+e(128,186,89,20,'593024','753124',3)+e(128,177,65,11,ink,None)
a+=l('M126 175V198','b',8)+q(126,203,18,'b')+l('M114 201Q116 192 125 191','fbe8a3',4)+l('M41 179Q60 165 129 163','fff0bd',4)
draw(rot(a,-14))

# 02. Medicine ground under a sprig of sweet fern.
a=p('M120 137Q124 94 168 43C191 12 222 48 193 71L143 151Z','i')
a+=l('M148 88L175 50Q181 40 193 44','fff8d8',5)+l('M157 65Q164 82 185 79M161 60Q169 77 190 74','b',3)
a+=p('M75 184L67 208Q128 231 189 208L181 184Z','j')
a+=e(128,205,60,11,'g')
a+=p('M28 107C27 224 228 225 228 107Z','j')
a+=p('M42 127Q49 165 115 187Q74 161 87 126Z','aaffce',None,1,.5)
a+=e(128,108,101,28,'j')+e(128,108,89,18,'144d51','a0efba',3)
a+=p('M107 117L129 87L172 89L150 117Z','i')
a+=l('M122 118Q78 87 68 52','7fbb80',5)
a+=p('M91 95Q46 90 34 44Q83 44 91 95Z M92 93Q70 50 108 25Q127 68 92 93Z M102 102Q112 64 148 72Q136 103 102 102Z','j')
a+=l('M54 59L86 88M103 48L93 83M129 81L111 95','d8f3a3')
a+=l('M36 144Q126 179 220 144','0b4644',7)+l('M36 143Q126 178 220 143','g',4)
a+=p('M109 159L128 142L147 159L128 179Z','g')+q(128,159,7,'j')
a+=star(65,141,11)+l('M45 116Q69 128 107 128','d8ffef',3)
draw(a)

# 03. Moon brooch. The jeweller followed the scalloped rims of shore shells.
a=reflect(l('M125 54Q52 115 80 175Q107 223 128 185','g',4))
a+=p('M128 176C150 189 149 212 128 236C107 212 106 189 128 176Z','g')
a+=p('M128 185C139 201 137 210 128 223C119 210 117 201 128 185Z','l')
a+=reflect(p('M128 198Q14 185 28 57Q62 146 128 137Z','g')+
 p('M126 177Q64 177 43 112Q91 149 128 153Z','11405a','733d2e',2)+
 l('M57 134Q78 160 108 165','s',2))
a+=q(128,107,75,'k','g',4)
a+=sun(p('M128 20Q94 63 128 66Q162 63 128 20Z','g')+p('M128 34L121 49L128 61L135 49Z','s','12444a',1.6),12,128,107)
a+=q(128,107,53,'g')+q(128,107,45,'w','7e5226',2)
a+=q(113,89,9,'ffffff',None)+q(129,82,4,'ffffff',None)
a+=l('M94 114Q97 135 122 142','fff2da',4,.75)
a+=halo(105,77,48,.65,'shine')+star(98,73,20,'ffffff')+star(183,131,11,aqua)+star(61,181,9)
draw(a)

# 04. Pomander. A spiced rind with a red basket-plait carried up from the quays.
a=q(128,141,88,'a')
a+=l('M56 125Q69 78 108 74','ffc568',6)
rnd=random.Random(71)
for i in range(130):
 x,y=rnd.randrange(-80,80),rnd.randrange(-80,80)
 if x*x+y*y<80*80:a+=q(128+x,141+y,rnd.uniform(1,2.7),'7f331f',None,0,.34)
for side in (-1,1):
 for ang in (-1.2,-.73,-.32,.1,.53,1):
  x=128+side*61*math.cos(ang);y=142+68*math.sin(ang)
  a+=at(rot(p('M-7 -6L0 -4L7 -7L5 0L7 7L0 5L-8 8L-5 0Z','512125','8e3b26',1.7)+q(0,0,3,'b',None),ang*30,0,0),x,y)
a+=l('M119 59Q75 132 118 226M143 58Q188 132 144 226','822026',10)
a+=l('M119 59Q75 132 118 226M143 58Q188 132 144 226','ff8070',3)
a+=l('M118 72L157 104L101 139L156 173L119 214M141 72L101 104L158 139L102 173L141 214','723028',8)
a+=l('M118 72L157 104L101 139L156 173L119 214M141 72L101 104L158 139L102 173L141 214','g',5)
a+=p('M133 64Q93 32 59 72Q100 83 133 64Z M132 60Q151 24 195 46Q173 72 132 60Z','j')
a+=l('M132 58Q137 24 103 29Q95 56 132 58Q163 21 143 20Q116 21 132 58','812123',9)
a+=l('M132 58Q137 24 103 29Q95 56 132 58Q163 21 143 20Q116 21 132 58','ff6550',4)
a+=q(132,61,10,'g')
draw(rot(a,13))

# 05. Mittens. The older mitten has a square of blue sailcloth, the newer a row of darns.
def mitten(patch):
 a=p('M49 180C46 136 21 65 58 44C91 28 112 54 106 104C129 69 153 100 125 139L103 166V180Z','r')
 a+=l('M49 92Q41 42 77 48M110 111L119 99','ff9768',4)
 a+=p('M40 169Q77 159 111 169L109 204Q79 214 42 206Z','i')
 for x in range(46,111,9):a+=l(f'M{x} 174l1 26','a55b44',2)
 a+=l('M43 155L55 147L65 154L75 146L85 153L95 146L108 151','d78656',3)
 if patch:
  a+=rot(p('M51 84L90 84L90 127L51 127Z','l')+
   l('M55 93H86M55 116H86M62 89V123M78 89V123','87deea',2)+
   ''.join(l(f'M{x} 80v8M{x} 123v9',flax,3) for x in (56,65,76,85))+
   ''.join(l(f'M47 {y}h9M86 {y}h9',flax,3) for y in (90,102,115)),9,70,105)
 else:
  a+=l('M54 86L66 96L79 84L93 95M53 97L66 107L78 95L93 106',flax,3)+l('M61 119L66 131M68 117L73 129M75 115L80 127','9de1ed',3)
 return a
a=l('M63 190Q97 231 130 222Q153 217 143 205Q123 197 123 217Q140 245 194 190','6e2b23',6)
a+=l('M63 190Q97 231 130 222Q153 217 143 205Q123 197 123 217Q140 245 194 190','e99560',2)
a+=t(rot(mitten(False),-15,90,149),'translate(264 0) scale(-1 1)')+rot(mitten(True),-10,80,184)
draw(a)

# 06. Threshold key. A silver key, its missing upper tooth replaced with brass.
a=p('M118 77H138V174H175V190H159V204H177V223H135V235H119Z','s')
a+=p('M138 174H175V190H138Z','g','725032',2)
a+=q(146,182,3,'b',None)+q(169,182,3,'b',None)
a+=l('M123 89V225M143 208H169','d6fffc',3)
a+=l('M133 126V210','324750',2)
a+=p('M108 119Q89 104 85 91C50 59 84 20 115 31L128 14L141 31C172 20 206 59 171 91Q167 104 148 119Z','s')
a+=p('M128 104Q104 99 99 79C76 54 97 32 128 50C159 32 180 54 157 79Q152 99 128 104Z','102e37')
a+=p('M103 79L128 36L153 79L128 106Z','g')
a+=p('M114 77L128 55L142 77L128 93Z','l')
a+=l('M93 39Q82 43 80 59M144 36Q167 31 174 58','ffffff',3)
for y in (115,126,164):
 a+=at(p('M109 -4H147L145 4H111Z','g','16373e',2),0,y)
a+=star(156,33,13,aqua)
a=rot(a,42,127,126)
a+=l('M163 49Q167 27 199 26Q231 23 211 70Q198 92 218 118','721a23',8)
a+=l('M163 49Q167 27 199 26Q231 23 211 70Q198 92 218 118','ff754e',3)
a+=p('M217 114Q229 130 229 158L210 151Q209 129 217 114Z','r')+q(217,116,7,'g')
draw(a)

# 07. Wedding pot. Blackened copper carrying a pair of interlocked vows and two old staples.
a=reflect(p('M77 117C9 49 -18 164 68 160L66 144C1 141 27 82 66 134Z','b'))
a+=e(128,209,64,13,'b')
a+=p('M65 89Q66 103 48 125C9 202 84 219 128 215C172 219 247 202 208 125Q190 103 191 89Z','k')
a+=p('M82 102Q51 137 60 181Q66 195 87 201Q67 147 108 103Z','8caeb9',None,0,.41)
a+=l('M54 136Q128 159 202 136M60 189Q128 211 196 189','b',6)
a+=l('M54 134Q128 157 202 134M63 190Q128 207 193 190','faaf70',1.5)
a+=q(116,171,19,None,'b',7)+q(140,171,19,None,'g',6)
a+=l('M124 153Q135 158 135 172','ff9b5e',4)
a+=p('M53 76Q84 43 128 48Q172 43 203 76Z','k')
a+=p('M115 53Q118 40 108 39Q102 24 128 23Q154 24 148 39Q138 40 141 53Z','b')
a+=e(128,81,83,18,'b')+e(128,78,75,10,'k','ffc184',2)
a+=l('M103 54Q85 55 73 66M117 30H133M65 82Q91 89 126 89','fcb47d',3)
a+=reflect(p('M129 88L88 119L91 101L70 97L125 81Z','r'))
a+=p('M128 70L145 84L128 103L111 84Z','r')+q(128,84,6,'g')
a+=l('M184 108L175 120L178 125L168 135',ink,2)+l('M175 110L185 118M168 123L179 132','s',3)
a+=star(67,138,10)
draw(a)

# 08. False tally. A spliced ivory stick knotted to its split mate with a length of silk.
def stick():
 a=p('M108 21L141 21L147 31V219L141 232H108L102 219V31Z','i')
 a+=p('M138 24L146 31V218L140 227L132 225V29Z','9f6639',None,0,.7)
 a+=l('M109 46L110 159M109 192V217','fffddb',3)
 a+=q(123,42,10,'49292a','ad763e',3)
 for y in (70,80,90,112,122,148,158,168,178):
  a+=p(f'M145 {y-3}L114 {y}L145 {y+4}Z','582d2b',None)
 a+=l('M114 63L143 97M114 143L143 180','633226',4)
 a+=p('M102 192L117 185L125 191L146 185V219L142 232H108L102 219Z','b')
 a+=q(122,210,10,'r','852c25',2)+p('M119 203L129 211L121 218L114 210Z','g',None)
 return a
a=rot(at(stick(),-26,0),9)+rot(at(stick(),28,0),37)
a+=l('M114 38C78 4 18 67 75 78Q146 88 194 78Q223 50 190 59Q153 54 129 60L58 121','61182a',10)
a+=l('M114 38C78 4 18 67 75 78Q146 88 194 78Q223 50 190 59Q153 54 129 60L58 121','f45a39',5)
a+=p('M58 111Q36 121 27 156L53 164Q64 128 58 111Z','r')+q(57,118,7,'g')
a+=l('M47 134L37 154M53 136L46 155','ffab5f',2)
draw(a)

# 09. Moth pin. Painted veins under cloisonne enamel, with one wing set in silver.
a=p('M178 71Q123 141 26 228Q54 224 189 90Z','g')
a+=l('M60 200L141 125','fff6ce',3)
a+=l('M142 115C193 127 210 159 182 197M149 117Q206 139 210 172','g',3)
a+=p('M182 189C209 220 181 240 170 216Q167 206 182 189Z','l','g',3)
a+=q(211,174,9,'w','g',3)+q(184,194,7,'g',ink,2)
def wing(metal):
 a=p('M126 114C81 113 31 146 55 176C74 199 108 178 124 145Z','l',metal,4)
 a+=l('M79 172Q82 147 113 128M62 157Q66 142 98 135',metal,2)
 a+=p('M125 102Q85 39 22 34Q13 70 41 101Q35 113 54 124Q75 139 127 122Z','l',metal,4)
 a+=p('M115 112Q57 103 40 53Q71 62 115 112Z','143361',None)
 a+=p('M49 61Q86 68 108 108Q64 94 49 61Z','j',None)
 a+=l('M30 43L115 116L49 105M115 116L68 121M50 63L80 62',metal,2)
 a+=q(69,78,12,'k',metal,2)+q(69,78,6,'w',None)
 a+=q(71,160,7,'j',metal,2)
 return a
m=wing('s')+t(wing('g'),'translate(256 0) scale(-1 1)')
m+=reflect(l('M128 86C133 57 107 44 100 39','g',4)+q(100,39,5,'w',None))
m+=p('M128 178C116 160 103 92 128 76C153 92 140 160 128 178Z','g')
m+=p('M128 92L138 114L128 140L118 114Z','l','233347',2)
m+=q(128,79,8,'w')+star(72,73,13,aqua)
a+=at(t(rot(m,30,128,113),'scale(.765)'),40,22)
draw(a)


# 10. Signal kite with two long ink-coloured streamers. The watchman's eye is a sailor's eye.
a=l('M113 139C93 220 168 192 156 215Q132 236 81 215M126 153Q115 179 184 184Q221 188 193 215','412323',9)
a+=l('M113 139C93 220 168 192 156 215Q132 236 81 215M126 153Q115 179 184 184Q221 188 193 215','r',5)
for x,y,z in [(113,182,4),(145,202,23),(111,223,-8),(148,181,17),(198,195,71)]:
 a+=at(rot(p('M-13 -8L12 8L11 -8L-10 8Z','g','6f3028',2)+q(0,0,3,'r','752e25',1),z,0,0),x,y)
k=p('M128 14Q60 45 24 91Q78 130 128 199Q179 130 232 91Q195 45 128 14Z','g')
k+=p('M128 19V193L32 90Z','ffdd79',None)
k+=p('M128 16V88L226 88Z','f09035',None)
k+=p('M128 90V192L226 90Z','98442c',None)
k+=reflect(p('M31 91Q69 41 128 22L128 39Q86 49 52 91L120 175Z','b',None))
k+=reflect(p('M50 88Q88 39 128 43V60Q86 58 50 88Z','214454',None)+l('M33 92Q61 49 122 25M37 91L118 177','fff0ab',2))
k+=l('M128 12V200M22 91Q128 78 234 91','592722',5)+l('M128 12V200M22 91Q128 78 234 91','ffe6a5',2)
k+=p('M60 87Q128 29 196 87Q128 144 60 87Z','142d42','6c3526',3)
k+=q(128,86,28,'g')+q(128,86,19,'l')
k+=star(128,86,16,'ffffff')+halo(128,86,39,.68,'shine')
k+=reflect(p('M80 114L118 134L119 147Z','a',None))
k+=p('M128 123L138 140L128 166L118 140Z','j')
k+=star(184,56,12)+star(41,106,9)
draw(a+rot(k,10,128,153))

# 11. Weighing pepper by the ferry. One pierced weight and one plain, one side heavy.
a=p('M113 190H143L158 204L179 210V222H77V210L98 204Z','g')
a+=p('M119 59L136 59L140 199H115Z','g')
a+=e(128,198,22,6,'b')+e(128,213,53,9,'g')
a+=q(128,45,20,'g')+q(128,45,11,'123238')
a+=rot(p('M42 80Q67 61 128 65Q189 61 214 80L205 91Q168 74 128 81Q88 74 51 91Z','g'),-7,128,75)
a+=q(128,74,18,'b')+q(128,74,9,'j')
a+=l('M124 111V178','fff8c6',2)
def pan(s):
 a=l('M-39 78L0 0L39 78M0 4V90',ink,5)+l('M-39 78L0 0L39 78M0 4V90','g',2.6)
 a+=q(0,0,7,'g')
 a+=e(0,79,44,8,'b')
 if s:
  for y,n in [(73,6),(65,5),(57,3),(50,1)]:
   for x in range(n):a+=q(int((x-(n-1)/2)*10),y,6,'k','0b2026',1.5)+q(int((x-(n-1)/2)*10)-1,y-2,1.5,'d1c69a',None)
 else:
  a+=p('M-20 75L-15 53L-8 48L-11 40H11L8 48L15 53L20 75Z','s')
  a+=q(0,62,5,'k','d1d6cb',2)+l('M-12 72L-10 59','ffffff',2)
 a+=p('M-44 78Q-35 103 0 107Q35 103 44 78Q0 88 -44 78Z','g')
 a+=l('M-33 84Q-22 98 -4 98','fff9bd',3)
 return a
a+=at(pan(True),54,93)+at(pan(False),202,75)+star(118,35,8)
draw(a)

# 12. Whale jawbone lantern. Rib plates of ivory around a little life of its own.
a=halo(128,131,118,.5,'heat')+halo(128,127,84,.45,'shine')
a+=q(128,42,24,None,'6b3f2d',10)+q(128,42,24,None,'g',6)
a+=l('M112 37Q116 24 133 24','ffffff',2)
a+=p('M61 78Q93 65 101 49Q128 35 155 49Q163 65 195 78L188 90H68Z','k','693930',3)
a+=reflect(p('M78 75L108 51H118L112 72Z','g','46312b',2)+l('M79 74L107 53','fff2ba',2))
a+=p('M128 38L141 51L128 72L115 51Z','g')+q(128,53,6,'w',None)
a+=e(128,80,67,12,'g')+e(128,83,56,6,'7a4427','ffecb5',2)
a+=reflect(p('M72 73Q24 54 28 35Q17 75 52 106Q56 158 105 190L116 178Q73 124 72 73Z','i','52312b',3)+
 p('M73 78L93 94L76 93L96 113L80 110L101 132L86 127L106 146L95 144L113 161L94 164L68 121Z','i','8c5236',2)+
 p('M33 77C13 124 46 186 112 198L122 176Q72 179 54 121Z','w','664231',3)+
 l('M35 93Q37 156 93 180M27 51Q32 66 52 75','fff8de',4)+
 l('M53 150L65 138M58 158L71 146M73 171L84 158','b',4))
a+=p('M88 183Q128 165 168 183L181 199L155 210L143 211L128 235L113 211L101 210L75 199Z','k','542c21',3)
a+=e(128,189,51,13,'g')+e(128,185,41,7,'843427','ffd187',3)
a+=p('M128 231L116 207L128 196L140 207Z','g')+star(128,210,8,'ffffff')
a+=halo(128,143,75,1,'heat')+halo(128,137,56,.87,'shine')
a+=p('M126 186C69 166 114 133 99 113Q122 120 115 143Q141 122 126 82Q155 101 148 138Q163 128 164 113Q186 165 126 186Z','fire','ffa225',2)
a+=p('M128 185Q101 170 121 149Q121 161 127 161Q136 151 140 126Q167 164 128 185Z','ffffff',None)
a+=star(48,111,15,'fff7cf')+star(181,73,14,'ffffff')+star(111,99,7,'ffffff')
a+=reflect(l('M48 179Q29 164 21 137M69 202L57 193','ffda87',2.4,.8)+p('M41 172L29 169L34 183L49 189Z','fire',None))
draw(a)

# 13. Tide compass. Two curling waves cradle a glass sphere and its hanging eye.
a=sun(p('M14 116Q31 17 139 27Q97 32 97 61Q106 42 121 50Q104 64 114 79C80 72 46 86 47 134Q25 107 54 74Q29 86 14 116Z','l','163146',2)+
 p('M22 93Q54 28 117 29Q77 42 84 62Q52 60 29 94Z','9cf9ff',None)+
 l('M29 105Q47 68 79 68M43 115Q57 89 73 87','d7ffff',3)+
 q(64,29,4,'w',None)+q(74,19,2,'w',None)+q(36,68,2,'w',None),4)
a+=halo(128,128,117,.32,'shine')
c=q(128,37,18,'g')+q(128,37,11,'17304c')+p('M114 45H142L150 69H106Z','b')
c+=q(128,128,82,'g')+q(128,128,75,'k')+q(128,128,66,'l','f2ce8c',3)
c+=q(128,128,52,None,'e5fffe',1.2,.66)+q(128,128,37,None,'e5fffe',1.2,.66)
c+=sun(l('M128 64V71','e5ffff',1.7),36)
c+=sun(p('M128 59L133 68L128 77L123 68Z','g','1e4257',1.5)+p('M128 89L138 128L128 167L118 128Z','s','095574',2),4)
c+=sun(rot(p('M128 91L133 128L128 165L123 128Z','g','4a462c',2),45),2)
c+=p('M128 49L147 128L128 207L109 128Z','w','184663',3)+p('M128 49L147 128L109 128Z','gem','682d2b',2)+p('M128 49V128H110Z','ffa381',None)
c+=p('M128 201V128H145Z','225d89',None)
c+=q(128,128,14,'g')+q(128,128,7,'l')
a+=rot(c,22)
a+=p('M72 128Q74 81 116 73Q94 84 91 116Z','ffffff',None,0,.65)
a+=l('M60 101Q71 66 104 61M163 192L174 185','ffffff',3)
a+=halo(74,82,36,.54,'shine')+star(76,84,19,'ffffff')+star(186,172,13,aqua)
draw(a)

# 14. Crown of black coral. An empty throne seen through the gaps in its branches.
a=halo(128,97,116,.85)
a+=e(128,226,80,7,None,'ff6848',1.4,.61)+e(128,226,55,4,None,'ffbb87',2,.83)
a+=reflect(l('M48 175V200M63 197V209M89 208V222','ff875f',2,.83)+star(60,220,5,'ffad72'))
a+=e(128,151,81,31,'k','ff9062',3)+e(128,146,72,19,'060c18','9d3440',3)
a+=reflect(p('M81 157L64 97L47 79L46 60L57 74L71 77L62 44L81 68L90 98L106 84L108 68L115 87L98 109L119 157Z','k','fb9b68',3)+
 p('M73 75L84 105L74 94Z','9a4152',None)+
 q(83,126,12,'gem','g',3))
a+=p('M105 158L117 99L97 75L94 48L110 71L119 73L128 16L137 73L146 71L162 48L159 75L139 99L151 158Z','k','ffb676',3)
a+=halo(128,69,33)+p('M128 27L138 64L128 88L118 64Z','gem','ffcf9f',2)
a+=p('M44 143Q128 183 212 143L192 191Q128 218 64 191Z','k','ffab7f',3)
a+=l('M59 161Q128 190 197 161M63 184Q128 207 193 184','g',3)
a+=reflect(p('M75 187L51 174L43 134L19 109L15 79L27 98L42 104L33 74L55 98L60 129L74 142L71 112L91 149L110 163L103 183Z','k','ffb375',3)+
 l('M45 112L49 125L55 131M59 145L76 157','95647e',3)+
 p('M75 143L91 159L87 181L71 171Z','gem','g',2.5)+
 star(77,155,6,'fff0d2')+q(41,62,4,'gem','ffc097',1))
a+=p('M128 208L97 171L95 107L114 132L128 96L142 132L161 107L159 171Z','k','g',3)
a+=halo(128,157,46,.67)
a+=p('M128 114L150 159L128 192L106 159Z','gem','ffbb7e',3)
a+=p('M128 120L117 158L109 158Z M117 159L128 180L139 159Z','ff8d79',None)
a+=p('M128 119L147 158L139 158Z M147 160L128 186L139 158Z','a21630',None)
a+=l('M112 158H144M118 158L128 119L139 158L128 182Z','ffb48a',1.4)
a+=star(120,146,15,'fff9dd')+star(132,52,8,'ffeacd')+star(195,94,11,'ffc980')
draw(a)
if __name__=='__main__':pack()
