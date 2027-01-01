const $=s=>document.querySelector(s), pad=n=>String(n).padStart(2,'0'), icon=name=>'<svg class="icon" aria-hidden="true"><use href="#'+name+'"/></svg>';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const captions=['The counting locks','The last ferry','Receipt of a letter','Mothmilk'];
const stationPlate=[1,0,3,1,2,0,2,1,2,3,1,0];
const fresh=()=>({active:0,answers:new Array(24).fill(0),imprints:new Array(24).fill(0),ledger:null,finale:false});
let state=fresh(),routeActive=0,view=0;
const count=k=>state.answers.filter(v=>v===k).length;
const done=()=>24-count(0);
const address=id=>D.names[id%12]+' · '+(id>11?'second letter':'first letter');
const verdict=k=>['Open','Delivered','Sold'][k];
const notice=t=>{$('#live').textContent=t};
const permitted=id=>id>=0&&id<24&&(id<12||!!state.answers[id-12]||!!state.imprints[id]);
const nextUnsealed=from=>{
 for(let j=1;j<=24;j++){const id=(j+from)%24;if(!state.answers[id]&&permitted(id))return id;}
 return -1;
};
const currentHouse=i=>state.ledger?state.ledger.lords[i]:null;
const stampHint=id=>(permitted(id)?verdict(state.answers[id]):'Read the first letter here to unlock')+' · '+address(id);
function miniCard(id){
 const v=state.answers[id],sel=id===state.active&&!state.finale;
 return '<button data-id="'+id+'" aria-label="'+esc(stampHint(id))+'" title="'+esc(stampHint(id))+'" '+(permitted(id)?'':'disabled ')+(sel?'aria-current="true"':'')+' class="ticket t'+v+'">'+(v?icon(v===1?'mail':'coin'):id>=12?'II':'I')+'</button>';
}
function stamps(){
 $('#stamps').innerHTML=Array.from({length:24},(_,i)=>miniCard(i)).join('');
 $('#count').textContent=pad(done());$('#sent').textContent=count(1);$('#sold').textContent=count(2);
 $('#reset').disabled=!done()&&!state.ledger;
 $('#source').innerHTML=state.ledger?'Snapshot · <b>'+esc(state.ledger.house)+'</b> · '+state.ledger.date+' · '+state.ledger.found+' matched':'Letters from <b>The Empire Below</b> &nbsp; / &nbsp; Offline reader';
 $('#hint').textContent=state.ledger?'Imported choices stay fixed. Unmatched letters are free to explore.':'Choose any station. Your decisions stay here until you clear or reload the page.';
}
function setting(i){
 const row=D.tab[i], image=state.finale?2:stationPlate[i];
 if($('#scene').getAttribute('src')!==D.art[image])$('#scene').src=D.art[image];$('#scene').alt='Blender scene at Red Stair. '+captions[image]+'.';
 $('#location').textContent='Red Stair   /   '+captions[image];
 $('#district').textContent=state.finale?'Last collection':'Station '+pad(i+1)+'   /   '+D.names[i];
 $('#holder').textContent=state.finale?'The night post':currentHouse(i)?currentHouse(i)+' holds it':'Beneath the city';
 $('#town').textContent=state.finale?'All twenty-four':i===0?'Bench Seven':row[1];
 $('#intro').textContent=state.finale?'By daybreak the bag is empty. Compare the two letters from any station to see what became of the people who wrote them.':row[2];
}
function page(id){
 let i=id%12,phase=id>11?1:0,row=D.tab[i],side=state.answers[id],author=row[3].split(', ');
 const imprint=state.imprints[id];
 let label=imprint<0?'Campaign archive':imprint?'Campaign · winter '+imprint:side?'Reader’s record':phase?'Second letter':'First letter';
 let text=esc(row[phase?7:4]);
 let html='<div class="paperTop"><div><div class="tiny">'+label+'</div><h3>'+esc(D.names[i])+'</h3></div>';
 html+='<div class="postage">'+printMark(i)+cancellation(i,phase)+'</div></div>';
 html+='<div class="bodyText"><p>'+text+'</p><div class="signature">— '+esc(author[0])+', <em>'+esc(author.slice(1).join(', '))+'</em></div></div>';
 if(side){
  const outcome=esc(row[(phase?7:4)+side]);
  html+='<section class="outcome type'+side+'"><div class="cut"><span class="ghostSeal">'+verdict(side)+'</span></div><p>'+outcome+'</p></section>';
 }else{
  html+='<div class="artspace">'+landscape(i)+'<div class="ribbon"><span class="thread"></span><span class="wax">'+icon('postmark')+'</span></div></div>';
 }
 $('#page').innerHTML=html;
 $('#letter').className=side?'stamped':'open';
 $('#actions').innerHTML=side?'<button class="action alt" data-act="route">'+icon('trip')+' Route book</button><button class="action good" data-act="next">'+(done()===24?'Last collection':'Next letter')+icon('forward')+'</button>':
 '<button class="action good" data-act="deliver">'+icon('mail')+'Deliver sealed</button><button class="action seller" data-act="sell">'+icon('coin')+'Sell to a broker</button>';
}
function choose(k){
 const id=state.active;
 if(state.finale||state.answers[id]||!permitted(id)||![1,2].includes(k))return;
 state.answers[id]=k;
 page(id);stamps();notice(verdict(k)+'. '+$('.outcome p').textContent);
 $('#letter').focus({preventScroll:true});
}
function openLetter(id,focus=true){
 if(!permitted(id))return;
 close();
 state.finale=false;state.active=id;
 setting(id%12);page(id);stamps();
 $('#letter').getAnimations().forEach(a=>a.cancel());
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
  $('#letter').animate([{transform:'perspective(1100px) rotateX(-22deg) translateY(-28px)',opacity:.18},{opacity:1,offset:.4},{transform:'none'}],{duration:570,easing:'cubic-bezier(.15,.72,.25,1)'});
 }
 if(focus){
  $('#letter').focus({preventScroll:true});
  if(innerWidth<=800) window.scrollTo({top:0,behavior:'instant'});
  notice(address(id));
 }
}
function next(){
 const id=nextUnsealed(state.active);
 if(id<0)end();else openLetter(id);
}
function afterword(){
 const sold=count(2),a=state.answers;
 if(!sold)return ['A bench of their own','The ministries ask for the names of the new letter carriers. Twenty-four replies come back in twenty-four hands. Each is signed with the address of somebody else.'];
 if(sold===24)return ['The night auction','The highest bidder buys the last address and sends a messenger to collect it. He comes back carrying half a bench. Someone has already sold the other half.'];
 if(a[0]===1&&a[12]===1&&a[20]===1)return ['The blue coat','At the seventh bench a young ferrier hangs up her coat. The girl without an address now carries a whole river of names. Beneath her dinner pail the old toll roll lies clean.'];
 if(a[2]===1&&a[14]===1&&a[21]===1)return ['An hour of quiet','The seventh whistle sounds in the Hush Room. Across the water the shuttles fall still. For one hour the hands own the time it takes to mend.'];
 if(a[11]===1&&a[23]===1)return ['A bowl for the road','At the seventh bench they weigh the letters against a serving of rice. By some miracle of the old brass pan there is just enough supper for everyone without a flag.'];
 if(sold>12)return ['The broker’s almanac','A new book appears beneath the stairs. For every household there is a name, an address and a price. The blank lines are the letters that made it through.'];
 return ['The other census','A handful of addresses are missing from the morning roll. Beside each empty space a clerk has drawn a boat. It is the nearest he can come to writing down a moving house.'];
}
function end(){
 if(done()!==24)return;
 close();state.finale=true;stamps();setting(0);
 const [heading,text]=afterword();
 $('#letter').className='complete';
 $('#page').innerHTML='<div class="last"><div class="tiny">Your reading &nbsp; / &nbsp; The last collection</div><h3>'+heading+'</h3><p>'+text+'</p><div class="impressions">'+state.answers.map((k,i)=>'<div class="impression" title="'+esc(stampHint(i))+'">'+printMark(i%12,k)+'<span>'+esc(D.names[i%12])+'<br>'+(i<12?'I':'II')+' · '+verdict(k)+'</span></div>').join('')+'</div><strong>'+count(1)+' delivered &nbsp; / &nbsp; '+count(2)+' sold</strong></div>';
 $('#actions').innerHTML='<button class="action alt" data-act="route">'+icon('trip')+'Revisit letters</button><button class="action good" data-act="restart">'+icon('again')+'Read again</button>';
 $('#page').insertAdjacentHTML('beforeend','<button class="keepsake" data-act="print">'+icon('book')+'Print this stamp album</button>');
 if(innerWidth<=800)window.scrollTo({top:0,behavior:'instant'});
 $('#letter').focus({preventScroll:true});notice(heading+'. '+text);
}
const dlg=$('#modal');
function close(){if(dlg.open)dlg.close();}
function panel(name,title,html){
 $('#panel').innerHTML='<div class="cap">The Empty Address</div><h2 id="heading">'+title+'</h2>'+html;
 dlg.className=name;
 if(!dlg.open)dlg.showModal();
 dlg.scrollTop=0;
}
function map(){
 // Offset the labels in the same schematic as their roads to preserve legibility at phone width.
 const point=i=>[42+D.stops[i][1]*10+[0,0,-7,0,-16,-13,-15,-30,31,20,8,-30][i],8+D.stops[i][2]*10+[0,0,0,2,-8,-6,13,0,-29,4,-10,0][i]];
 const paths=D.links.map(([a,b],j)=>{
  const [x,y]=point(a),[u,v]=point(b);
  return '<path class="line'+(j<7?0:j<13?1:2)+'" d="M'+x+' '+y+'L'+u+' '+v+'"/>';
 }).join('');
 const pins=D.names.map((name,i)=>{
  const [x,y]=point(i);let z=state.answers[i],k=state.answers[i+12];
  return '<button data-place="'+i+'" style="left:'+x/7.04+'%;top:'+y/4.12+'%" title="'+name+'" aria-label="'+name+', '+[z,k].filter(Boolean).length+' of two decided"><span>'+name+'</span><small><i class="pin p'+z+'"></i><i class="pin p'+k+'"></i></small></button>';
 }).join('');
 return '<div class="network"><svg viewBox="0 0 704 412" preserveAspectRatio="none" aria-hidden="true">'+engraveMap()+paths+'</svg>'+pins+'</div>';
}
function routePick(i){
 routeActive=i;
 document.querySelectorAll('[data-place]').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.place===i)));
 $('#station').innerHTML='<div class="stampPreview">'+printMark(i)+'</div><div class="cap">Station '+pad(i+1)+(currentHouse(i)?' / '+esc(currentHouse(i)):'')+'</div><h3>'+esc(D.names[i])+'</h3><p>'+esc(D.tab[i][1])+'<br>'+esc(D.tab[i][3])+'</p>'+[i,i+12].map(id=>'<button class="lineBtn" data-id="'+id+'" '+(permitted(id)?'':'disabled')+'>'+(id>11?'II':'I')+' &nbsp; '+(permitted(id)?state.answers[id]?verdict(state.answers[id]):'Read letter':'Read I first')+((state.imprints[id])?' · ledger':'')+icon('forward')+'</button>').join('');
}
function route(){
 panel('routes','Route book','<div class="routeGrid">'+map()+'<div id="station"></div></div><div class="legend"><span>Post</span><span>Canal</span><span>Tunnel</span><em>Choose a station. Its second letter opens after the first.</em></div>'+(done()===24?'<button class="action good" data-act="finish">Last collection</button>':''));
 routePick(state.active%12);
}
function gallery(i){
 view=(i+D.art.length)%D.art.length;
 panel('gallery','Red Stair &nbsp; / &nbsp; '+captions[view],'<img src="'+D.art[view]+'" alt="The imperial post beneath Red Stair, '+captions[view]+'"><div class="switcher"><button class="nav" data-act="prevPlate" aria-label="Previous scene">'+icon('back')+'</button><div class="cap">Blender &nbsp; / &nbsp; '+(view+1)+' of '+D.art.length+'</div><button class="nav" data-act="nextPlate" aria-label="Next scene">'+icon('forward')+'</button></div>');
}
function about(){
 panel('about','Before sunrise','<p>Twenty-four letters have reached the night post. Send each one on in confidence or let a black-market broker buy its contents. Read a reply at the same station or let the route carry you on. Your marks stay on the sheet until you restart or close this page.</p><p>These letters, routes and consequences come from <em>The Empire Below</em> for <em>The Cinnabar Sea</em>. The reading order and closing stories belong to this companion. There is no clock, purse or campaign simulation here.</p><p><b>Route book</b> visits the twelve stations. The two rows of tickets below the letter jump to the first and second collections. At the last collection you can print a keepsake of all twenty-four marks. Press Tab to move between controls, Enter to choose and Escape to close a panel. Select a scene to see all four Blender views of the sorting office.</p><p><b>Open ledger</b> optionally reads a copy of a local campaign. Nothing leaves your device. This reader never writes to a save.</p><details><summary>Type and credits</summary><p>Cinzel and Lato are included under the SIL Open Font License. The miniature scenes, print plates and correspondence were made for The Empire Below.</p><pre>'+esc($('#license').content.textContent)+'</pre></details>');
}
function restart(){
 panel('restart','A fresh reading','<p>Clear all choices and any loaded snapshot in this tab? Closing or reloading the page also clears them. All campaign files stay untouched.</p><div class="actions"><button class="action alt" data-act="close">Keep this reading</button><button class="action seller" data-act="confirm">Clear and restart</button></div>');
}
function parseLedger(bytes){
 if(bytes.length!==57344||String.fromCharCode(...bytes.subarray(0,8))!=='SEA684.G') throw Error('Choose a 57,344-byte SEA684.G ledger.');
 let fold=721;
 for(let i=16;i<bytes.length;i++)fold=(Math.imul(fold,31)+bytes[i])>>>0;
 if(fold!==new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength).getUint32(8,true)) throw Error('This ledger failed its checksum.');
 const b=bytes.subarray(48668,49148),y=bytes[16],us=bytes[17];
 if(!b[0])throw Error('This court has not opened the night post yet.');
 const lords=D.stops.map(([p])=>D.courts[bytes[3984+p]]);
 const invalid=()=>{throw Error('This ledger contains an inconsistent postal record.');};
 if(y>200||us>=15||lords.some(x=>!x)||b[0]>y+1||b[0]>200||b[32]!==(b[13]+b[20])%20||b[33]!==Math.min(20,b[13]+b[20])||b[13]+b[20]+b[0]>y+1)invalid();
 if(b.slice(14,20).reduce((n,v)=>n+v,0)!==b[13])invalid();
 let s=fresh(),last=y+1;
 if(b[208]>1)invalid();
 for(let n=0;n<b[33];n++){
   const k=210+12*((b[32]+19-n)%20),h=b.subarray(k,k+12);
   if(h[0]>=last||h[0]<b[0]||h[1]<1||h[1]>6||h[2]>=12||h[3]>=12||h[4]>=15||h[5]>2||h[7]>2||h[2]===h[3]||h[8]<1||h[8]>8||h[9]>=10||h[10]+h[11]>h[8]||h[6]>[0,5,18,38,11,2,24][h[1]]||(h[5]&&h[6]))invalid();
   last=h[0];
   if(!h[7])continue;
   const id=h[3]+(h[7]-1)*12;
   if(h[1]>2||h[5]||s.answers[id]||h[7]>b[52+h[3]])invalid();
   s.answers[id]=h[1];s.imprints[id]=683+h[0];
 }
 let total=0;
 for(let j=0;j<12;j++){if(b[52+j]>2)invalid();total+=b[52+j];}
 const dated=s.answers.filter(Boolean).length;
 if(total>b[14]+b[15]||total<dated||total-dated>b[13]+b[20]-b[33])invalid();
 if(b[208]===1){
   // The permanent postal archive uses station-major bits. The desk uses two chronological rows.
   for(let station=0;station<12;station++)for(let n=0;n<2;n++){
     const p=station*2+n,id=n*12+station;
     const sold=(b[205+(p>>3)]>>(p%8))&1;
     if(n>=b[52+station]){if(sold)invalid();continue;}
     if(s.answers[id]&&s.answers[id]!==sold+1)invalid();
     s.answers[id]=sold+1;if(!s.imprints[id])s.imprints[id]=-1;
   }
   if(s.answers.filter(k=>k===2).length!==b[15])invalid();
 }
 const found=s.answers.filter(Boolean).length;
 s.ledger={lords,house:D.courts[us],date:y?'winter '+(683+y):'spring 684',found,dated,missing:total-found};
 s.active=Math.max(0,s.answers.findIndex(x=>!x));
 return s;
}
let candidate=null;
function ledger(){
 candidate=null;
 panel('ledger','Open a campaign ledger','<p>Select a 57,344-byte <em>The Empire Below</em> save with the night post already open. Its twelve station holders and filed choices come from your campaign. The twenty most recent receipts can also supply dates. Earlier test ledgers without the archive use receipts alone, leaving unmatched choices open. The reader checks the file signature, checksum and relevant postal fields.</p><p>This is a local, read-only snapshot. Starting it replaces this reading in the tab. No full save is retained.</p><input id="file" type="file" accept=".sav"><div id="review" role="status"></div>');
 $('#file').addEventListener('change',async e=>{
  const file=e.target.files[0],review=$('#review');if(!file)return;
  candidate=null;review.textContent='Reading…';
  try{
   if(file.size!==57344)throw Error('Choose a 57,344-byte .sav file.');
   const s=parseLedger(new Uint8Array(await file.arrayBuffer()));
   if(!dlg.open||!review.isConnected||e.target.files[0]!==file)return;
   candidate=s;
   const l=s.ledger;
   review.innerHTML='<h3>'+esc(l.house)+' · '+l.date+'</h3><p>'+l.found+' choices matched, '+l.dated+' dated. '+(l.missing?l.missing+' earlier choices unavailable. ':'')+'All twelve station holders found.</p><button class="action good" data-act="apply">Start from this ledger</button>';
  }catch(err){review.textContent=err.message;}finally{if(e.target.files[0]===file)e.target.value="";}
 });
}
const commands={
 deliver:()=>choose(1),sell:()=>choose(2),route,about,close,next,restart,ledger,
 confirm:()=>{state=fresh();candidate=null;openLetter(0);},
 apply:()=>{if(candidate){state=candidate;candidate=null;openLetter(state.active);}},
 gallery:()=>gallery(state.finale?2:stationPlate[state.active%12]),prevPlate:()=>gallery(view-1),nextPlate:()=>gallery(view+1),finish:end,print:()=>{if(state.finale)window.print();}
};
document.addEventListener('click',e=>{
 const el=e.target.closest('button');
 if(el&&!el.disabled){
   const d=el.dataset;
   if(d.act)commands[d.act]?.();
   if(d.id!==undefined)openLetter(+d.id);
   if(d.place!==undefined)routePick(+d.place);
 }else if(e.target===dlg){
  const b=dlg.getBoundingClientRect();
  if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)close();
 }
});
dlg.addEventListener('close',()=>{if(!dlg.open){candidate=null;$('#panel').replaceChildren();}});
dlg.addEventListener('keydown',e=>{
 if(dlg.className==='gallery'&&['ArrowRight','ArrowLeft'].includes(e.key))gallery(view+(e.key==='ArrowRight'?1:-1));
});
openLetter(0,false);
