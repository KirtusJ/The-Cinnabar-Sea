// Extract only household decisions, receipts and the district scene selectors.
// Full game validation and all file writes remain the responsibility of the game.
function readLedger(buf){
 const v=new Uint8Array(buf);
 if(v.length!==57344 || String.fromCharCode(...v.subarray(0,8))!=='SEA684.G'){
   throw Error('Choose a 57,344-byte SEA684.G campaign from The Empire Below.');
 }
 let total=721;
 for(let i=16;i<v.length;i++) total=(Math.imul(total,31)+v[i])>>>0;
 if(total!==new DataView(v.buffer,v.byteOffset,v.byteLength).getUint32(8,true))throw Error('This file failed its game checksum. Try another copy.');
 const y=v[16],us=v[17],b=v.subarray(48668,49148),h=v.subarray(52768,53248);
 function requireRecord(ok,kind='postal'){
   if(!ok)throw Error('This campaign has an inconsistent '+kind+' record. Open another copy.');
 }
 if(!b[0])throw Error('The night post has yet to open in this campaign. Commission it in the game first.');
 requireRecord(y<=200 && us<15 && b[0]<=y+1 && b[0]<=200 && b[208]===1 && !b[209] && b[25]<16 && !b[26] && !b[37]);
 const owners=Array.from(v.subarray(3984,4041));
 requireRecord(owners.every(k=>k<15) && v[19]<=100,'district');
 const hardships=D.voices.map((r,p)=>{
    const owner=owners[p],peace=v[2064+128*owner+3],occupier=v[32768+10892+p],sacked=v[32768+10952+p],harm=b[40+D.depots[p]];
    requireRecord(peace<=100 && occupier<=15 && harm<=9,'district');
    return !!(sacked>y || occupier || peace<45 || harm>=5);
 });
 const n=b[13]+b[20];
 requireRecord(n+b[0]<=y+1 && b[13]===b.slice(14,20).reduce((s,d)=>s+d,0) && b[32]===n%20 && b[33]===Math.min(20,n));
 requireRecord(b[1]<12 && b[2]<12 && b[3]<=6 && b[4]<=1 && b[5]<8 && b[12]<12 && b[10]<=30 && b[11]<10 && b[38]+b[39]<=8);
 requireRecord(b[3]?y<200 && b[1]!==b[2] && (b[5]>0||b[1]===b[12]) && b[38]+b[39]<=b[5]:!(b[5]||b[4]||b[12]));
 requireRecord(!(b[3]===5&&!b[76+b[2]]) && !(b[3]===2&&b[52+b[2]]>=2));
 const filed=(z,i)=>i>=b[52+z]?0:1+((b[205+((2*z+i)>>3)]>>((2*z+i)%8))&1);
 let sold=0,letters=0;
 for(let z=0;z<12;z++){
   requireRecord(b[52+z]<=2 && b[64+z]<=9 && b[76+z]<=9);
   for(let i=0;i<2;i++){
     const t=2*z+i,k=filed(z,i);
     if(!k)requireRecord(!(b[205+(t>>3)]&(1<<(t%8))));
     if(k)letters++;
     if(k===2)sold++;
   }
 }
 requireRecord(letters<=b[14]+b[15] && sold===b[15]);
 let last=y+1;
 const receipts=[];
 for(let j=0;j<b[33];j++){
   const o=210+12*((b[32]+19-j)%20);
   const r=b.slice(o,o+12);
   requireRecord(r[0]<last && r[0]>=b[0] && r[1]>=1 && r[1]<=6 && r[2]<12 && r[3]<12 && r[2]!==r[3] && r[4]<15 && r[5]<=2);
   requireRecord(r[6]<=[0,5,18,38,11,2,24][r[1]] && r[7]<=2 && r[8]>0 && r[8]<=8 && r[9]<10 && r[10]+r[11]<=r[8]);
   requireRecord(!(r[5]&&(r[6]||r[7])) && (!r[7] || filed(r[3],r[7]-1)===r[1]));
   last=r[0];receipts.push(r);
 }
 const valid=ok=>requireRecord(ok,'household');
 valid(h[96]<=12 && (h[97] || !h.subarray(0,98).some(Boolean)));
 const chosen=new Set(),paid=new Set(),used=new Array(7).fill(0);
 const stories=[];
 for(let z=0;z<12;z++){
   const u=Array.from(h.slice(8*z,8*z+8));
   for(let i=0;i<=2;i+=2){
     const d=u[i+1];
     valid(u[i]<=2 && !!u[i]===!!d);
     if(d){
       valid(d<=200 && d>=b[0] && d<=y+1 && !chosen.has(d));
       if(i)valid(u[1] && d>=u[1]+2);
       chosen.add(d);
     }
   }
   const [first,winter,second,returned,target,date,cargo,outcome]=u,packed=h[96]===z+1;
   if(packed)valid(!target && returned && y-b[5]>=returned+2);
   if(!target)valid(!date && !cargo && !outcome);
   else{
     valid(returned && target<=12 && date<=y && date>=returned+3 && !paid.has(date));
     valid(cargo>0 && cargo<=6 && outcome>0 && outcome<=3 && (outcome===3)===(cargo===2 || cargo===3));
     const older=receipts.length===20 && date<receipts[19][0];
     valid(older || receipts.some(r=>r[0]===date && r[1]===cargo && r[3]===target-1 && !r[5] && r[0]-r[8]>=returned+2));
     valid(++used[cargo]<=b[13+cargo]);
     paid.add(date);
   }
   const stage=!first?0:!second?(y>=winter+1?2:1):(y>=returned+2 || y===200?4:3);
   stories.push({first,winter,second,returned,target,date,cargo,outcome,packed,stage});
 }
 valid(Math.max(0,...chosen)===h[97]);
 return {
   year:y,house:D.courts[us],seat:owners.filter(o=>o===us).length===1?D.voices[owners.indexOf(us)][1]:"",inExile:!owners.includes(us),owners,hardships,stories,
   where:b[1],destination:b[2],cargo:b[3],inBag:h[96]-1,
   choices:chosen.size,delivered:paid.size,finished:stories.filter(s=>s.stage===4).length,
   when:y===200?'Winter 883':'Year '+(684+y)
 };
}
