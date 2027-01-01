"""Build the reading room in the source tree or a prepared portable release."""
from pathlib import Path
import sys, json, html, csv
ROOT=Path(__file__).resolve().parents[2]
checkout=len(sys.argv)==1
OUT=ROOT/'docs/table' if checkout else Path(sys.argv[1])
art=ROOT/'art/objects/icons' if checkout else OUT/'Objects'
def book(k):
    return [s.split('|') for s in (ROOT/'catalog'/f'{k}.txt').read_text(encoding='utf8').splitlines()]
towns="Red Stair|Throat Gate|Coal Lotus|Nacre Steps|White Bowl|Goat Track|Peach Ford|Reed Mile|Chain Mouth|Foldwater|Slack Isle|Root Market".split('|')
people,job,objects=map(book,['people','backroom','objects'])
icons=[p.name for p in sorted(art.glob('*.png'))]
assert len(icons)==len(objects)==15 and len(people)==len(job)==12
rows=[[towns[i],person[2],person[3],person[4],job[i][3],towns[int(job[i][1])],job[i][4],objects[i][3],icons[i]] for i,person in enumerate(people)]
page="""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Common Table · The Cinnabar Sea</title>
<style>
@font-face{font-family:Seal;src:url(fonts/Cinzel.ttf)}@font-face{font-family:Letter;src:url(fonts/Lato-Bold.ttf)}
*{box-sizing:border-box}html{background:#081e22;color:#faefcf;font:17px/1.55 Letter,sans-serif;scroll-behavior:smooth}body{max-width:1480px;margin:auto;padding:0 clamp(15px,5vw,80px) 48px}a{color:#f3c47c;text-decoration-color:#8c6738;text-underline-offset:.29em}button{font:inherit;cursor:pointer}a:hover,a:focus-visible{color:white}a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #8ce6ca;outline-offset:4px}
nav,footer,.row,.row a,.note,.courier{display:flex;flex-wrap:wrap;align-items:center;gap:15px 27px}nav,footer{justify-content:space-between;padding:22px 0}nav b,.cap,small{font-size:.75rem;color:#90d6bd;text-transform:uppercase;letter-spacing:.14em}nav b{color:#f2c077}nav a{font-size:.88rem}h1,h2,h3{font-family:Seal,Georgia,serif;font-weight:400;line-height:1.1;margin:0}h1{font-size:clamp(3rem,5.6vw,5.5rem);letter-spacing:-.035em;margin:20px 0;color:#ffe5a9}h2{font-size:clamp(1.6rem,3vw,2.6rem);margin:15px 0 24px}h3{font-size:1.55rem;margin:15px 0}p{color:#d8e2d7;margin:.7em 0 1.05em;max-width:68ch}
header{position:relative;isolation:isolate;overflow:hidden;border:1px solid #ac8153;min-height:510px;display:grid;align-items:center;background:#0a191b}header:before{position:absolute;inset:0;content:"";background:linear-gradient(90deg,#0a191b 22%,#0b1c1add 37%,#08181800 67%),linear-gradient(0deg,#04100c66,transparent 44%);z-index:-1}header img{position:absolute;right:0;top:0;width:78%;height:100%;object-fit:cover;object-position:52% 49%;z-index:-2}header div{padding:42px clamp(23px,4vw,66px)}header p{font:1.27rem/1.48 Georgia,serif;color:#fff2da;max-width:360px}header a,.pill{display:inline-block;background:#ae3c27;border:1px solid #ea9368;color:#fff8da;text-decoration:none;padding:10px 22px;margin-top:7px}header a:hover,.pill:hover{background:#ce4e30}
.row{border-bottom:1px solid #44605b;display:grid;grid-template-columns:repeat(3,1fr);padding:18px 0;gap:0}.row a{padding:8px 20px;line-height:1.45;text-decoration:none;column-gap:16px;flex-wrap:nowrap}.row img,.courier img{width:64px;height:64px;object-fit:cover}.row a+a{border-left:1px solid #44605b}.row span{display:block;color:#b8cac3;font-size:.88rem}
section{margin-top:58px;scroll-margin-top:22px}.pair,.trio{display:grid;grid-template-columns:1fr 1fr;gap:clamp(16px,3.3vw,55px);align-items:start}.trio{grid-template-columns:repeat(3,1fr);gap:18px}figure{margin:0}figure img{display:block;width:100%;height:auto;border:1px solid #44605b}figcaption,footer{font-size:.87rem;color:#acc3bc;margin-top:10px}
kbd{display:inline-block;font: .94em Letter;border:1px solid #759989;border-bottom-width:3px;border-radius:4px;padding:0 6px;color:#f8d595;background:#16373a}li{padding:0 0 .7em}ol{padding-left:1.3em}summary{color:#edc27f;cursor:pointer}
#ports{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}#ports button{background:none;color:#f1e2c6;border:1px solid #57756c;padding:7px 14px}#ports button[aria-pressed=true]{background:#e3ba70;border-color:#fff2c6;color:#261c12}#ports button:hover{border-color:#f1dca6}.paper{background:#f8e6bd;color:#38261b;padding:clamp(20px,3.4vw,48px);border-top:5px solid #c95b37}.paper p{font:1.2rem/1.5 Georgia,serif;color:#3c3023}.paper small{color:#933d25}.paper a{color:#762c20}.paper h3{margin:10px 0 16px}.courier{border-top:1px solid #bd9663;padding-top:18px;flex-wrap:nowrap;gap:16px}.courier img{height:80px;width:80px}.courier small{display:block}.trio article{padding:22px;background:#102d30;border-top:2px solid #a56d39;height:100%}.trio article img{width:min(100%,155px);display:block;margin:0 auto 15px}.trio article p{font-size:.97rem}.trio article strong{color:#efc37c}.note{font-size:.9rem;color:#acc3bc}footer{border-top:1px solid #43605a;margin-top:52px}#after{background:#071d20;padding-top:18px}
@media(max-width:880px){html{font-size:16px}.row a{padding:8px 10px}.row img{display:none}.row span{font-size:.83rem}header{min-height:450px}header:before{background:linear-gradient(90deg,#0a191b 22%,#071617bf 45%,transparent)}.pair,.trio{grid-template-columns:1fr}.paper article+article{border-top:1px solid #b38958;padding-top:16px}.trio article img{float:right;width:28%;margin:0 0 9px 18px}.trio article{display:flow-root}section{margin-top:38px}}
@media(max-width:600px){nav{gap:8px;padding:17px 0}nav div{font-size:.8rem}header{display:flex;align-items:end;min-height:540px}header img{width:100%;height:60%;object-position:center}header:before{background:linear-gradient(0deg,#081818 42%,#081818ba 62%,#08181800 81%)}header p{font-size:1.08rem}header div{padding-bottom:28px}.row{grid-template-columns:1fr;padding:9px 0}.row a+a{border:0}.row a{padding:7px}.row img{display:block;width:48px;height:48px}h1{font-size:2.6rem;margin:10px 0}.trio article img{float:none;width:100px;margin:0 auto}nav a{font-size:.81rem}.cap,small{letter-spacing:.09em}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
#crossing-book{margin-top:20px}.ledger{margin-top:16px;padding:clamp(16px,4vw,36px);border:1px solid #5e8878;background:#102b2d}.choice{display:flex;gap:15px 32px;align-items:center;flex-wrap:wrap}select{font:inherit;background:#f4e0bc;color:#341e17;border:none;padding:8px;margin:5px 0;max-width:100%}input[type=checkbox]{accent-color:#d9ad61;width:19px;height:19px;vertical-align:middle}.figures{display:grid;grid-template-columns:repeat(auto-fit,minmax(122px,1fr));gap:12px}.figures b{display:block;color:#ffd791;font-size:1.45em}.figures div{border-top:1px solid #688375;padding:8px 0;color:#b2d1c7}#afterword{font:1.2rem/1.4 Georgia,serif;color:#ffe1a1}.ledger .note{display:block;margin-bottom:0}
</style>
<nav><b>The Cinnabar Sea &nbsp; ◆ &nbsp; The Empire Below</b><div><a href="#play">How to play</a>　<a href="#stops">Twelve stops</a>　<a href="#relics">The wakes</a></div></nav>
<header><img src="Gallery/LastDumpling.png" alt="A cook in the lamplit court"><div><small>Peach Ford &nbsp; / &nbsp; Winter 881</small><h1>The<br>Common Table</h1><p>Six households sign a mat in six different stitches. Across the water, an exiled court is one boat short of home.</p><a href="#play">Take the last boat &nbsp; →</a></div></header>
<div class="row"><a href="The-Common-Table.html"><img src="Objects/07-wedding.png" alt=""><div>Open the album <span>People, keepsakes and street voices</span></div></a><a href="What%20We%20Carried.html"><img src="Objects/09-moth.png" alt=""><div>What We Carried <span>Fifteen illustrated treasures</span></div></a><a href="The-Empty-Address.html"><img src="Objects/00-seal.png" alt=""><div>The Empty Address <span>Letters from the night post</span></div></a></div>
<section id="play"><small>01 &nbsp; / &nbsp; A foot of matting</small><h2>Three winters to get home</h2><div class="pair"><div><p>__GAME__ Keep the game in a writable folder of its own. For a full campaign press <kbd>U</kbd> then <kbd>1</kbd>. For the shortest story, try this.</p>
<ol><li>At the title press <kbd>U</kbd> then <kbd>4</kbd>. Read the last page of Nao’s story. Press <kbd>3</kbd> to pack her mat.</li><li>Click <b>Routes</b>. Send Post to Red Stair with <kbd>Enter</kbd>. Press <kbd>Esc</kbd>, then <kbd>Enter</kbd> to close the winter. Answer any court letter.</li><li>Read the receipt with <kbd>U</kbd>. Press <kbd>4</kbd> for Twin Rafts. Commit the 26 silver and the seal. Return to the map and close another winter.</li></ol>
<details><summary>Try the crossing without the mat</summary><p>Both courts reach the same shore with 33 silver. The difference is eight supporters. Press the same keys again, skipping only the 3. Watch the flag on the rafts.</p></details></div>
<figure><a href="Gallery/raft.png"><img src="Gallery/raft.png" alt="Six signatures under the woven mat"></a><figcaption>Peach Ford · Click any game frame to see it at full resolution.</figcaption></figure></div></section>
<section id="stops"><small>02 &nbsp; / &nbsp; Inside the post</small><h2>Whose street is this?</h2><p>Choose a stop to meet someone and trace a local job across the map. In the game, open <kbd>U</kbd> and use <kbd>P</kbd> for People, <kbd>B</kbd> for the back room and <kbd>I</kbd> for your collection. Nothing here advances the calendar.</p><div id="ports" aria-label="Choose a station"></div>
<div class="pair paper" aria-live="polite"><article><small id="place"></small><h3 id="story"></h3><p id="opening"></p><div class="courier"><img id="piece" alt=""><div><small>At the market</small><a href="What%20We%20Carried.html" id="pieceName"></a></div></div></article><article><small id="destination"></small><h3 id="job"></h3><p id="crossing"></p><small>In the back room</small><p>Send the letter to the broker for extra silver, or help the neighbors and collect your gift from the town of departure. Each leg adds heat.</p></article></div>
<p class="note">People will wait. One answer each winter, a second decision two winters later, then a memory after three more. Carry a keepsake on your next successful trip. The black market takes one bargain a winter.</p></section>
<details id="crossing-book"><summary>Compare six crossings from Peach Ford to Foldwater</summary>
<div class="ledger">
<small>From the records &nbsp; / &nbsp; Tao in exile &nbsp; / &nbsp; 722</small><h3>The little lease</h3>
<p>A street’s worth of tenants have folded their names into a single envelope. A silk lender offers to buy the names. In Foldwater a weaver has already strung a loom wide enough to hold the deed.</p>
<div class="choice"><label>What goes under the seal? <select id="load"><option value="0">Just the letter</option><option value="1">A copy for the broker</option><option value="2" selected>The neighbors’ charter</option></select></label>
<label><input type="checkbox" id="mat" checked> Add a signed mat</label></div>
<p id="afterword" aria-live="polite"></p><div class="figures" id="amounts" aria-live="polite"></div>
<p class="note">Six recorded journeys from the same court. All three legs succeeded. Numbers in parentheses show the change from the plain letter. In a separate test at high heat, the patrol caught both hidden parcels and the mat stayed with Tao. <a href="Review/exile.csv">Read the eight records</a>.</p>
</div></details>
<section id="relics"><small>03 &nbsp; / &nbsp; The Ninth Mouth</small><h2>What the sea gave back</h2><p>__SAMPLES__ Each hunt has been won. The reward is still yours to claim.</p>
<div class="trio">__RELICS__</div><p>Press <kbd>U</kbd>, then <kbd>I</kbd>. Select the matching relic, press <kbd>1</kbd> to claim, then <kbd>2</kbd> when you want to use it. To earn one in your own campaign, win its wake with at least eight personal orders and 110 total power. No broker stocks these pieces.</p>
<details><summary>How long does an item last?</summary><p>Use one item per winter. Regular, uncommon and rare items have a single use. Legendary and world boss pieces return after 25 winters. Their stories stay in the collection. Check the current totals before using one. The court’s usual limits still apply.</p></details></section>
<section id="look"><small>04 &nbsp; / &nbsp; The Night Kitchen</small><h2>After the shutters close</h2><div class="trio">__FRAMES__</div></section>
<footer><div>Made for the courts of the Cinnabar Sea · Offline edition</div><div><a href="Guide.html">Field guide</a>　<a href="Review/Common-Table.html">Lattice review</a>　<a href="Notices/Game.html">Credits</a></div></footer>
<script>
const cards=__TOWNS__,el=id=>document.getElementById(id),buttons=cards.map((row,i)=>{const b=document.createElement('button');b.textContent=row[0];b.type='button';b.onclick=()=>show(i);el('ports').appendChild(b);return b});
function show(i){const r=cards[i];buttons.forEach((b,j)=>b.setAttribute('aria-pressed',i===j));['place','story','opening','job','destination','crossing','pieceName'].forEach((n,j)=>el(n).textContent=[r[0]+'   /   '+r[2],r[1],r[3],r[4],r[0]+'  →  '+r[5],r[6],r[7]][j]);el('piece').src='Objects/'+r[8];el('piece').alt=r[7]}
show(7)
const records=__FOLD__,outcomes=__TEXT__;
function compare(){const k=Number(el('load').value),j=Number(el('mat').checked),rec=records.find(d=>d.mode==k&&d.gift==j&&d.loss==0);
 el('afterword').textContent=outcomes[k]+(j?' Six signatures arrive with the post.':'');
 el('amounts').replaceChildren();
 for(const [key,label] of Object.entries({vault:'Silver',trust:'Trade trust',support:'Support',peace:'Local peace',harm:'Dependence',heat:'Heat'})){
 const n=Number(rec[key]),change=n-Number(records[0][key]),cell=document.createElement('div'),t=document.createElement('b');
 t.textContent=n+(change?' ('+(change>0?'+':'')+change+')':'');cell.append(t,label);el('amounts').append(cell)}}
el('load').onchange=el('mat').onchange=compare;compare()
</script>
</html>"""
with (ROOT/'checks/pocket/exile.csv').open() as f:
    matches=list(csv.DictReader(f))
page=page.replace('__FOLD__',json.dumps(matches)).replace('__TEXT__',json.dumps(["The seal is intact. The tenants still hold their list.",job[6][5],job[6][6]]))
relics=''
for k,(court,year) in enumerate([('Tao',708),('Sen',768),('Suy',868)],12):
    relics+=f'<article><img src="Objects/{icons[k]}" alt=""><small>Ledger {k-11} &nbsp; / &nbsp; {court} &nbsp; / &nbsp; {year}</small><h3>{html.escape(objects[k][3])}</h3><p>{objects[k][5]}</p><strong>{884-year} turns remain</strong></article>'
frames=''.join(f'<figure><a href="Gallery/{p}.png"><img loading="lazy" src="Gallery/{p}.png" alt="{desc}"></a><figcaption>{desc}</figcaption></figure>' for p,desc in [('dragon','Min’s dragon reads the unpaid wages.'),('kitchen','A wedding supper for two, at last.'),('lantern','One wick for everyone who missed the tide.')])
page=page.replace('__RELICS__',relics).replace('__FRAMES__',frames).replace('__TOWNS__',json.dumps(rows,ensure_ascii=False).replace('<','\\u003c'))
if checkout:
    game='Build the game from <a href="../../BUILD.md">the included source</a>.'
    samples='Unpack <a href="Campaigns.zip">the example campaigns</a> and follow README.txt to open Lantern, Glass or Crown in the game.'
    for source,dest in {
        'Gallery/LastDumpling.png':'../../art/kitchen/LastDumpling.png',
        'Objects/':'../../art/objects/icons/',
        'fonts/':'../../fonts/',
        'What%20We%20Carried.html':'../../art/objects/What%20We%20Carried.html',
        'The-Empty-Address.html':'../letters/The-Empty-Address.html',
        'Review/exile.csv':'../../checks/pocket/exile.csv',
        'Review/Common-Table.html':'../../checks/people/lattice/Common-Table.html',
        'Guide.html':'../CommonTable.md',
        'Notices/Game.html':'../../notices/Game.md',
    }.items():
        page=page.replace(source,dest)
else:
    game='Extract the Windows folder. Open <b>Play / The Cinnabar Sea.exe</b>.'
    samples='Three campaigns are waiting in the separate <b>Wakes</b> folder. Open its copy of the game and load a ledger through Save / load.'
page=page.replace('__GAME__',game).replace('__SAMPLES__',samples)
(OUT/'Start.html').write_bytes(page.encode('utf8'))
