// Controllo di redazione: segnala dove un articolo non rispetta le regole. Uso: node controlla.js <articoli.txt> [id...]
const fs=require('fs'),[,,F,...ids]=process.argv;
const L=fs.readFileSync(F,'utf8').split('\n').filter(r=>r.trim()).map(r=>JSON.parse(r)).filter(d=>d.id&&d.data).map(d=>({...d.data,id:d.id})),tutti=new Set(L.map(a=>a.id));
const puro=s=>String(s).replace(/\*\*/g,'').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1'),w=s=>s.split(/\s+/).filter(Boolean).length;
let n=0;for(const a of L){if(ids.length&&!ids.includes(a.id))continue;const c=a.corpo||[],t=c.filter(p=>!p.startsWith('## ')),h=c.filter(p=>p.startsWith('## ')),tx=t.join('\n'),E=[];
 const no=(x,m)=>x&&E.push(m);
 no(a.titolo.length>88,'titolo lungo ('+a.titolo.length+')');no(a.titolo.length<35,'titolo corto');
 no(a.sommario.length<70||a.sommario.length>165,'sommario tra 70 e 165 caratteri ('+a.sommario.length+')');
 no(c[0]?.startsWith('## '),'manca l\'attacco');no(w(t[0]||'')>70,'attacco lungo');no(h.length<2,'servono almeno 2 sottotitoli');no(h.some(x=>x.length>63),'sottotitolo lungo');
 no(t.some(p=>w(puro(p))>95),'paragrafo troppo lungo');no(w(puro(tx))<180,'articolo corto ('+w(puro(tx))+' parole)');
 const b=(tx.match(/\*\*.+?\*\*/g)||[]).length;no(b<2||b>8,'grassetti: '+b+' (da 2 a 8)');
 const k=[...tx.matchAll(/\[[^\]]+\]\(([^)]+)\)/g)].map(m=>m[1]);no(!k.length,'nessun link interno (solo se ce n\'è uno che c\'entra davvero)');for(const x of k)no(!tutti.has(x),'link a un articolo che non esiste: '+x);
 no(/https?:\/\//.test(tx),'link esterno nel testo: va tra le fonti');no(!(a.fonti||[]).length,'nessuna fonte');no((a.fonti||[]).filter(f=>f.u).length==1&&!/calcolo|osservazione/i.test(JSON.stringify(a.fonti)),'una sola fonte: va bene se è quella originale (ente, legge, classifica ufficiale), altrimenti cercarne una seconda');
 no(/^(lead|corpo|conclusione|chiusura|introduzione)\b/im.test(tx+'\n'+h.map(x=>x.slice(3)).join('\n')),'etichetta scritta nel testo');
 no(/\b(clamoroso|incredibile|bomba di mercato|pazzesco|shock)\b/i.test(a.titolo+a.sommario),'parola gonfiata');
 if(E.length){n++;console.log('DA SISTEMARE '+a.id+': '+E.join('; '))}}
console.log(n?n+' articoli con avvisi':'Regole rispettate');
