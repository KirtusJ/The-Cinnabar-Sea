/* Original relief plates, cut from paths. Nothing is fetched at runtime. */
const emblems=[
  // The unnumbered bench
  "M10 25h44v5H10zM15 30h5v13h-5zM44 30h5v13h-5zM7 46h50M23 14h18v11H23zM23 14l9 7 9-7M25 37h14m-7-3v9",
  // The roan
  "M16 45Q28 39 24 29L10 32 8 25 21 13 19 6 28 11 34 6 34 13Q55 20 54 42M15 21q5 0 7 8m2-12h3m6-1q10 11 3 28m6-26 8 4m-4 2 8 6m-7 0 9 8M11 46h44",
  // The seventh whistle
  "M8 13h48M12 17v19m6-19v14m6-14v17m16-17v17m6-17v14m6-14v19M29 12V7h6v5m0 4v5l5 16-8 9-8-9 5-16v-5m-1 18h8m-9 3h10",
  // Pearl diver
  "M32 45Q13 34 7 21L15 15 22 11 32 9 42 11 49 15 57 21Q51 34 32 45ZM32 22V10m-5 13-5-11m15 11 5-11M22 27 15 16m27 11 7-11m-28 16L8 22m35 10 13-10M32 24a7 7 0 1 0 .01 0M10 45h44",
  // Mother's comb
  "M7 27Q32 1 57 27v4H7ZM12 31v11m5-11v9m5-9v11m5-11v9m5-9v11m5-11v9m5-9v11m5-11v9m5-9v11M20 23h24M26 20l6 3 6-3M32 9V5",
  // Spoon House
  "M18 8Q6 16 19 25L44 44l5-4L24 21Q30 10 18 8Zm-2 5q-4 3 1 7m18 3L49 8M12 45l14-14m12-6L51 9M15 46l14-12M8 8l49 38",
  // One Mat Alley
  "M13 13Q32 7 51 13v28q-19 6-38 0ZM13 18q19-5 38 0M13 36q19 5 38 0M13 19l7 18 8-21 9 22 7-21 7 18M5 22l22-13m-2-2 5 5M59 22 37 9m2-2-5 5",
  // Wedding pot
  "M11 26h42L45 43H19ZM6 22h52m-41-2q15-12 30 0m-17-7v-3h4v3M23 13Q19 9 23 5m19 9q-5-4-2-9m-8 23 5 5-5 5-5-5ZM16 46h32",
  // The regent's second key
  "M8 36 29 15a10 10 0 1 1 7 7L15 43Zm29-25a4 4 0 1 0 1 0M19 39l5 5 4-4-4-5m4-4 4 5 5-5-5-5M8 48h48",
  // Mulberry
  "M22 9h20v5H22zM22 41h20v5H22zM25 15v26m14-26v26M25 24l14-6m-14 12 14-6m-14 12 14-6M25 36Q17 45 8 32q-4-8 8-7c-8-9-2-17 6-16M42 9c8-1 14 7 6 16Q60 24 56 32Q47 45 39 36",
  // A little island
  "M5 37q15-14 31-9t23 9M18 30Q23 18 25 11M14 20l11-10 9 11M10 25l15-10 10 11M40 10a6 6 0 1 0 .1 0M6 40q6-4 13 0t13 0 13 0 13 0M6 45q6-4 13 0t13 0 13 0 13 0",
  // The brass pan
  "M32 8v36M14 46h36M24 44l8-9 8 9M6 17l26-5 26 5M15 15 6 34h18ZM49 15l-9 19h18ZM6 34q9 11 18 0m16 0q9 11 18 0M28 9l4-4 4 4"
];
function printMark(i,kind=0) {
 const hue=kind===2?'#9d352c':kind===1?'#295a52':['#a73729','#285658','#703f38','#4d5d40'][i%4];
 let hatching='',sun='';
 for(let x=-35;x<74;x+=3) hatching+='<path d="M'+x+' 47l36-42"/>';
 for(let a=0;a<40;a++) sun+='<path transform="rotate('+a*9+' 32 27)" d="M32 5V1"/>';
 return '<svg class="printMark" aria-hidden="true" style="color:'+hue+'" viewBox="0 0 78 93" fill="none" stroke="currentColor"><rect x="3" y="3" width="72" height="87" stroke-width="1.6"/><rect x="6" y="6" width="66" height="81" stroke-width=".7"/><svg x="7" y="9" width="64" height="51" viewBox="0 0 64 51"><circle cx="32" cy="27" r="22" fill="currentColor" fill-opacity=".12"/><g stroke-width=".65" opacity=".28">'+hatching+sun+'</g><path d="'+emblems[i]+'" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round"/></svg><path d="M6 63h66m-66 3h66" stroke-width=".9"/><text x="39" y="81" fill="currentColor" stroke="none" text-anchor="middle" font-size="14" font-family="Cinzel" font-weight="700">Nº '+pad(i+1)+'</text></svg>';
}
function cancellation(i,phase){
 const rings=[26,28,40,42].map(r=>'<circle cx="61" cy="52" r="'+r+'"/>').join('');
 const waves=Array.from({length:5},(_,j)=>'<path d="M5 '+(34+9*j)+'q14 6 21 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0"/>').join('');
 return '<svg viewBox="0 0 170 105" class="cancel" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.25"><g opacity=".42">'+waves+'</g>'+rings+'<g fill="currentColor" stroke="none" font-weight="bold" text-anchor="middle" font-family="Cinzel"><text x="61" y="51" font-size="13">POST</text><text x="61" y="66" font-size="12">'+pad(i+1)+' / '+(phase?'II':'I')+'</text></g><path stroke-width="5" stroke-dasharray="1.5 3.7" d="M61 18a34 34 0 1 1-.01 0"/></svg>';
}
function landscape(i){
 // Five engraved distances. Repeated visits to a particular station use the same plate.
 let seed=911+43*i;
 const roll=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const n=(a,b)=>Math.round(a+(b-a)*roll());
 let out='<svg class="landscape" viewBox="0 0 640 139" preserveAspectRatio="none" aria-hidden="true" fill="currentColor"><circle cx="'+n(320,510)+'" cy="54" r="26" fill="#b33f2c" opacity=".7"/>';
 function ridge(base,range,opacity,ink){
   let line='M0 130L',scratch='',h=n(3,8);
   for(let x=0;x<=640;x+=2) {
    const y=base-Math.round(range*Math.max(Math.abs(Math.sin(x/57+h))**7,.8*Math.abs(Math.cos(x/97+h*2))**9)+3*Math.sin(x/6)+n(-3,3));
    line+=x+' '+y+' ';
    if(ink && x%4===0) scratch+='M'+x+' '+(y+3)+'l-14 '+n(10,29);
   }
   out+='<path d="'+line+'L640 130Z" opacity="'+opacity+'"/>';
   if(ink) out+='<path d="'+scratch+'" stroke="#f9edae" stroke-width=".6" opacity=".65"/>';
 }
 ridge(96,69,.19,false);ridge(103,52,.22,true);ridge(119,45,.24,true);
 for(let b=0;b<25;b++) out+='<path stroke="#faf2cf" stroke-width="2" opacity=".4" d="M'+n(0,540)+' '+n(48,114)+'h'+n(12,120)+'"/>';
 function house(x,y,size,floors){
   let t='<g transform="translate('+x+' '+y+') scale('+size+')" opacity=".93">';
   for(let k=0;k<floors;k++){
    t+='<g transform="translate(0 '+(-k*16)+') scale('+(1-k*.11)+' 1)"><rect x="-15" y="-13" width="30" height="14"/><path d="M-25-17Q-17-13 0-28Q17-13 25-17L20-12H-20Z" stroke="#efd999" stroke-width=".8"/><path stroke="#f0d298" stroke-width="1.2" d="M-11-9v7m4 0v-7m5 0v7m4-7v7m5 0v-7m4 0v7"/><path stroke="currentColor" d="M0-28v-5"/></g>';
   }
   out+=t+'</g>';
 }
 for(let q=0;q<32;q++) house(n(0,640),n(109,129),n(5,9)/10,n(1,2));
 out+='<path d="M0 123h640v16H0Z" opacity=".7"/>';
 const hi=n(7,57);
 out+='<g transform="translate('+hi+' 5)"><path d="M170 123q145-91 292 0h-100q-47-56-96 0Z"/><path d="M170 117q145-91 292 0" stroke-width="2" stroke="currentColor" fill="none"/>';
 for(let j=0;j<=20;j++)out+='<path stroke="currentColor" stroke-width="2" d="M'+(170+j*14.6)+' '+(117-182*(j/20)*(1-j/20))+'v8"/>';
 out+='</g>';
 house(115,130,1.15,i%3+2);house(551,128,1.15,i%2+3);
 for(let j=0;j<90;j++)out+='<path d="M'+n(0,636)+' '+n(121,138)+'h'+n(8,42)+'" stroke="#f6e2b1" stroke-width=".7"/>';
 for(let j=0;j<7;j++)out+='<path d="M'+n(132,336)+' '+n(37,70)+'q5-2 8 2 3-4 9-4l-9 8Z"/>';
 return out+'</svg>';
}
function engraveMap(){
 let hills='',rivers='',compass='';
 for(let j=0;j<4;j++){
  const x=196+j*18,y=53-j%3*9;
  hills+='<g transform="translate('+x+' '+y+')"><path d="M-26 18Q-10 11 0-17Q17 12 30 18M-13 7 0-17 2 2 6-2 13 7"/>';
  for(let n=0;n<8;n++)hills+='<path d="M'+(-n*1.7)+' '+(n*3-5)+'l-9 8"/>';
  hills+='</g>';
 }
 for(let j=0;j<9;j++){
  rivers+='<path d="M50 '+(287+9*j)+'q18-5 40 0t36 0 34 2 42 4M425 '+(285+6*j)+'q14-4 28-1t38-5 40 2 33-5"/>';
 }
 for(let j=0;j<24;j++)compass+='<path transform="rotate('+(j*15)+')" d="M0-35v'+(j%3?3:8)+'"/>';
 return '<g fill="none" stroke="#a5ba90" opacity=".42" stroke-width=".86">'+hills+rivers+
 '<g transform="translate(609 61)" stroke="#efcf77" opacity=".93">'+compass+'<circle r="35"/><circle r="27"/><path d="M0-28 6-6 27 0 6 6 0 28-6 6-27 0-6-6Z"/><path fill="#efcf77" d="M0-28V0L-6-6ZM27 0H0L6-6ZM0 28V0L6 6ZM-27 0H0L-6 6Z"/></g>'+
 '<g transform="translate(413 290)"><path d="M-19-3Q0 5 31-3L25 4H-13ZM0-7V-36L-15-8Z"/><path fill="#d0c774" d="M5-29Q17-18 15-9L5-7Z"/></g></g>';
}
