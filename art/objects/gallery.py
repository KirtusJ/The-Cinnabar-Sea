"""Build the portable illustrated gallery from the game's own edition of the catalog."""
from pathlib import Path
import base64,html,json,re,math,random
here=Path(__file__).resolve().parent
game=here.parents[1]
def book(chapter):
 return [row.split('|') for row in (game/'catalog'/f'{chapter}.txt').read_text(encoding='utf-8-sig').splitlines() if row.strip()]
def text(stem):
 return (game/'source'/f'{stem}.txt').read_text(encoding='utf-8-sig')
names=re.search('V_NAMES = "([^"]+)"',text('veinmap'))[1].split('|')
wakes=re.findall(r'return (\d{3})',re.search('fn nDawn[^\n]+',text('ninth'))[0])
assert len(names)==12 and len(wakes)==3
assert 'hands>=8 and power>=110' in text('treasure')
ranks=['Regular','Uncommon','Rare','Legendary','World boss']
jobs=book('backroom')
voices=[
 ('A baker’s apprentice','I used to ease the red wax off with my thumbnail. That ragged bit on the left is where I burnt my paw and the night watch had to eat around it.','Red wax pressed with a gold gate and two crossed ribbons.'),
 ('A saddle stitcher','You can slip a finger under that leather loop. My first one fitted a bare hand. A driver came down from Goat Track in his winter mittens and made me do the lot again.','A fluted brass bell swinging from a riveted leather loop.'),
 ('A night cook','I had the mason cut a broad foot for it. Two dozen cups will dance off the shelf when the hammers start. This one barely stirs.','A green stone bowl with a broad foot, a pale pestle and three fresh fern leaves.'),
 ('A quay mender','I cut each little point to fit the hollows of a scallop shell. The pearl went in last. You should have seen the salt that came out of that coat.','A pearl set in a ring of shell points above a hanging blue drop.'),
 ('An orchard hand','My cousin taught me that crossing knot on a fish basket. Each time the peel shrinks I give the two ends a tug. The cloves hold the rest.','A dried orange studded with cloves and lashed in crossed bands of gold.'),
 ('A pass porter','That blue square came off a sail. I sewed it on the palm that takes the rope. The other porter is left-handed, so we both get to use it.','Two red mittens on a string, one with a blue patch and one with yellow zigzags.'),
 ('A tenant at the ford','I cut the top tooth out of a scrap of brass and tapped in two pins. By the time I got it back to the alley the door had gone for firewood.','A silver key with a brass tooth, a blue stone and a red tassel.'),
 ('A wedding cook','I learnt to staple copper from a lamplighter. The two bright stitches by the handle kept the soup in for six weddings. At the seventh I served dumplings.','A black copper pot with two interlocking rings, a red knot and two bright staples.'),
 ('A ferry clerk','I held the sticks together to cut the fares. When the copy came back the nicks were perfect. Whoever did it had even copied where my knife slipped.','Two ivory tally sticks cut with fine dark notches on a shared scarlet cord.'),
 ('A silk worker','We sold the gold off one wing to buy a winter quilt. A spoon from the kitchen supplied the silver. Now we turn that wing to the street so it catches the lamp.','A blue enamel moth pin with one wing edged in silver, the other in gold.'),
 ('A kite maker','I copied the blue eye from a pilot’s bow. He recognised it above the roofs at Throat Gate and asked me how I managed to get his boat up there.','An ochre silk kite with a blue eye and a red tail tied in gold bows.'),
 ('A pepper porter','My mother drilled a hole straight through the weight. I can hang it on a string at my neck and hand it to the next girl when the drum goes.','Brass pans hung from a tilted beam, with peppercorns opposite a pierced weight.'),
 ('A keeper of the sea wall','My sister sent me two copper staples from her wedding pot. I laid them across the split in the bone. The light comes through in three thin bars.','A white flame sheltered by curving jawbones bound in strips of copper.'),
 ('A pilot’s son','I asked for a new glass when I saw those two scratches. My father put his nail in one and walked me all the way home.','Two currents of blue foam turn about a glass compass with a red needle.'),
 ('A deckhand','I spliced the coil they sat it on. Every time a red stone snagged a strand I worked the loose end back in. By dusk the rope would stand up by itself.','A crown of forked black coral suspending a red stone above a ring of light.')
]
objects=book('objects')
assert len(objects)==len(voices)==15
entries=[]
for i,(row,voice) in enumerate(zip(objects,voices)):
 k,t,price,name,story,effect=row
 assert int(k)==i and (i>=12)==(t=='4')
 speaker,repair,alt=voice
 icon=next((here/'icons').glob(f'{i:02}-*.png'))
 src='data:image/png;base64,'+base64.b64encode(icon.read_bytes()).decode('ascii')
 item=dict(i=i,name=name,t=int(t),tier=ranks[int(t)],cost=int(price),story=story,effect=effect,
           who=speaker,memory=repair,alt=alt,src=src)
 if i<12:
  assert int(jobs[i][0])==i
  item.update(stop=names[i],destination=names[int(jobs[i][1])],job=jobs[i][3])
 else:
  item.update(stop=f'Wake {i-11}',year=wakes[i-12])
 entries.append(item)

def harbor():
 r=random.Random(718)
 a=['''<svg class="harbor" viewBox="0 0 860 295" aria-hidden="true" fill="none" stroke-linecap="round" stroke-linejoin="round">
 <defs>
 <linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#277173" stop-opacity="0"/><stop offset=".85" stop-color="#438c81" stop-opacity=".54"/><stop offset="1" stop-color="#092d32"/></linearGradient>
 <linearGradient id="sun" x1="0" y1="0" x2=".1" y2="1"><stop stop-color="#ffe8a1"/><stop offset="1" stop-color="#da7841"/></linearGradient>
 <radialGradient id="sunlight"><stop stop-color="#ffb341" stop-opacity=".48"/><stop offset="1" stop-color="#d78a33" stop-opacity="0"/></radialGradient>
 <g id="bell"><path d="M0 0V7" stroke="#e4bc70"/><path d="M-3 6Q-11 13 -3 20H3Q11 13 3 6Z" fill="#db5d38" stroke="#d78b47"/><path d="M0 8V17M0 22V25" stroke="#ffdc83" stroke-width="2"/></g>
 <g id="gable"><path d="M-28 0V-33H28V0Z" fill="#0c3032"/><path d="M-39 -29Q-15 -33 0 -60Q14 -33 39 -29Q31 -23 0 -25Q-32 -23 -39 -29Z" fill="#0a2329" stroke="#658b76" stroke-width="1.2"/><path d="M-39 -29Q-21 -24 0 -46Q18 -27 39 -29" stroke="#204b4a"/><path d="M-18 -15H-11M-4 -15H3M10 -15H17" stroke="#eca75d" stroke-width="8"/></g>
 <g id="bird" stroke="#edce89" stroke-width="1.6"><path d="M-11 -3Q-3 -5 0 2Q5 -7 13 -7"/></g>
 </defs>
 <path fill="url(#mist)" d="M0 0H860V285H0Z"/>
 <circle cx="552" cy="130" r="182" fill="url(#sunlight)"/>
 <circle cx="552" cy="130" r="105" stroke="#ffc970" stroke-opacity=".44"/>
 <circle cx="552" cy="130" r="114" stroke="#ffc970" stroke-opacity=".21"/>
 <circle cx="552" cy="130" r="83" fill="url(#sun)"/>
 <path d="M70 180L225 138L259 144L350 106L376 106L418 87L472 124L514 148L560 132L615 144L700 98L856 166V230H60Z" fill="#366763"/>
 <path d="M10 230L174 184L238 194L345 147L359 159L380 147L444 175L515 184L644 122L667 126L760 78L859 112V238H10Z" fill="#184748"/>
 <path d="M96 226L239 220L270 189L294 196L370 180L406 197L512 215L588 164L621 174L750 133L860 145V231H96Z" fill="#123639"/>
 <path d="M85 233H860V295H85Z" fill="#0a292d"/>
 <g fill="#194145" stroke="#6f9180">
 <path d="M50 227Q228 137 415 221L403 228L361 225Q313 153 265 231H253Q198 160 155 230L139 233Q100 191 62 233Z"/>
 <path d="M50 217Q228 127 415 211M123 187V196M159 174V184M201 168V178M253 162V175M301 168V181M343 177V193M376 188V203" fill="none"/>
 </g>
 <use href="#bird" transform="translate(429 66) scale(.8)"/><use href="#bird" transform="translate(462 80) scale(.55)"/><use href="#bird" transform="translate(379 62) scale(.66)"/>''']
 for x,y,size,n in [(335,211,.84,3),(396,224,.69,1),(461,225,.48,1),(635,214,.91,2),(799,214,1.3,3),(739,217,1.2,2),(690,224,1.1,1),(597,224,.74,1),(832,225,1.2,2)]:
  for j in range(n):
   a.append(f'<use href="#gable" transform="translate({x} {y-35*size*j}) scale({size*(1-.14*j)})"/>')
 for i in range(110):
  x=r.randrange(170,860); y=r.randrange(234,293); color='#c2935b' if 450<x<600 or x>688 else '#579485'
  a.append(f'<path d="M{x} {y}h{r.randrange(6,47)}" stroke="{color}" stroke-opacity="{r.uniform(.14,.55):.2f}" stroke-width="{r.choice([1,1,2])}"/>')
 a.append('''<g stroke="#04171b" stroke-width="3">
 <path d="M362 226Q487 242 595 213L573 243Q481 257 393 243Z" fill="#061e22"/>
 <path d="M378 231Q463 253 587 222" stroke="#db9a55" stroke-width="2"/>
 <path d="M485 233V56M404 229L410 120M422 195H526V224H422Z" fill="#11393a"/>
 <path d="M414 205L445 185H520L545 201Z" fill="#071e25"/>
 <path d="M485 72Q428 96 424 182Q450 168 503 188Q531 119 485 72Z" fill="#9b442e"/>
 <path d="M483 77Q463 101 460 175L424 182Q425 111 483 77Z" fill="#d78341" stroke="none"/>
 <path d="M451 99L506 107M432 125L514 133M425 155L512 160M484 73L484 180" fill="none"/>
 <path d="M487 54Q508 38 537 54L514 55L537 66Q507 56 487 70Z" fill="#d3643b" stroke="none"/>
 <path d="M410 132Q379 160 370 206Q395 197 422 205L410 132Z" fill="#c36b37"/>
 <path d="M392 157L414 159M380 181L419 182"/>
 <path d="M408 123L353 228M488 64L564 219" stroke-width="1.5"/>
 </g>
 <path d="M430 214H442M449 214H460M467 214H476M501 214H514" stroke="#ffd292" stroke-width="8"/>
 <path d="M555 114Q631 176 733 113Q783 106 860 48" stroke="#f2b769" stroke-width="1.5"/>
 <use href="#bell" x="575" y="127"/><use href="#bell" x="614" y="142"/><use href="#bell" x="660" y="141"/><use href="#bell" x="706" y="128"/><use href="#bell" x="750" y="109"/><use href="#bell" x="787" y="92"/><use href="#bell" x="829" y="69"/>
 <path d="M625 227H860V255H809V237H789V260H779V237H685V249H677V237H625Z" fill="#061e21"/>
 </svg>''')
 return ''.join(a)

page=r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<title>What We Carried · The Common Table</title>
<style>
:root{--ink:#071e22;--pool:#0f2b30;--brass:#f3c981;--parchment:#fcecd0;--rule:#36504d;--jade:#98d6bf;--serif:Georgia,"Times New Roman",serif;--sans:"Segoe UI",Tahoma,Arial,sans-serif;color:var(--parchment);font-family:var(--sans);background:var(--ink)}
*{box-sizing:border-box}
body,h1,h2,h3,ul,figure,p,blockquote{margin:0}
body{background:radial-gradient(ellipse at 50% 9%,#10383b 0%,var(--ink) 56%)}
button,input{font:inherit;color:inherit;background:none;border:none;padding:0}
button{cursor:pointer}
button:focus-visible,input:focus-visible{outline:3px solid #ffe295;outline-offset:5px}
button:disabled{opacity:.4;cursor:default}
button:hover{color:#fff7d8}
p{line-height:1.55}
svg{display:block}
.shell{width:min(90%,1376px);margin:auto}
.row{display:flex;align-items:center;justify-content:space-between;gap:1rem}
header{position:relative;z-index:1;border-bottom:1px solid #274141;background:#071d21}
header .row{min-height:74px}
.brand{display:flex;gap:15px;align-items:center}
.brand strong{font:normal 19px var(--serif);letter-spacing:.04em;font-variant:small-caps}
.mark{width:40px}
.guide{border:1px solid #92754a;color:var(--brass);display:flex;gap:.75rem;align-items:center;font-size:.92rem;min-height:42px;padding:0 17px}
.guide:hover{border-color:var(--brass);background:#fff1bc0f}
.small{font:600 11px/1.5 var(--sans);text-transform:uppercase;letter-spacing:.16em}
.hero{position:relative;isolation:isolate;overflow:hidden;min-height:clamp(265px,20vw,365px);display:flex;align-items:center;background:linear-gradient(90deg,#0c2b30,#10363a,#133438);border-bottom:1px solid #5f5a41}
.harbor{position:absolute;z-index:-1;right:max(-3%,calc((100vw - 1630px)/2));height:100%;width:auto;bottom:-1px;mask-image:linear-gradient(90deg,transparent,#000 32%,#000 96%,transparent)}
.intro{padding:36px 0 42px}
.eyebrow{color:var(--jade);display:flex;align-items:center;gap:14px}
.eyebrow:before{content:"";width:38px;height:1px;background:var(--jade)}
h1{font:normal clamp(60px,5.7vw,99px)/1.15 var(--serif);letter-spacing:-.04em;margin:.14em 0 .1em}
h1 em{color:var(--brass)}
.intro p{max-width:42%;width:465px;font:normal clamp(17px,1.35vw,20px)/1.5 var(--serif);color:#d6e0d6}
.controls{min-height:83px;border-bottom:1px solid var(--rule);margin-bottom:30px;flex-wrap:wrap}
.filters{display:flex;align-items:center;gap:clamp(1rem,2.5vw,3rem);flex-wrap:wrap}
.filters button{font-size:15px;min-height:48px;color:#bdcec8;position:relative}
.filters button[aria-pressed=true],.filters button:hover{color:var(--brass)}
.filters button[aria-pressed=true]:after{content:"";position:absolute;bottom:0;left:0;right:0;height:2px;background:var(--brass)}
.filters button small{font-size:12px;color:#9db3ac;margin-left:.4em}
.filters button[aria-pressed=true] small{color:inherit}
.search{display:flex;align-items:center;gap:10px;color:#abc6c1;border:1px solid var(--rule);padding:10px 14px;background:#061c20}
.search input{width:166px;font-size:15px;color:#ebf1e5}
.search input::placeholder{color:#abc6c1}
.search:focus-within{outline:2px solid var(--brass);outline-offset:1px}
.search input:focus-visible{outline:0}
.grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:30px 22px}
li[hidden]{display:none}
[data-t="0"]{--hue:#e9d9b6}
[data-t="1"]{--hue:#82dbb9}
[data-t="2"]{--hue:#b7c9ff}
[data-t="3"]{--hue:#ffca62}
[data-t="4"]{--hue:#ff9073}
.piece{display:block;width:100%;text-align:left}
.img{display:block;position:relative;box-shadow:0 10px 25px #0002}
.img:after{content:"";position:absolute;inset:0;border:1px solid var(--hue);opacity:.33}
img{display:block;width:100%;height:auto}
.piece:hover .img:after,.piece:focus-visible .img:after{opacity:1}
.piece:hover img{filter:brightness(1.12)}
.piece .meta{display:flex;justify-content:space-between;align-items:center;padding:15px 0 6px}
.badge{color:var(--hue);display:inline-flex;gap:8px;align-items:center;letter-spacing:.12em}
.badge:before{content:"";display:inline-block;width:6px;height:6px;transform:rotate(45deg);background:var(--hue);margin-left:2px}
.index{letter-spacing:.1em;color:#93aaa7;font-size:12px;font-variant-numeric:tabular-nums}
.title{display:block;font:normal clamp(21px,1.6vw,27px)/1.23 var(--serif);margin-bottom:6px}
.piece:hover .title{color:var(--brass)}
.location{display:block;color:#b4c9c1;font-size:14px}
.subtle{margin:0 .38em;color:#718b83}
.empty{padding:65px 0;text-align:center;font:24px/1.45 var(--serif)}
.empty button{font:1rem var(--sans);display:block;margin:1.25rem auto;color:var(--brass);text-decoration:underline}
footer{border-top:1px solid var(--rule);padding:30px 0 48px;color:#a6c0b3;margin-top:48px;font-size:14px}
a{color:var(--brass);text-underline-offset:4px}
.sr{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}
body:has(dialog[open]){overflow:hidden}
dialog{width:min(960px,94vw);max-width:none;max-height:92vh;max-height:92dvh;padding:0;border:1px solid #ae8957;background:#0d292d;color:var(--parchment);box-shadow:0 32px 120px #0009}
dialog::backdrop{background:#021317de;backdrop-filter:blur(5px)}
dialog .bar{position:sticky;top:0;z-index:10;padding:10px 20px 10px 30px;color:#efc886;border-bottom:1px solid #715d40;background:#092227}
.x{display:grid;place-items:center;width:42px;height:42px;font-size:30px;font-weight:300}
.entry{display:grid;grid-template-columns:40% 60%}
figure{padding:28px 32px 32px;background:linear-gradient(140deg,#17393b,#091d22)}
figure .img{margin:0 auto 22px;width:min(100%,256px)}
blockquote{font:italic 19px/1.48 var(--serif);color:#f8e3bd}
figcaption{color:var(--jade);margin-top:15px}
.paper{padding:34px 39px;color:#203235;background:radial-gradient(ellipse at 66% 30%,#fff4dd,#efe2c3)}
.paper h2,#guide h2{font:normal clamp(36px,4vw,53px)/1.07 var(--serif);letter-spacing:-.035em;margin:0 0 10px}
.paper .source{font-size:15px;color:#744321;font-weight:600;line-height:1.45}
.history{margin:22px 0;font:20px/1.45 var(--serif)}
.paper h3{color:#824128;margin-bottom:4px}
.acquire,.use{font-size:16px}
.use{margin:19px 0;border-left:3px solid #477467;padding-left:18px;color:#154639}
.use h3{color:inherit}
.paper b{font-weight:600}
.line{height:1px;background:#cdb991;margin:20px 0}
.movenav{display:flex;align-items:center;gap:7px}
.movenav button,.next{padding:9px 15px;font-size:15px;min-height:44px;border:1px solid #577266}
.dfoot{padding:14px 22px;background:#092227;border-top:1px solid #715d40}
#guide{width:min(780px,94vw)}
.guidebody{padding:34px 44px 46px}
.guidebody h3{font:normal 27px var(--serif);color:var(--brass);margin:24px 0 7px}
.guidebody p{font-size:16px;color:#daebe2;line-height:1.65}
kbd{font:600 .84em var(--sans);display:inline-block;border:1px solid #7d988f;min-width:1.7em;text-align:center;color:#ffe4a6;background:#042124;border-radius:3px;padding:.05em .28em}
@media(max-width:1160px){
 .grid{grid-template-columns:repeat(4,minmax(0,1fr))}
 .harbor{right:-10%}
 .hero:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0c2b30 35%,transparent 65%);z-index:-1}
 .harbor{z-index:-2}
 .filters{gap:18px}.search input{width:148px}
}
@media(max-width:960px){
 .grid{grid-template-columns:repeat(3,minmax(0,1fr))}
 .intro{padding:26px 0 31px}
 .intro p{max-width:48%}.hero{min-height:235px}
 .harbor{right:-20%;height:90%}
 .controls{padding:18px 0;gap:14px}.filters{width:100%;justify-content:space-between;gap:0 12px}
 .search{width:100%}.search input{flex:1}
 .entry{grid-template-columns:36% 64%}
 .paper,figure{padding:24px}
}
@media(max-width:720px){
 header .row{min-height:64px}.mark{width:30px}.brand{gap:8px}.brand strong{font-size:16px}
 .guide{font-size:14px;padding:0 10px}.guide svg{display:none}
 .hero{align-items:start;min-height:0}
 .intro{padding:30px 0 38%}.intro p{font-size:17px;max-width:100%;width:405px}
 .hero:before{display:none}.harbor{height:auto;width:119%;right:-5%;mask-image:linear-gradient(180deg,transparent 0%,#000 22%)}
 h1{font-size:clamp(38px,10vw,60px);margin-bottom:.16em}
 .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:25px 15px}.controls{margin-bottom:20px}
 .filters{display:grid;grid-template-columns:repeat(3,1fr);gap:0 4px}
 .filters button{font-size:14px}.filters button small{margin-left:4px}
 .entry{display:block}.bar .small{font-size:10px;letter-spacing:.06em}
 dialog .bar{padding:4px 12px 4px 20px}.x{flex-shrink:0}
 figure .img{width:min(52vw,230px)}blockquote{font-size:18px}
 .history{font-size:19px}.piece .meta{padding-top:11px}
 .badge{font-size:10px;letter-spacing:.09em}.index{font-size:11px}
 .guidebody{padding:24px}.dfoot{padding:12px 16px}.movenav button,.next{padding:7px 10px;font-size:14px}
 .title{font-size:20px}.location{font-size:13px}.subtle{margin:0 .2em}
 footer .row{flex-wrap:wrap;font-size:13px}
}
@media(max-width:385px){
 .filters button small,.index{display:none}
 .title{font-size:19px}.small{letter-spacing:.07em}
 .shell{width:92%}.guide{padding:0 7px}.movenav{gap:4px}
}
@media(prefers-reduced-motion:no-preference){
 .piece img,.img:after{transition:filter .2s,opacity .2s}
 dialog[open]{animation:open .16s ease-out}
 @keyframes open{from{opacity:.25;transform:translateY(8px)}}
}
</style>
</head>
<body id="top">
<header><div class="shell row">
<div class="brand">
<svg class="mark" viewBox="0 0 44 44" fill="none" stroke="#efc57c" stroke-linejoin="round" aria-hidden="true">
<circle cx="22" cy="22" r="20.7" fill="#713b2b"/><circle cx="22" cy="22" r="17.5" opacity=".5"/>
<path d="M8 27Q21 31 36 25L31 32H13Z" fill="#efc57c"/><path d="M22 8V28M22 10Q13 15 13 24Q18 22 22 23M24 13Q30 15 32 22L24 23Z" fill="#d98b52"/>
<path d="M12 35H30M22 9L29 8L26 11Z"/></svg>
<strong>The Cinnabar Sea</strong></div>
<button class="guide" id="help" aria-haspopup="dialog">
<svg width="19" height="19" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M10 5Q6 2 1 3V16Q6 15 10 18Q14 15 19 16V3Q14 2 10 5V18"/></svg>Courier’s guide</button>
</div></header>
<main>
<section class="hero" aria-labelledby="title">
__HARBOR__
<div class="shell intro"><div class="eyebrow small">The Common Table</div>
<h1 id="title">What We <em>Carried</em></h1>
<p>Fifteen objects from the night markets and the wakes. Choose one to hear from the paws that held it.</p></div>
</section>
<section class="shell" aria-label="Objects">
<div class="controls row">
<div id="filters" class="filters" role="group" aria-label="Filter by rarity"></div>
<label class="search">
<svg width="17" height="17" viewBox="0 0 19 19" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="7.5" cy="7.5" r="6"/><path d="M12 12L18 18"/></svg>
<input type="search" id="search" aria-label="Search by object, place or effect" placeholder="Object, place or effect"></label>
</div>
<p class="sr" role="status" id="count"></p>
<ul class="grid" id="grid"></ul>
<p class="empty" id="empty" hidden>No objects match that search.<button id="reset">Show all objects</button></p>
</section>
</main>
<footer class="shell"><div class="row"><span>12 night markets <span class="subtle">✦</span> 3 wakes</span><a href="#top">Back to top ↑</a></div></footer>
<dialog id="detail" aria-labelledby="name">
<div class="row bar"><span class="small" id="folio"></span><span class="badge small" id="rarity"></span><button class="x" aria-label="Close object" autofocus>×</button></div>
<article class="entry">
<figure><span class="img"><img id="picture" width="256" height="256" alt=""></span>
<blockquote id="memory"></blockquote><figcaption class="small" id="who"></figcaption></figure>
<div class="paper"><h2 id="name"></h2>
<p class="source" id="source"></p>
<p class="history" id="history"></p>
<div class="line"></div>
<section class="use"><h3 class="small" id="duration"></h3><p id="effect"></p></section>
<section class="acquire"><h3 class="small" id="method"></h3><p id="way"></p></section>
</div></article>
<div class="row dfoot"><button id="how" class="next" aria-haspopup="dialog">Game guide</button><div class="movenav"><button id="prev" aria-label="Previous object">← Previous</button><button id="next" aria-label="Next object">Next →</button></div></div>
<span id="announcement" role="status" class="sr"></span>
</dialog>
<dialog id="guide" aria-labelledby="guideTitle">
<div class="bar row"><span class="small">The Common Table</span><button class="x" aria-label="Close guide" autofocus>×</button></div>
<article class="guidebody">
<h2 id="guideTitle">Courier’s guide</h2>
<h3>Open the night post</h3>
<p>Answer any waiting court letter. From the map press <kbd>U</kbd> for The Empire Below. Charter the post if prompted. Open the Night market or press <kbd>I</kbd> for Items. Browse with <kbd>←</kbd> and <kbd>→</kbd>. A jade diamond marks what you own.</p>
<h3>Buy at the market</h3>
<p>Bring the courier to the object’s home station with an empty bag. Press <kbd>1</kbd> in Items to buy it for the listed silver. Purchases and back room jobs share the same limit of one bargain each winter.</p>
<h3>Earn a neighbor’s gift</h3>
<p>At the home station press <kbd>B</kbd> for the Back room. Check the route and heat, then choose <kbd>2</kbd> to send the hidden parcel to the neighbors. A successful delivery lets you accept the home station’s object for free with <kbd>1</kbd> in Items. Each town offers one job. At ten heat the parcel is lost and the job closes. The object can still be bought.</p>
<h3>Claim a world boss relic</h3>
<p>Press <kbd>N</kbd> on the map for The Ninth Mouth. The three wakes start in 690, 750 and 850. In the matching wake, win against the whale, send <strong>at least 8 orders</strong> and contribute <strong>at least 110 power</strong> yourself. Each of the nine possible bells lasts two winters and accepts one order. Send a crew early. An early victory can leave you short of orders. Claim the relic with <kbd>1</kbd> in Items after the wake. No market sells these three.</p>
<h3>Use what you carry</h3>
<p>Choose an owned item and press <kbd>2</kbd> to apply its effect. You can use one item per winter. Regular, Uncommon and Rare objects stay in the collection after one use. Legendary and World boss objects are ready again after 25 winters. Use them before the accounts close in 883.</p>
</article>
</dialog>
<script>
'use strict';
const records=__DATA__,tiers=__RANKS__;
const $=id=>document.getElementById(id);
const put=(id,s)=>$(id).textContent=s;
const make=(tag,cls,text)=>{const el=document.createElement(tag);el.className=cls;if(text!=null) el.textContent=text;return el};
const fmt=n=>String(n).padStart(2,'0');
const here=d=>d.t===4?d.stop+' · '+d.year:d.stop+' · '+d.cost+' silver';
const detail=$('detail'),guide=$('guide');
let rank=-1,shown=[],current=0;
const buttons=['All',...tiers].map((tier,n)=>{
 const b=make('button','',tier);
 b.append(make('small','',n===0?15:records.filter(d=>d.t===n-1).length));
 b.onclick=()=>{rank=n-1;filter()};
 $('filters').append(b);return b;
});
const cards=records.map(d=>{
 const li=make('li',''),b=make('button','piece'),frame=make('span','img'),im=make('img','');
 b.setAttribute('aria-haspopup','dialog');
 li.dataset.t=d.t;im.alt='';im.src=d.src;im.width=im.height=256;frame.append(im);
 const meta=make('span','meta');
 meta.append(make('span','small badge',d.tier),make('span','index',fmt(d.i+1)));
 b.append(frame,meta,make('span','title',d.name),make('span','location',here(d)));
 b.onclick=()=>show(d.i);li.append(b);
 $('grid').append(li);
 return li;
});
function filter(){
 const q=$('search').value.trim().toLowerCase();
 shown=[];
 buttons.forEach((b,i)=>b.setAttribute('aria-pressed',i===rank+1));
 records.forEach(d=>{
 const match=(rank<0||d.t===rank)&&[d.name,d.stop,d.effect,d.tier,d.who,d.job,d.destination,d.year].join(' ').toLowerCase().includes(q);
 cards[d.i].hidden=!match;
 if(match)shown.push(d.i);
 });
 put('count',shown.length+' of 15 objects shown');
 $('empty').hidden=shown.length>0;
}
function show(i){
 current=i;
 const d=records[i],wake=d.t===4;
 detail.dataset.t=d.t;
 put('folio','Object '+fmt(i+1)+' of 15');put('rarity',d.tier);
 $('picture').src=d.src;$('picture').alt=d.alt;
 put('memory','“'+d.memory+'”');put('who',d.who);put('name',d.name);
 put('source',wake?'The Ninth Mouth · '+here(d):'Night market · '+here(d));
 put('history',d.story);put('effect',d.effect);
 put('duration',d.t>=3?'In use · Restores after 25 winters':'In use · Once per campaign');
 put('method',wake?'Claim at the end of the wake':'Buy or earn as a gift');
 put('way',wake?'Win '+d.stop+' with at least 8 orders and 110 power of your own. Claim this relic in Items. It never appears for sale.':'Buy at '+d.stop+' with an empty bag, or take “'+d.job+'” in the back room there. Deliver to the neighbors at '+d.destination+' and accept the gift in Items.');
 $('prev').disabled=$('next').disabled=shown.length<2;
 if(!detail.open)detail.showModal();
 detail.scrollTop=0;
 put('announcement',d.name+', '+d.tier+', '+here(d));
}
function step(k){
 if(shown.length>1)show(shown[(shown.indexOf(current)+k+shown.length)%shown.length]);
}
$('prev').onclick=()=>step(-1);$('next').onclick=()=>step(1);
$('reset').onclick=()=>{rank=-1;$('search').value='';filter();$('search').focus()};
$('search').oninput=filter;
$('how').onclick=$('help').onclick=()=>{guide.showModal();guide.scrollTop=0};
for(const dialog of [detail,guide]){
 dialog.querySelector('.x').onclick=()=>dialog.close();
 dialog.addEventListener('click',e=>{
 const r=dialog.getBoundingClientRect();
 if(e.target===dialog&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))dialog.close()
 });
}
detail.addEventListener('keydown',e=>{
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();step(e.key==='ArrowRight'?1:-1)}
});
filter();
</script>
</body>
</html>'''
def encode(v):
 return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
page=page.replace('__HARBOR__',harbor()).replace('__RANKS__',encode(ranks)).replace('__DATA__',encode(entries))
(here/'What We Carried.html').write_bytes(page.encode('utf-8'))
print('Wrote',len(page),'characters')
