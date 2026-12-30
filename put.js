// Uso: node put.js <prezzi.txt>  (esportazione db_list as_file della collezione prezzi: id, data {d,s,v})
// Ricalcola il conto finto delle put prudenti dal 23/12/2026 e stampa il documento per registri/metodo-4.
const fs=require('fs'),path=require('path');
const N=x=>{const z=Math.abs(x)/Math.SQRT2,t=1/(1+.3275911*z),e=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-z*z);return x>=0?.5*(1+e):.5*(1-e)};
const bs=(S,K,t,v)=>{if(t<=0||v<=0)return Math.max(K-S,0);const s=v*Math.sqrt(t/365),d=(Math.log(S/K)+s*s/2)/s;return Math.max(0,K*N(s-d)-S*N(-d))};
const TASSO=.039,DIV=.012,iv=(S,K,t,v)=>{const z=Math.max(-3,Math.min(2,Math.log(K/S)/(v*Math.sqrt(t/365))));return v*(.86-.2*z+.02*z*z)};
const prezzo=(S,K,t,v)=>t<=0?Math.max(K-S,0):Math.exp(-TASSO*t/365)*bs(S*Math.exp((TASSO-DIV)*t/365),K,t,iv(S,K,t,v));
const D=s=>{const[y,m,g]=s.split('-').map(Number);return Date.UTC(y,m-1,g)/864e5},iso=n=>new Date(n*864e5).toISOString().slice(0,10);
const scad=da=>{const d=new Date(da*864e5);let b=null;for(let i=0;i<4;i++){const p=Date.UTC(d.getUTCFullYear(),d.getUTCMonth()+i,1)/864e5,w=new Date(p*864e5).getUTCDay(),f=p+(5-w+7)%7+21;if(b===null||Math.abs(f-da-30)<Math.abs(b-da-30))b=f}return b};
const m200=(R,i)=>i<199?null:R.slice(i-199,i+1).reduce((a,q)=>a+q.s,0)/200;
function prova(R,i0,prud,cap){let c=cap,p=null,fine=false,val=cap;const op=[];
 const apri=i=>{const q=R[i],e=scad(q.g),t=e-q.g;if(prud&&!(q.s>m200(R,i)))return{e,K:0,P:0,n:0};const K=Math.round(q.s*(prud?.95:.9521)/5)*5,P=prezzo(q.s,K,t,q.v)*.9,ps=.0274*q.s;return{e,K,P,da:q.g,n:prud?Math.floor(c/K*10)/10:P>=ps?0:Math.floor(Math.min(c*1.3/ps,c/(ps-P)))}};
 for(let i=i0;i<R.length;i++){const q=R[i];if(i>i0)c*=1+(fine?0:TASSO*(q.g-R[i-1].g)/365);val=c;if(fine)continue;if(!p)p=apri(i);const o=p.n?prezzo(q.s,p.K,p.e-q.g,q.v):0;val=c+p.n*(p.P-o);
  if(!prud&&val<=0){op.push({...p,a:q.g,pl:-c});c=val=0;fine=true;p=null}else if(q.g>=p.e){if(p.n)op.push({...p,a:q.g,pl:p.n*(p.P-o)});c=val;p=apri(i)}}
 return{val:Math.max(0,val),op,p,fine}}
const riga=r=>{const[d,s,v]=r.split(',');return[d,{g:D(d),s:+s,v:+v/100}]},M=new Map(fs.readFileSync(path.join(__dirname,'sp500.csv'),'utf8').trim().split('\n').slice(1).map(riga));
if(process.argv[2])for(const l of fs.readFileSync(process.argv[2],'utf8').split('\n').filter(x=>x.trim())){const x=JSON.parse(l).data;if(x&&x.d&&x.s>0&&x.v>0)M.set(x.d,{g:D(x.d),s:+x.s,v:x.v/100})}
const R=[...M.values()].sort((a,b)=>a.g-b.g),i0=R.findIndex(q=>q.g>=D('2026-12-23')),f=x=>x.toLocaleString('it-IT',{minimumFractionDigits:2,maximumFractionDigits:2,useGrouping:'always'}),sg=x=>(x>=0?'+':'-')+f(Math.abs(x)),gg=n=>iso(n).split('-').reverse().slice(0,2).join('/');
const A=prova(R,i0,true,1e4),u=R[R.length-1],di=A.val-1e4,aperta=A.p&&A.p.n;
if(require.main===module)console.log(JSON.stringify({nome:'Metodo 4: opzioni put prudenti',descrizione:"Si incassa un premio in cambio di un rischio: si perde se l'indice S&P 500 scende troppo. Il conto parte con 10.000 dollari finti il 23 dicembre 2026, non usa la leva e vende una put circa il 5% sotto l'indice, solo se l'indice è sopra la sua media a 200 giorni. I premi sono stimati con una formula, non sono prezzi di borsa.",colonne:['Aperta','Put','Risultato','Chiusa'],righe:A.op.slice().reverse().map(o=>`${gg(o.da)}|${o.K}|${sg(o.pl)} $|${gg(o.a)}`),totale:`Il conto vale ${f(A.val)} dollari finti: ${sg(di)} dall'inizio, interessi compresi. ${A.op.length} put chiuse. ${aperta?`Aperta la put ${A.p.K}, scade il ${gg(A.p.e)}.`:'Nessuna put aperta: mancano le condizioni.'}`,...JSON.parse(fs.readFileSync(path.join(__dirname,'put_testi.json'),'utf8')),inAttesa:!aperta,adesso:aperta?`Adesso è aperta la put ${A.p.K}, che scade il ${gg(A.p.e)}. L'indice ha chiuso a ${f(u.s)}.`:`Adesso nessuna put è aperta: mancano le condizioni. L'indice ha chiuso a ${f(u.s)}, la media a 200 giorni è ${f(m200(R,R.length-1))}.`,conti:[{nome:'Valore del conto',partenza:1e4,valuta:'$',punti:R.slice(i0).map((q,k)=>iso(q.g)+'|'+prova(R.slice(0,i0+k+1),i0,true,1e4).val.toFixed(2))}],aggiornato:`chiusura del ${gg(u.g)}/${iso(u.g).slice(0,4)}`},null,1));
module.exports={prova,R,i0};
