// Runs in an instrumented copy only. The release album never reads test files.
async function exercise(spec){
 const mock=b=>({size:b.length,arrayBuffer:()=>Promise.resolve(b.buffer)});
 const errors=[],check=(x,k)=>{if(!x)errors.push(String(k))};
 const result={errors, widths:spec.widths,layouts:0,codas:0,illustrations:0,voices:0,imports:0,invalid:0,savedAnswers:0,locations:0,freight:[0,0,0],stages:[0,0,0,0,0],picker:false,undo:false,printSheets:0};
 const bytes=s=>Uint8Array.from(atob(s),ch=>ch.charCodeAt(0));
 const click=q=>{let e=$(q);if(!e)throw Error('Missing '+q);e.click()};
 const changeView=name=>click('[data-view="'+name+'"]');
 const reset=()=>{ledger=null;drafts=placeholder();timeline=[];goStation(0)};
 const debug=(i,a,b)=>[i,a,b].join('–');
 function layout(label){
   const doc=document.documentElement;
   check(doc.scrollWidth<=doc.clientWidth+1,label+' overflow '+doc.scrollWidth+'/'+doc.clientWidth);
   for(let t of $$('header, .story, .picture,.cabinet,.slotTop,.streetScenes,nav,footer,.ribbon,.mode,.whisper,.clips,.turns,.tools,.portrait,.pair,.prose,.decisions button,.clip,.giftbox,.token,.guide,.drawer')){
    if(t.offsetWidth && t.scrollWidth>t.clientWidth+2)errors.push(label+' internal '+t.className+' '+t.scrollWidth+'/'+t.clientWidth);
   }

   for(const set of [['.brand','nav','.tools'],['.story','.picture'],['.turns','.portrait h3'],['.mode span','.mode button'],['.decisions button'],['.clip'],['.cabinet'],['.guide>.pair','.guide>.subtle']]){
     const els=$$(set.join(',')).filter(t=>t.offsetWidth);
     const boxes=els.map(t=>t.getBoundingClientRect());
     for(let i=0;i<boxes.length;i++)for(let j=i+1;j<boxes.length;j++){
       const a=boxes[i],b=boxes[j];
       if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>2 && Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2)errors.push(label+' overlap '+set[0]);
     }
   }
   result.layouts++;
 }
 parent.document.title='loading'; await document.fonts.ready;parent.document.title='fonts';
 D.art.fill(D.art[0].slice(0,22)+'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+kvWQAAAAASUVORK5CYII=');check(D.art.length===4,"four plates");
 for(let i=0;i<12;i++)for(let a=1;a<3;a++)for(let b=1;b<3;b++){
  reset();click('.clip[data-z="'+i+'"]');const q=debug(i,a,b),row=D.people[i];
  check(station===i && $('.prose').textContent===row[4],q+' open');
  click('[data-pick="'+a+'"]');check($('.prose').textContent===row[4+3*a],q+' second');
  click('[data-pick="'+b+'"]');check($('.prose').textContent===row[10+2*a+b],q+' coda');
  check($('.token h3').textContent===D.gifts[i][1],q+' gift');
  click('[data-go="recall"]');
  check($$('.memory b')[0].textContent===row[4+a]&&$$('.memory b')[1].textContent===row[4+3*a+b],q+' recall');
  check(!!$('.oral'),'oral '+q);result.codas++;
  if(a===1 && b===1){click('[data-go="visit"]');check(selectedDistrict===lore[i][0] && $('#viewDistrict h2').textContent===D.voices[lore[i][0]][1],'craft exchange '+i)}else close();
 }
 erase(11);check(!drafts[11].second && drafts[11].first===2,'undo second');click('#undo');check(!timeline.length,'undo first');result.undo=true;
 for(let i=0;i<12;i++){
   goStation(i);choose(1);choose(2);
   check($('.token .cut use').getAttribute('href')==='#cut'+i,'SVG '+i);
   check($('.token .cut use').getBBox().width>=50,'drawing '+i);
   result.illustrations++;
 }
 changeView('keeps');check($$('.earned').length===12,'all pieces');
 printPages();result.printSheets=$$('.sheet').length;check($$('#pages .giftbox').length===12&&result.printSheets===6,'print all');
 changeView('voices');
 for(let p=0;p<57;p++){
   click('[data-street="'+p+'"]');
   check($('#viewDistrict h2').textContent===D.voices[p][1] && $$('.streetScenes p').every((t,k)=>t.textContent===D.voices[p][k+2]),'street '+p);
   result.voices+=2;
 }
 printPages();check($$('#pages article').length===57,'print voices');$('#pages').replaceChildren();
 $('#search').value='Red Stair';$('#search').dispatchEvent(new Event('input',{bubbles:true}));check($('#streetIndex').children.length>=1,'search');
 $('#search').value='NoMatchingDistrictXX';$('#search').dispatchEvent(new Event('input',{bubbles:true}));check(!!$('.empty'),'search empty');
 click('[data-go="unfilter"]');
 $('#districtHouse').value='0';$('#districtHouse').dispatchEvent(new Event('change',{bubbles:true}));
 check($('#streetIndex').children.length===1,'court filter');
 court='*';query='';
 reset();choose(2);
 parent.document.title='ui';const prior=JSON.stringify(drafts);
 for(const example of spec.examples){
   const input=bytes(example.save);
   const f=new File([input],'play.sav');
   await importFile(f);
   check(!$('#dialog').open,'load '+example.id);
   if(!ledger)throw Error('Rejected valid snapshot '+example.id);
   let count=0;
   for(let z=0;z<12;z++){
     const s=ledger.stories[z],row=example.stories[z];
     check(JSON.stringify([s.first,s.winter,s.second,s.returned,s.target,s.date,s.cargo,s.outcome,s.stage,+s.packed])===JSON.stringify(row),'record '+example.id+'/'+z);
     result.stages[s.stage]++;
     if(s.first)count++;if(s.second)count++;
     if(s.outcome)result.freight[s.outcome-1]++;
     if(!s.first)continue;
     goStation(z);
     check(!$('.decisions button'),'open answer in campaign');
     if(s.stage===4){
      check($('.token h3').textContent===D.gifts[z][1],'gift caption');
      if(s.outcome)check($('.token em').textContent.includes('Winter '+(683+s.date)) && $('.token em').textContent.includes(D.names[s.target-1]),'gift destination');
      if(s.packed)check($('.token em').textContent.includes(ledger.cargo?'On the way':'Packed'),'packed gift');
     }else check(!$('.token'),'premature coda');
     check(answers(z).map(a=>a[2]).every((a,n)=>a===row[2*n+1]),'answer dates');
     showRecall(z);check(!$('#content [data-go="revisit"]'),'campaign revisit');close();
   }
   check(ledger.choices===count,'choice tally '+example.id);
   check(ledger.when===example.when,'date '+example.id);
   check(ledger.inExile===example.inExile,'exile '+example.id);
   check(ledger.hardships.map(Number).join('')===example.hardships,'hardships '+example.id);
   result.locations+=57;
   result.savedAnswers+=count;
   changeView('voices');
   const marked=$('.streetScenes .actual');
   check(!!marked && marked.querySelector('p').textContent===D.voices[selectedDistrict][2+(+example.hardships[selectedDistrict])],'matching district');
   click('[data-go="leave"]');
   check(!ledger && JSON.stringify(drafts)===prior,'draft changed');
   result.imports++;
 }
 parent.document.title='read';if(spec.examples.length){
   const a=bytes(spec.examples[0].save);
   const file=new File([a],'campaign.sav');
   const picker=new DataTransfer();picker.items.add(file);
   $('#file').files=picker.files;
   Object.defineProperty($('#file').files[0],'arrayBuffer',{value:async()=>a.buffer});
   $('#file').dispatchEvent(new Event('change',{bubbles:true}));
   for(let i=0;i<100 && !ledger;i++)await Promise.resolve();
   result.picker=!!ledger;check(result.picker,'file picker');
   const original=JSON.stringify(ledger);
   const checkInvalid=async data=>{
     await importFile(mock(data));
     check($('#dialog').open,'bad file accepted '+result.invalid);
     check(JSON.stringify(ledger)===original && JSON.stringify(drafts)===prior,'data changed on refusal');
     close();result.invalid++;
   };
   const rebind=v=>{
    let sum=721;for(let n=16;n<v.length;n++)sum=(Math.imul(sum,31)+v[n])>>>0;
    new DataView(v.buffer).setUint32(8,sum,true);return v;
   };
   await checkInvalid(a.slice(0,57200));
   for(const off of [0,8,52770]){
     const q=a.slice();q[off]^=1;await checkInvalid(q);
   }
   for(const [off,val] of [[16,201],[17,15],[3984,15],[48668,0],[48668+11,10],[48668+33,21],[52768,4],[52768+96,13],[52768+97,203],[52768+49,250],[52768+51,1]]){
      const q=a.slice();q[off]=val;await checkInvalid(rebind(q));
   }
   const paid=spec.examples.find(e=>e.stories.some(t=>t[4]));
   if(paid){
     const q=bytes(paid.save),z=paid.stories.findIndex(t=>t[4]);
     for(const [off,val] of [[4,0],[5,0],[6,7],[7,0],[7,4],[7,[0,3,3,1][q[52768+8*z+7]]]]){
       const bad=q.slice();bad[52768+8*z+off]=val;await checkInvalid(rebind(bad));
     }
   }
 }
 const annotated=spec.examples.find(t=>t.stories.some(s=>s[4]))||spec.examples[0];
 const all=Array.from({length:12},()=>({first:1,second:2,stage:4}));
 for(const w of spec.widths){
   parent.document.title='width '+w;frameElement.style.width=w+'px';
   check(document.documentElement.clientWidth===w,'testing wrong width');
   reset();
   for(let i=0;i<12;i++){goStation(i);layout(w+'/entry/'+i)}
   for(const i of [0,3,7,10]){
     goStation(i);choose(i===3?2:1);layout(w+'/reply/'+i);
     choose(2);layout(w+'/gift/'+i);
   }
   changeView('keeps');layout(w+'/rack');
   drafts=all;render();layout(w+'/all');
   changeView('voices');layout(w+'/streets');
   if(annotated){
     await importFile(mock(bytes(annotated.save)));
     layout(w+'/read');
     for(let i=0;i<12;i++)if(ledger.stories[i].first){goStation(i);layout(w+'/ledger/'+i)}
     changeView('voices');layout(w+'/imported street');
     click('[data-go="leave"]');
   }
   if(errors.length>45)break;
 }
 result.errors=errors.slice(0,50);
 return result;
}
