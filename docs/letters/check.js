/* Test only. Runs in a scratch copy of the offline reader. */
async function checkReader(fixtures,widths,extra){
 const out={errors:[],viewportWidths:[],branches:0,completions:[],imports:0,invalid:0,picker:false,legacy:false,extra:0,stations:0,screens:0};
 const bad=(t,name)=>{if(!t&&!out.errors.includes(name))out.errors.push(name);};
 const el=s=>{const a=$(s);if(!a)throw Error('Missing '+s);return a};
 const hit=s=>el(s).click(), action=s=>hit('[data-act="'+s+'"]');
 const decode=s=>Uint8Array.from(atob(s),x=>x.charCodeAt(0));
 const eq=(a,b)=>a.length===b.length&&a.every((n,i)=>n===b[i]);
 const rect=e=>e.getBoundingClientRect();
 const overlaps=(a,b)=>{let x=rect(a),y=rect(b);return x.right>y.left+1&&y.right>x.left+1&&x.bottom>y.top+1&&y.bottom>x.top+1};
 function bounds(name){
  const doc=document.documentElement;
  bad(doc.scrollWidth<=doc.clientWidth+1,innerWidth+'px spills '+name+' '+doc.scrollWidth);
  bad($('#letter').scrollWidth<=$('#letter').clientWidth+1,innerWidth+'px paper spill '+name);
  if($('.postage')){
    const z=document.createRange();z.selectNodeContents(el('.paperTop h3'));
    bad(!overlaps(z,$('.postage')),innerWidth+'px postage vs town '+name);
    z.selectNodeContents(el('.bodyText p'));
    bad(!overlaps(z,$('.postage')),innerWidth+'px postage vs letter '+name);
  }
  out.screens++;
 }
 try {
  await document.fonts.ready;
  const style=document.createElement('style');
  style.textContent='*,*::before,*::after{animation:none!important;transition:none!important}';
  document.head.appendChild(style);
  const durations=['all sealed','all sold','blue coat','hour','pepper','broker','census'];
  const sells=[()=>false,()=>true,i=>i===7,i=>i===0,i=>i===0||i===2,i=>i!==0,i=>[0,2,11].includes(i)];
  for(let p=0;p<sells.length;p++){
   for(let i=0;i<24;i++){
    bad(state.active===i,'Order at '+i);
    if(i<12)bad(el('[data-id="'+(i+12)+'"]').disabled,'premature second '+i);
    bad(!$('.outcome'),'outcome leaked at '+i);
    const k=sells[p](i)?2:1;
    action(k===1?'deliver':'sell');
    bad(el('.outcome p').textContent===D.tab[i%12][(i>11?7:4)+k],'wrong outcome '+i);
    bad(done()===i+1&&state.answers[i]===k,'choice not recorded '+i);
    choose(3-k);bad(state.answers[i]===k,'choice mutable '+i);
    if(p<2)out.branches++;
    action('next');
   }
   bad(state.finale&&done()===24,'missing finale '+durations[p]);
   out.completions.push(el('.last h3').textContent);
   action('restart');action('confirm');
   bad(done()===0&&!state.finale,'restart did not clear '+p);
  }
  bad(new Set(out.completions).size===7,'duplicate ending');
  action('route');
  for(let i=0;i<12;i++){
   hit('[data-place="'+i+'"]');bad(el('#station h3').textContent===D.names[i],'map station '+i);out.stations++;
  }
  hit('#station [data-id="11"]');
  bad(state.active===11&&!dlg.open,'station navigation failed');
  action('gallery');
  const seen=new Set();
  for(let v=0;v<4;v++){seen.add(view);action('nextPlate');}
  out.plates=seen.size;
  bad(out.plates===4,'gallery not complete');
  action('prevPlate');action('close');
  action('about');bad(el('pre').textContent.includes('SIL OPEN FONT LICENSE'),'font license missing');action('close');
  if(fixtures.length){
   function reject(bytes,reason){
    try{parseLedger(bytes);out.errors.push('accepted '+reason)}catch{out.invalid++;}
   }
   reject(decode(fixtures[0]).slice(0,57344),'inactive');
   for(const record of fixtures.slice(1)){
    const arr=decode(record),ledger=arr.slice(0,57344);
    const z=parseLedger(ledger);
    const seen=arr.slice(57344,57368),times=arr.slice(57368,57392),lords=arr.slice(57392);
    bad(eq(z.answers,seen),'native branch mismatch year '+ledger[16]);
    bad(eq(z.imprints,Array.from(times,(n,i)=>n?n+683:seen[i]?-1:0)),'native date mismatch year '+ledger[16]);
    bad(eq(z.ledger.lords,Array.from(lords,n=>D.courts[n])),'native owner mismatch year '+ledger[16]);
    out.imports++;
   }
   const valid=decode(fixtures[fixtures.length-1]).slice(0,57344);
   const corrupt=(idx,n)=>{let a=valid.slice();a[idx]=n;let fold=721;for(let i=16;i<a.length;i++)fold=(Math.imul(fold,31)+a[i])>>>0;new DataView(a.buffer).setUint32(8,fold,true);return a;};
   reject(valid.slice(0,-1),'truncated');
   const shifted=valid.slice();shifted[48668+15]^=1;reject(shifted,'checksum');
   reject(corrupt(3984,16),'unknown capital');
   reject(corrupt(48668+32,33),'ring cursor');
   reject(corrupt(48668+52,7),'variants');
   reject(corrupt(48668+210+3,77),'bad station');
   reject(corrupt(48668+205,valid[48668+205]^1),'archive mismatch');
   const old=parseLedger(corrupt(48668+208,0));out.legacy=old.ledger.found===20&&old.ledger.missing===4;bad(out.legacy,'fallback mismatch');
   for(const sample of extra){
     const y=parseLedger(decode(sample));
     bad(y.answers.filter(Boolean).length===y.ledger.found,'extra fixture');
     out.additional??=[];
     out.additional.push({house:y.ledger.house,at:y.ledger.date,matched:y.ledger.found,dated:y.ledger.dated,
       delivered:y.answers.filter(k=>k===1).length,sold:y.answers.filter(k=>k===2).length});
     out.extra++;
   }
   action('ledger');const inp=el('#file');
   const t=new DataTransfer();t.items.add(new File([valid],'Synthetic.sav'));inp.files=t.files;inp.dispatchEvent(new Event('change'));
   for(let i=0;i<75&&!$('[data-act=apply]');i++)await new Promise(k=>setTimeout(k,15));
   action('apply');
   bad(state.ledger.found===24&&state.ledger.dated===20&&state.ledger.missing===0&&done()===24,'older receipts guessed or missing');
   out.picker=state.ledger.found===24&&state.ledger.dated===20;
   action('restart');action('confirm');
  }
  for(let w of widths){
   frameElement.style.width=w+'px';frameElement.style.height=(w<800?844:Math.round(9*w/16))+'px';
   await new Promise(k=>setTimeout(k,12));out.viewportWidths.push(innerWidth);
   bad(innerWidth===w,'viewport '+w+' measured '+innerWidth);
   for(let i=0;i<24;i++){
    openLetter(i,false);
    bounds('letter '+i);
    choose(i%2+1); bounds('outcome '+i);
   }
   end();bounds('ending');state=fresh();openLetter(0,false);
   action('route');const labels=Array.from(document.querySelectorAll('[data-place]'));
   for(let i=0;i<labels.length;i++)for(let j=i+1;j<labels.length;j++)bad(!overlaps(labels[i],labels[j]),'map overlap at '+w+' '+i+','+j);
   bad(dlg.scrollWidth<=dlg.clientWidth+1,'map spills '+w);
   action('close');
  }
 }catch(err){out.errors.push('Unexpected '+err.message);}
 return out;
}
