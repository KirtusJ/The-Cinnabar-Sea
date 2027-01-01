(async()=>{
 const fixtures=/*specimens*/;
 const report={complete:false,errors:[],fixtures:0,rendered:0,projections:0,legal:0,rounds:0,examples:0,endings:[],districts:0,dispatches:0,continuations:0};
 const check=(ok,message)=>{if(!ok&&report.errors.length<10)report.errors.push(message)};
 const keyboard=key=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key,bubbles:true}));
 try{
  check(voyage&&index===0&&current(),'Missing example');
  report.examples=voyage.turns.length;
  keyboard('ArrowRight');check(index===1,'Right key');keyboard('ArrowLeft');check(index===0,'Left key');
  $('auto').click();check(playTimer,'Playback start');keyboard('Escape');check(!playTimer,'Playback stop');
  check(showThrough(current()).length===1,'Spoiler setting');
  $('hide').click();check(showThrough(current()).length===voyage.turns.filter(e=>e.w===0).length,'Spoiler toggle');
  for(let i=0;i<57;i++){
   const [x,y]=S[i],piece=$('territory').children[i],shore=$('land'+D.cells[i][0]);
   check(shore.isPointInFill(new DOMPoint(x,y))&&piece.isPointInFill(new DOMPoint(x,y)),'Point outside '+P[i]+' #'+i);
   piece.dispatchEvent(new MouseEvent('click',{bubbles:true}));
   check(selected===i&&+$('district').value===i,'District '+i);
   report.districts++;
  }
  $('lens').click();check($('mapport').scrollWidth>$('mapport').clientWidth,'Map zoom');$('lens').click();check(!$('mapport').classList.contains('enlarged'),'Map fit');
  for(let i=0;i<15;i++){
    $('roster').children[i].click();
    check(portrait===i&&$('portrait').innerText.includes(toText(31+i)[1]),'Dispatch '+i);
    report.dispatches++;
  }
  if(D.opening){$('training').click();check(current().now&&!current().order&&!$('plan').hidden,'Opening state');check(!$('reveal').open,'Hide outcomes');$('reveal').open=true;if(trial()){
  $('flag').value=12;drawPlan();
  check($('options').textContent.includes('Suy gains the crown.')&&$('options').textContent.includes('11 new tributaries.')&&$('options').textContent.includes('Hei returns.'),'Challenge forecast');
  for(const key of Object.keys(D.continuations)){
    const k=Math.floor(+key/16),j=+key%16;
    $('flag').value=j;drawPlan();
    $('options').querySelector('[data-ending="'+k+'"]').click();
    check(!current().now&&current().order===k&&current().flag===j&&voyage.seals[0].result===(k||4),'Branch '+key+' mismatched');
    check(!$('branchBack').hidden&&$('plan').hidden,'Branch controls');
    if(k===1&&(j===12||j===13))check(voyage.s[3984]===j&&voyage.s[19]===(j===12?59:50),'Crown '+j);
    if(k===0)check(voyage.s[3984]===12&&voyage.s[19]===21,'Watch');
    if(k===2)check(voyage.seals[0].shift===6&&voyage.seals[0].returned===5,'Lanterns');
    if(k===3)check(voyage.seals[0].shift===11,'Salt');
    report.continuations++;
    if(!report.endings.includes(voyage.seals[0].result))report.endings.push(voyage.seals[0].result);
    $('compare').click();
    check(+$('flag').value===j&&trial()&&$('reveal').open,'Compare branch '+key);
  }
 }$('restore').click()}
  if(options.length>1){$('nextPrint').click();check(displayed===options[1],'Gallery forward');$('prevPrint').click();check(displayed===0,'Gallery backward')}
  for(const [name,b64,rows] of fixtures){
    const src=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
    const v=readVoyage(src);
    report.fixtures++;
    install(v,false,name);
    check($('plan').hidden!==Boolean(current()?.now&&!current().order&&v.player<15),name+' planner visibility');
    if(v.turns.length===0)check($('stats').hidden&&$('voyage').hidden,'Quiet ledger');
    for(let i=0;i<v.turns.length;i++){
      go(i);
      const e=current();
      if(!$('before').disabled){$('before').click();check(mapSeason()===e.due-2,'Before '+name)}
      $('after').click();check(mapSeason()===(e.now?v.year:e.due),'After '+name);
      check(!/undefined|NaN/.test($('reading').textContent),name+' bell '+e.t);
      report.rendered++;
    }
    for(const x of v.seals)if(x&&!report.endings.includes(x.result))report.endings.push(x.result);
    if(rows.length)report.rounds++;
    for(const row of rows){
      const [j,k]=row;
      const p=forecast(v,k,j);
      const actual=[j,k,...p.price,+p.permitted,p.power,p.vote,+p.held];
      if(p.permitted){actual.push(p.leader,p.rival,p.claim,p.seat,p.result,p.shift,p.returned);report.legal++}
      report.projections++;
      check(String(actual)===String(row),name+' expected '+row+' got '+actual);
    }
    check(src.every((x,j)=>x===v.s[j]),name+' in-memory save changed');
  }
  const good=Uint8Array.from(atob(fixtures[0][1]),c=>c.charCodeAt(0));
  const invalid=[good.slice(0,1234),good.slice(),good.slice()];
  invalid[1][0]++; invalid[2][56343]++;
  for(const bytes of invalid){
    const active=voyage;
    await openFile(new File([bytes],'bad.sav'));
    check(voyage===active&&!$('alert').hidden,'Rejected file should preserve the old chart');
  }
  await openFile(new File([good],'<b>voyage</b>.sav'));
  check($('alert').hidden&&voyage.seed===readVoyage(good).seed&&!$('source').children.length,'Valid input');
  $('restore').click();check(index===0&&voyage.turns.length===report.examples,'Restore');
  const drop=new DataTransfer();
  drop.items.add(new File([good],'inner-sea.sav'));
  const waitForDrop=new Promise((resolve,reject)=>{
   const observer=new MutationObserver(()=>{
     if($('source').textContent==='inner-sea.sav'){
       observer.disconnect();resolve();
     }
   });
   observer.observe($('source'),{childList:true});
   setTimeout(()=>{observer.disconnect();reject(new Error('No drop result'))},5000);
  });
  for(const event of ['dragenter','dragover','drop']){
    window.dispatchEvent(new DragEvent(event,{dataTransfer:drop,bubbles:true,cancelable:true}));
    check($('drop').hidden===(event==='drop'),'Drop state '+event);
  }
  await waitForDrop;
  check($('source').textContent==='inner-sea.sav'&&voyage.seed===readVoyage(good).seed,'Dropped file');
  $('restore').click();
  report.complete=true;
 }catch(e){report.errors.push(e.stack)}
 document.body.replaceChildren();
 const out=document.createElement('pre');out.id='results';out.textContent=JSON.stringify(report);document.body.append(out);
 document.head.replaceChildren();
})();
