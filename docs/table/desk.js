const $=q=>document.querySelector(q), $$=q=>[...document.querySelectorAll(q)];
const two=n=>String(n).padStart(2,'0');
const esc=t=>String(t).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
const icon=(id,cl='sym')=>'<svg aria-hidden="true" class="'+cl+'"><use href="#'+id+'"/></svg>';
const phase=['At the door','Word sent','A reply','Word sent','Years later'];
const cargo=['','sealed post','a secret','mothmilk','a clinic','passage','grain'];
const outcome=['','Given in friendship','Shared in exile','Sold in the market'];
const images=['A cook with a steaming bowl at a dumpling stall','A flourished gold dragon on a paper stage','A tailor stitching a red coat','A courtyard where neighbors gather after dusk'];
const caption=['The last dumpling','The little dragon','The winter coat','The court of aprons'];
const placeholder=()=>Array.from({length:12},()=>({first:0,second:0,stage:0}));
let drafts=placeholder(),timeline=[],ledger=null,view='tale',station=0,readingPlace=0,query='',court='*',selectedDistrict=0,revision=0;
const states=()=>ledger?ledger.stories:drafts;
const resolved=()=>states().filter(r=>r.stage===4).length;
const answered=()=>states().filter(r=>r.first).length;
const thumb=i=>D.people[i][3].split(',')[0];
const timeLabel=st=>st.stage===4?'Keepsake earned':st.stage===3?'Awaiting the last word':st.stage===2?'A reply':st.stage===1?'Awaiting a reply':'Unanswered';
const finalText=i=>D.people[i][10+2*states()[i].first+states()[i].second];
function answers(i){
 const s=states()[i],r=D.people[i],a=s.first;
 return [[r[4],r[4+a],s.winter],[r[4+3*a],r[4+3*a+s.second],s.returned]].slice(0,s.second?2:a?1:0);
}
function lastGift(i){
 const s=states()[i];
 if(!ledger)return 'An illustration for your album';
 if(s.outcome)return outcome[s.outcome]+' · '+D.names[s.target-1]+' · Winter '+(683+s.date)+' · '+cargo[s.cargo];
 if(s.packed)return ledger.cargo?'On the way to '+D.names[ledger.destination]+' with '+cargo[ledger.cargo]:'Packed in your courier’s bag';
 return ledger.year===200?'Still with the family':'Available to pack at the table';
}
function notify(t){$('#status').textContent=t}
function command(label,go,cls='subtle',attrs=''){
 return '<button class="'+cls+'" data-go="'+go+'" '+attrs+'>'+label+'</button>';
}
function nextOpen(i){
 for(let k=1;k<=12;k++){
  const z=(i+k)%12;
  if(ledger?states()[z].first:states()[z].stage!==4)return z;
 }
 return -1;
}
function externalSource(){
 const active=!!ledger;
 $('#mode').hidden=!active;
 $('#mode').innerHTML=ledger?'<span>'+icon('bookmark')+'<b>'+esc(ledger.house)+'</b> · '+ledger.when+(ledger.inExile?' · In exile':ledger.seat?' · '+esc(ledger.seat):'')+' · '+ledger.choices+' recorded '+(ledger.choices===1?'answer':'answers')+' · Read only</span>'+command('Return to my reading','leave','mini'):'';
 $('.open span').textContent=active?'Change ledger':'Open ledger';
 $('.open').setAttribute('aria-label',$('.open span').textContent);
 $('#undo').hidden=active;
 $('#reset').hidden=active;
 $('#undo').disabled=!timeline.length;
 $('#reset').disabled=!timeline.length;
 $('#footnote').innerHTML=active?'Campaign snapshot · Your other reading is held aside.':'A reading copy · Choices last until you reload or close this page.';
}
function goView(v){
 view=v;
 render();
 focusPage(true);
}
function focusPage(top=false){
 const el=view==='tale'?$('#storyCopy'):$('#main');
 el.focus({preventScroll:true});
 if(top)window.scrollTo(0,0);
}
function goStation(i,jump=false){
 if(i<0||i>=12)return;
 if(!ledger)readingPlace=i;
 view='tale';station=i;
 render();
 focusPage(jump || window.innerWidth<790);
 notify(D.names[i]+'. '+D.people[i][2]+'. '+phase[states()[i].stage]);
}
function choose(option){
 if(ledger||view!=='tale'||![1,2].includes(option))return;
 const s=drafts[station];
 if(s.stage===4)return;
 if(s.first){s.second=option;s.stage=4}
 else{s.first=option;s.stage=2}
 timeline.push(station);
 render();focusPage();
 if(innerWidth<790){
   const t=$('#storyCopy').getBoundingClientRect();
   if(t.top<0||t.bottom>innerHeight)$('#storyCopy').scrollIntoView({block:'start'});
 }
 notify(s.stage===2?'Two winters later. '+D.people[station][4+3*option]:'Years later. '+finalText(station)+' '+D.gifts[station][1]+' added to your keepsakes.');
}
function erase(i){
 if(ledger)return;
 const a=drafts[i];
 if(!a.first)return;
 timeline.splice(timeline.lastIndexOf(i),1);
 if(a.second){a.second=0;a.stage=2}
 else{a.first=0;a.stage=0}
 goStation(i);
}
function close(){if($('#dialog').open)$('#dialog').close()}
function modal(title,body,k='Album notes'){
 $('#content').innerHTML='<div class="small red">'+k+'</div><h2 id="dt">'+title+'</h2>'+body;
 if(!$('#dialog').open)$('#dialog').showModal();
 $('#dialog').scrollTop=0;
}
function recall(i){
 const stories=states()[i],who=D.people[i];
 const body=answers(i).map(([prompt,choice,time],n)=>'<div class="memory"><div class="small" >'+(ledger?'Year '+(683+time):n?'Two winters later':'At the door')+'</div><p>'+esc(prompt)+'</p><b>'+icon('flower','floret')+esc(choice)+'</b></div>').join('');
 return body+(stories.stage===4?'<div class="memory"><div class="small">Years later</div><p>'+esc(finalText(i))+'</p><div class="giftbox">'+art(i)+'<div><strong>'+esc(D.gifts[i][1])+'</strong><p>'+esc(D.gifts[i][2])+'</p><em>'+esc(lastGift(i))+'</em></div></div></div>':'');
}
function showRecall(i){
 modal(esc(D.people[i][2]),recall(i)+(states()[i].stage===4?oral(i):'')+'<div class="pair">'+command('Open story '+icon('forward'),'read','solid','data-z="'+i+'"')+(!ledger?command('Revisit last choice','revisit','subtle','data-z="'+i+'"'):'')+'</div>',two(i+1)+' · '+esc(D.names[i])+' · '+esc(thumb(i)));
}
function recorded(i){
 const s=states()[i];
 let msg='This book records no answer here.';
 if(s.stage===1||s.stage===3){
   let y=s.stage===1?s.winter+685:s.returned+686;
   msg=y>883?'The campaign ends before the next reply.':(s.stage===1?'A reply can reach you in ':'The keepsake will be ready in ')+y+'.';
 }else if(s.stage===2)msg=ledger.year===200?'The second question was still open when the campaign ended.':'A reply is waiting in People at the night post.';
 let night=s.first?command('Read the record','recall','subtle'):'';
 if(s.stage===0 && !ledger.choices)msg='This ledger has no table answers yet. Visit People in the game, or explore both stories and keepsakes in the reading copy.';
 return '<div class="waiting"><p>'+msg+'</p><div class="pair">'+night+command('Explore on my own','leave','solid')+'</div></div>';
}
function entry(i){
 const r=D.people[i],s=states()[i],idx=s.stage>=2?4+3*s.first:4;
 const line=s.stage===4?finalText(i):r[idx];
 const stamp=phase[s.stage];
 let d=stamp;
 if(!ledger && s.stage===2)d='Two winters later';
 if(ledger && s.stage===2)d='The next question';
 let text='<div class="spreadHead"><span class="small">Household '+two(i+1)+' &nbsp; / &nbsp; '+esc(D.names[i])+'</span><span class="stage">'+[0,2,4].map((n,k)=>'<i class="'+(s.stage>=n?'past':'')+'"></i>').join('')+'</span></div>';
 text+='<div class="titleBox"><h2>'+esc(r[2])+'</h2></div><div class="instant small"><span>'+d+'</span></div>';
 text+='<p class="prose">'+esc(line)+'</p>';
 if(s.stage===4){
  text+='<div class="token">'+art(i)+'<div><span class="small red">Keepsake '+two(i+1)+'</span><h3>'+esc(D.gifts[i][1])+'</h3><p>'+esc(D.gifts[i][2])+'</p>'+(ledger?'<em>'+esc(lastGift(i))+'</em>':'')+'</div></div>';
  const n=nextOpen(i);
  const next=(n<0 || n===i)?command('See the album '+icon('forward'),'shelf','solid'):command((ledger?'Next memory':'Next story')+' '+icon('forward'),'next','solid');
  text+='<div class="pair">'+command('Choices &amp; history','recall')+next+'</div>';
 }else if(ledger)text+=recorded(i);
 else{
   text+='<div class="decisions">'+[1,2].map(o=>'<button data-pick="'+o+'"><span class="count">'+o+'</span><span>'+esc(r[idx+o])+'</span>'+icon('forward')+'</button>').join('')+'</div>';
 }
 if(s.first && s.stage!==4)text+='<button data-go="recall" class="answer">'+icon('bookmark')+'<span>'+esc(answers(i).map(t=>t[1]).join(' · '))+'</span></button>';
 return text;
}
function ribbon(){
 return '<section class="ribbon" aria-label="All twelve households"><div class="shelfTitle"><span class="small">Your keepsakes</span><b>'+two(resolved())+' <em>/ 12</em></b></div><div class="clips">'+D.people.map((r,i)=>{
  const a=states()[i],hint=D.names[i]+' · '+thumb(i)+' · '+(a.stage===4?D.gifts[i][1]:timeLabel(a));
  return '<button class="clip s'+a.stage+'" data-z="'+i+'" aria-label="'+esc(hint)+'" title="'+esc(hint)+'" '+(station===i?'aria-current="step"':'')+'>'+art(i)+'<span>'+two(i+1)+'</span></button>';
 }).join('')+'</div></section>';
}
function tale(){
 const i=station,r=D.people[i],plate=+r[1],p=D.sites[i],d=ledger?+ledger.hardships[p]:0,coat=ledger?'Held by '+D.courts[ledger.owners[p]]:D.names[i];
 let subtitle=r[3].split(', ');
 return '<section class="folio"><div class="leaf picture"><div class="painting"><img src="'+D.art[plate]+'" alt="'+images[plate]+'."><button class="magnify" data-go="enlarge" aria-label="Enlarge '+caption[plate]+'" title="Enlarge scene"><svg class="sym" viewBox="0 0 24 24"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button></div>'+
 '<div class="portrait"><div class="stamp" aria-hidden="true">'+icon('flower','floret')+'<b>'+two(i+1)+'</b></div><div><h3>'+esc(subtitle[0])+'</h3><div>'+esc(subtitle.slice(1).join(', '))+'</div></div><div class="turns">'+command(icon('back'),'prev','round','aria-label="Previous household" title="Previous household"')+command(icon('forward'),'fwd','round','aria-label="Next household" title="Next household"')+'</div></div>'+
 '<button class="whisper" data-go="district" data-district="'+p+'"><span class="small">'+esc(coat)+' · Street voice '+icon('forward')+'</span><span>'+esc(D.voices[p][2+d])+'</span></button></div>'+
 '<div class="leaf story" tabindex="-1" id="storyCopy">'+entry(i)+'</div></section>'+ribbon();
}
function album(){
 const n=resolved();
 return '<section class="case"><div class="heading"><div><span class="small">Collected at the common table</span><h2>'+(n===12?'Twelve small things':n?'Keepsakes · '+n+' of 12':'The keepsake shelf')+'</h2></div><p>'+(ledger?'Only completed memories are colored in. Open one for its winter dates and journey.':n===12?'A clerk brings a thirteenth label for the table itself. Twelve hands hold it steady while he pastes it underneath.':'Answer both questions at a table to bring its keepsake home. Open a colored card to reread the whole story.')+'</p></div><div class="rack">'+D.people.map((r,i)=>{
  const s=states()[i],done=s.stage===4,saved=!!ledger && !!s.first;
  return '<button class="cabinet '+(done?'earned':'')+'" data-go="'+(saved||done?'recall':'read')+'" data-z="'+i+'"><span class="slotTop"><span>'+two(i+1)+' · '+esc(D.names[i])+'</span>'+icon('forward')+'</span><span class="die">'+art(i)+'</span><b>'+esc(done?D.gifts[i][1]:r[2])+'</b><span class="elucidate">'+esc(done?(ledger?lastGift(i):D.gifts[i][2]):thumb(i)+' · '+timeLabel(s))+'</span></button>';
 }).join('')+'</div></section>';
}
function shownDistricts(){
 return D.voices.map((_,p)=>p).filter(p=>{
  if(court!=='*' && +court!==Math.floor((p+3)/4))return false;
  return !query || D.voices[p].slice(1).join(' ').toLowerCase().includes(query.toLowerCase().trim());
 });
}
function districtList(){
 const options=shownDistricts();
 if(options.length && !options.includes(selectedDistrict))selectedDistrict=options[0];
 $('#nMatches').textContent=options.length+' '+(options.length===1?'district':'districts');
 $('#streetIndex').innerHTML=options.map(p=>'<button data-street="'+p+'" '+(p===selectedDistrict?'aria-current="true"':'')+'><span>'+two(p+1)+'</span> '+esc(D.voices[p][1])+'</button>').join('');
 $('#viewDistrict').innerHTML=options.length?district(selectedDistrict):'<div class="empty"><h3>No matching districts</h3><p>Try a shorter name, a different court or a word from one of the stories.</p>'+command('Show all districts','unfilter','solid')+'</div>';
}
function district(p){
 const row=D.voices[p],owner=Math.floor((p+3)/4),z=D.depots[p];
 const comp=ledger?'Held by '+D.courts[ledger.owners[p]]+' · '+ledger.when:'Opening court · '+D.courts[owner];
 const notes=['A peaceful year','A hard year'];
 return '<div class="spreadHead"><span class="small">District '+two(p+1)+' &nbsp; / &nbsp; '+esc(comp)+'</span>'+icon('flower','floret')+'</div><h2>'+esc(row[1])+'</h2><div class="streetScenes">'+notes.map((note,i)=>{
   const marked=ledger&&+ledger.hardships[p]===i;
   return '<div '+(marked?'class="actual"':'')+'><div class="small">'+note+(marked?' · In your ledger':'')+'</div><p>'+esc(row[i+2])+'</p></div>';
 }).join('')+'</div><div class="guide"><div class="pair">'+command(icon('back'),'lastStreet','round','aria-label="Previous district"')+command(icon('forward'),'nextStreet','round','aria-label="Next district"')+'</div>'+command('Visit '+esc(thumb(z))+' at '+esc(D.names[z])+' '+icon('forward'),'read','subtle','data-z="'+z+'"')+'</div>';
}
function voices(){
 return '<section class="case"><div class="heading"><div><span class="small">The fifty-seven districts</span><h2>Street voices</h2></div><p>'+(ledger?'Both scenes are shown. The colored one matches the district conditions in your ledger.':'Find the same neighbor in a peaceful year and in a hard one. Look for a name, a place or an object the neighbors share.')+'</p></div><div class="gazette"><div class="drawer"><div class="search"><input id="search" aria-label="Search district voices" placeholder="Search people or places" type="search" value="'+esc(query)+'"><select id="districtHouse" aria-label="Filter by opening court"><option value="*">All opening courts</option>'+D.courts.map((name,i)=>'<option value="'+i+'" '+(String(i)===court?'selected':'')+'>'+esc(name)+'</option>').join('')+'</select></div><div class="small" id="nMatches"></div><div id="streetIndex"></div></div><article id="viewDistrict"></article></div></section>';
}
function selectStreet(p,scroll=false){
 selectedDistrict=p;
 districtList();
 const e=$('[data-street="'+p+'"]');
 if(e){
  const box=$('#streetIndex'),br=box.getBoundingClientRect(),r=e.getBoundingClientRect();
  if(r.bottom>br.bottom)box.scrollTop+=r.bottom-br.bottom+2;
  if(r.top<br.top)box.scrollTop-=br.top-r.top+2;
  if(scroll && innerWidth<790)$('#viewDistrict').scrollIntoView({block:'nearest'});
 }
}
function alterStreet(dir){
 const a=shownDistricts();
 if(a.length)selectStreet(a[(a.indexOf(selectedDistrict)+dir+a.length)%a.length],true);
}
function render(){
 externalSource();
 $$('[data-view]').forEach(b=>{
  if(b.dataset.view===view)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current');
 });
 $('#main').innerHTML=view==='tale'?tale():view==='keeps'?album():voices();
 if(view==='voices')selectStreet(selectedDistrict);
}
function printPages(){
 let cards=[];
 if(view==='voices'){
  cards=shownDistricts().map(p=>'<article><h2>'+two(p+1)+' · '+esc(D.voices[p][1])+'</h2>'+[0,1].map(k=>'<section><b>'+(k?'A hard year':'A peaceful year')+(ledger&&+ledger.hardships[p]===k?' · In your ledger':'')+'</b><p>'+esc(D.voices[p][2+k])+'</p></section>').join('')+'</article>');
 }else{
  for(let i=0;i<12;i++)if(states()[i].first){
   const s=states()[i];
   let unfinished='';
   if(s.stage===2)unfinished='<p><i>A reply</i> · '+esc(D.people[i][4+3*s.first])+'</p>';
   cards.push('<article><div class="small">'+two(i+1)+' · '+esc(D.names[i])+' · '+esc(D.people[i][3])+'</div><h2>'+esc(D.people[i][2])+'</h2>'+recall(i)+unfinished+'</article>');
  }
 }
 if(!cards.length)cards=['<article><h2>'+esc(D.people[station][2])+'</h2><p>'+esc(D.people[station][4])+'</p><p>No answers recorded.</p></article>'];
 const heading='<div class="printHead"><b>The Common Table</b> &nbsp; / &nbsp; '+(view==='voices'?'Street voices':'Keepsakes')+' &nbsp; · &nbsp; '+(ledger?esc(ledger.house)+' · '+ledger.when:'My reading')+'</div>';
 let stack='';
 const size=view==='voices'?4:2;
 for(let i=0;i<cards.length;i+=size)stack+='<section class="sheet">'+heading+cards.slice(i,i+size).join('')+'<small>The Empire Below &nbsp; / &nbsp; '+(1+i/size)+' of '+Math.ceil(cards.length/size)+'</small></section>';
 $('#pages').innerHTML=stack;
}
function printDialog(){
 const n=view==='voices'?shownDistricts().length:answered();
 const thing=view==='voices'?(n===1?'district':'districts'):(n===1?'household':'households');
 modal('A copy for the shelf','<p>'+(n?(view==='voices'?'Print both scenes from the '+n+' selected '+thing+'.':'Print the recorded answers from '+n+' '+thing+' and all the keepsakes collected so far.'):'Choose a story or a district first.')+'</p>'+(n?command(icon('print')+' Print or save as PDF','printNow','solid'):'')+'<p class="note">In the print window, use portrait orientation and A4 or Letter paper.</p>','The Common Table');
}
async function importFile(file){
 if(!file)return;
 const id=++revision;
 try{
   if(file.size!==57344)throw Error('Choose a 57,344-byte game ledger with the .sav extension.');
   const item=readLedger(await file.arrayBuffer());
   if(id!==revision)return;
   ledger=item;
   station=item.inBag>=0?item.inBag:item.stories.findIndex(s=>s.outcome);
   if(station<0)station=item.stories.findIndex(s=>s.first);
   if(station<0)station=item.where;
   query='';court='*';selectedDistrict=D.sites[station];
   view='tale';close();render();focusPage(true);
   notify('Opened '+ledger.house+' in read-only mode with '+ledger.choices+' answers.');
 }catch(e){
   if(id===revision)modal('Could not open this ledger','<p>'+esc(e.message)+'</p><p>Your reading is unchanged.</p>'+command('Choose a different file','pick','solid'),'Local ledger');
 }
}
function help(){
 modal('One thing to take home','<p>Start with Min at Red Stair or choose any household along the bottom edge. Your first answer changes the question you get two winters later. The second brings a keepsake and one of four endings.</p><p>Here the years turn with the page. In the game, commission the night post with <b>U</b>, choose <b>People</b> and visit a household. The game handles travel, prices and winter closes.</p><h3>Two separate readings</h3><p>Open a commissioned ledger to read the household choices you made in the campaign. The album can show when a keepsake traveled, where it went and how it was received. Return to your own reading at any time. Nothing is uploaded, changed on disk or saved between visits.</p><p>Street voices pairs two views of each neighborhood. The game uses the harder scene during occupation, a sack, local dependence of five or more, or a ruler’s peace below 45.</p><p>Use the arrow keys to change households or districts. In a story, press <b>1</b> or <b>2</b> to answer. From the keepsake shelf you can revisit a decision or print a copy.</p><h3>Colophon</h3><p>Made for The Cinnabar Sea · The Empire Below. The four Blender scenes depict one night kitchen and its neighbors. Twelve hand-drawn emblems stand for the keepsakes. The household stories and street scenes come from the game catalogue. Each finished story also opens an oral history, written for this album. These craft memories are fiction and do not come from your ledger.</p><details><summary>Type licenses · Cinzel and Lato</summary><div id="ofl"></div></details>');
 $('#ofl').append($('#licenses').content.cloneNode(true));
}
function act(go,b){
 const i=b.dataset.z===undefined?station:+b.dataset.z;
 switch(go){
  case 'load':modal('Read a campaign','<p>Choose a <b>.sav</b> ledger with the night post commissioned. Your own reading stays here while you look through the campaign.</p><p>The album reads your file locally. It checks the relevant records and never writes back. Only the game can check that a whole campaign can resume.</p>'+command(icon('open')+' Choose a ledger','pick','solid')+'<p class="note">A current SEA684.G file is 57,344 bytes. Older saves may have no household answers.</p>','Private · Read only');break;
  case 'pick':$('#file').value='';$('#file').click();break;
  case 'leave':{
   ++revision;ledger=null;
   if(b.closest('#storyCopy'))readingPlace=station;
   station=readingPlace;view='tale';render();focusPage(true);notify('Your own reading is open.');break;
  }
  case 'dismiss':close();break;
  case 'print':printDialog();break;
  case 'printNow':close();printPages();window.print();break;
  case 'help':help();break;
  case 'shelf':goView('keeps');break;
  case 'recall':showRecall(i);break;
  case 'revisit':close();erase(i);break;
  case 'back':if(timeline.length)erase(timeline[timeline.length-1]);break;
  case 'reset':modal('Clear your reading?','<p>All the choices and keepsakes in this reading will disappear. Your game files are untouched.</p><div class="pair">'+command('Keep reading','dismiss')+command('Clear this reading','restart','solid redButton')+'</div>');break;
  case 'restart':if(!ledger){drafts=placeholder();timeline=[];close();goStation(0,true)}break;
  case 'read':close();goStation(i,true);break;
  case 'prev':goStation((station+11)%12);break;
  case 'fwd':goStation((station+1)%12);break;
  case 'next':goStation(nextOpen(station));break;
  case 'visit':close();selectedDistrict=+b.dataset.district;query='';court='*';goView('voices');break;
  case 'district':selectedDistrict=+b.dataset.district;query='';court='*';goView('voices');break;
  case 'lastStreet':alterStreet(-1);break;
  case 'nextStreet':alterStreet(1);break;
  case 'unfilter':query='';court='*';render();break;
  case 'enlarge':{
   const plate=+D.people[station][1];
   modal(caption[plate],'<img class="fullPlate" src="'+D.art[plate]+'" alt="'+images[plate]+'">','The night kitchen · Plate '+two(plate+1));break;
  }
 }
}
document.addEventListener('click',e=>{
 const b=e.target.closest('button');
 if(!b||b.disabled)return;
 if(b.dataset.view)goView(b.dataset.view);
 else if(b.dataset.go)act(b.dataset.go,b);
 else if(b.dataset.pick)choose(+b.dataset.pick);
 else if(b.dataset.street!==undefined)selectStreet(+b.dataset.street,true);
 else if(b.dataset.z!==undefined)goStation(+b.dataset.z,true);
});
document.addEventListener('keydown',e=>{
 if($('#dialog').open||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.repeat||e.target.matches('input,select,textarea'))return;
 const dir=e.key==='ArrowLeft'?-1:e.key==='ArrowRight'?1:0;
 if(dir && view==='tale'){e.preventDefault();goStation((station+dir+12)%12)}
 if(dir && view==='voices'){e.preventDefault();alterStreet(dir)}
 if(view==='tale'&&(e.key==='1'||e.key==='2'))choose(+e.key);
});
document.addEventListener('input',e=>{if(e.target.id==='search'){query=e.target.value;districtList()}});
document.addEventListener('change',e=>{
 if(e.target.id==='districtHouse'){court=e.target.value;districtList()}
 if(e.target.id==='file')importFile(e.target.files[0]);
});
window.addEventListener('beforeprint',printPages);
window.addEventListener('afterprint',()=>$('#pages').replaceChildren());
render();
