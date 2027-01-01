// Uso: node pubblica.js <cartella del ramo main> <articoli.txt> <diario.txt> <registri.txt> <pagine.txt>
// I .txt sono le esportazioni db_list (as_file) della redazione. Scrive le pagine nel ramo main e le controlla.
const fs=require('fs'),path=require('path'),G=require('./genera.js'),BASE='https://sersoll.github.io/melting-post/';
const [,,S,...F]=process.argv,stop=m=>{console.error('NON PUBBLICARE: '+m);process.exit(1)};
if(!S||F.length!=4||!fs.existsSync(S+'/index.html'))stop('argomenti o cartella sbagliati');
const J=p=>JSON.parse(fs.readFileSync(path.join(__dirname,p))),leggi=f=>fs.readFileSync(f,'utf8').split('\n').filter(r=>r.trim()).map(r=>{try{return JSON.parse(r)}catch{stop('riga illeggibile in '+f)}}).filter(d=>d.id&&d.data).map(d=>({...d.data,id:d.id}));
const [tutti,diario,registri,pagine]=F.map(leggi),L=tutti.filter(a=>a.pubblicato===true);
for(const a of L)if(!a.titolo||!a.sommario||!Array.isArray(a.corpo)||!/^\d{4}-\d\d-\d\d$/.test(a.data||'')||!/^[a-z0-9-]+$/.test(a.id))stop('articolo incompleto '+a.id);
const prima=fs.readdirSync(S+'/articoli').length,vecchi=J('archivio.json');
if(L.length+vecchi.length<prima-1)stop(`gli articoli scenderebbero da ${prima} a ${L.length+vecchi.length}`);
if(!diario.length||!registri.length)stop('diario o registri vuoti');
for(const a of L)for(const v of[a.video,...(a.altri||[])])if(v&&!fs.existsSync(S+'/video/'+v)){console.error('video mancante, tolto: '+v);if(a.video==v)delete a.video;else a.altri=a.altri.filter(x=>x!=v)}
// Immagini di condivisione: una per articolo. Se Python o Pillow mancano il sito esce lo stesso con quelle che ci sono.
const EN=require('./en.js');EN.pagine(S,BASE);
const el=JSON.stringify([...L,...vecchi].map(a=>{const[c,k]=G.temi[a.tema]||['#2b1bd6','#fff'];return{id:a.id,titolo:a.titolo,tema:a.tema,c,k}}).concat(EN.elenco.map(a=>({id:'en-'+a.id,titolo:a.t,tema:a.tema,c:a.c,k:a.k})))),ant=()=>require('child_process').spawnSync('python3',[path.join(__dirname,'anteprime.py'),S],{input:el,encoding:'utf8'});
let q=ant();if(q.status&&/No module named 'PIL'/.test(q.stderr)){require('child_process').spawnSync('pip',['install','-q','--break-system-packages','pillow']);q=ant()}console.log(q.status?'Anteprime non create: '+(q.stderr||q.error||'').toString().trim().split('\n').pop():q.stdout.trim());
const AN=S+'/img/a',anteprime=fs.existsSync(AN)?fs.readdirSync(AN).filter(x=>x.endsWith('.jpg')).map(x=>x.slice(0,-4)):[];
const O=G(L,vecchi,J('pagine.json'),{anteprime,diario,registri,libro:pagine.find(x=>x.tipo=='libro')||null,base:BASE,lavoro:fs.existsSync(S+'/lavoro/index.html'),gioco:fs.existsSync(S+'/gioco/index.html'),scouting:fs.existsSync(S+'/scouting/index.html')?['',...fs.readdirSync(S+'/scouting').filter(x=>!x.includes('.')).map(x=>x+'/')]:null});
for(const p in O){fs.mkdirSync(path.dirname(path.join(S,p)),{recursive:true});fs.writeFileSync(path.join(S,p),O[p])}
EN.dopo(S,BASE);
// Le pagine scouting e lavoro non passano da genera.js: qui si aggiunge il contatore se manca.
(function giro(d){for(const x of fs.readdirSync(d,{withFileTypes:true})){const f=path.join(d,x.name);if(x.isDirectory())giro(f);else if(x.name.endsWith('.html')){const h=fs.readFileSync(f,'utf8');if(!/(cerca|visite)\.js/.test(h)&&h.includes('</body>'))fs.writeFileSync(f,h.replace('</body>','<script src="'+path.relative(path.dirname(f),path.join(S,'visite.js')).split(path.sep).join('/')+'" defer></script></body>'))}}})(path.join(S,'scouting'));
// Gioco e lavoro hanno un loro script: qui ricevono la testata aggiornata, con il pulsante Menu sul telefono.
const TES=O['archivio/index.html'],hd=TES.match(/<header>.*<\/header>/s)[0].replace(' aria-current="page"',''),JSC="<script>document.documentElement.className='js'</script>";
for(const k of['gioco','lavoro']){const f=path.join(S,k,'index.html');if(!fs.existsSync(f))continue;let h=fs.readFileSync(f,'utf8');h=h.replace(/<header>.*?<\/header>/s,()=>hd.replace(`href="../${k}/index.html"`,`href="../${k}/index.html" aria-current="page"`));if(!h.includes(JSC))h=h.replace('</head>',()=>JSC+'</head>');fs.writeFileSync(f,h)}
const rotti=[];for(const p in O)if(p.endsWith('.html'))for(const m of O[p].matchAll(/(?:href|src|poster)="([^"#]+)"/g))if(!/^[a-z]+:/i.test(m[1])&&!fs.existsSync(path.join(S,path.dirname(p),m[1])))rotti.push(p+' -> '+m[1]);
if(rotti.length)stop('link rotti: '+rotti.slice(0,5).join(', '));
console.log(`OK: ${L.length} articoli nuovi, ${vecchi.length} d'archivio, ${tutti.length-L.length} bozze escluse, ${diario.length} giorni di diario`);
