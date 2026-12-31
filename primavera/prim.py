# Pagine Primavera del portfolio. Uso: python3 prim.py <cartella sito> <squadre.json>
import json,re,os,html,sys
S=sys.argv[1].rstrip('/')+'/';D=json.load(open(sys.argv[2]));B='https://sersoll.github.io/melting-post/scouting/'
e=lambda t:html.escape(t,quote=False)
P=open(S+'scouting/index.html').read();CSS=re.search(r'<style>(.*?)</style>',P,re.S)[1].replace('../','../../')
extra='''.testo{max-width:68ch}.testo ul{padding-left:20px;margin:0 0 16px}.testo li{margin-bottom:6px}.apre.stretta .w{padding-block:38px;grid-template-columns:minmax(0,1fr)}.apre.stretta p{margin:14px 0 0;max-width:60ch}
.ind{display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:20px 56px;align-items:start}.ind figure{margin:0}.ind svg{width:100%;display:block}.ind figcaption{font-size:14px;line-height:1.45;margin-top:8px}
.punto{border-top:1px solid #111;padding:18px 0 6px}.punto h3{font-size:22px;margin-bottom:8px}.punto p{margin:0 0 10px;max-width:64ch}.gare{border-collapse:collapse;width:100%;max-width:820px;font-size:16px}
@media(max-width:760px){.ind{grid-template-columns:minmax(0,1fr)}.ind figure{max-width:210px}}'''
g=[(75,196),(48,160),(102,160),(75,138),(20,84),(130,84),(48,96),(102,96),(26,46),(124,46),(75,34)]
SVG='<svg viewBox="0 0 150 214" role="img" aria-label="Schema del 4-3-3 in attacco: i terzini sono alti e lo spazio libero è alle loro spalle, sulle due fasce"><rect width="150" height="214" fill="#0d3b2a"/><g fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.5"><rect x="6" y="6" width="138" height="202"/><path d="M6 107h138M42 6v30h66V6M42 208v-30h66v30"/><circle cx="75" cy="107" r="19"/></g><g fill="#ffd400"><rect x="9" y="98" width="24" height="82"/><rect x="117" y="98" width="24" height="82"/></g><g fill="#fff">'+''.join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x,y in g)+'</g></svg>'
righe=''
for q in D:
    s,n=q['slug'],q['n']
    punti=''.join(f'<div class="punto"><h3>{e(p["t"])}</h3><p><strong>{e(p.get("lab","Che cosa ho visto."))}</strong> {e(p["visto"])}</p><p><strong>Che cosa proverei.</strong> {e(p["prova"])}</p></div>' for p in q['punti'])
    gare=''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a,b,c in q['gare'])
    u=q.get('ultima');ult=''
    if u: ult=f'<section class="w blocco"><h2>{e(u["t"])}</h2><div class="testo"><p>{e(u["sintesi"])}</p><ul>{"".join("<li>"+e(x)+"</li>" for x in u["note"])}</ul></div></section>'
    t=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(q["tit"])}</title><meta name="description" content="{e(q["sotto"])}"><meta property="og:title" content="{e(q["tit"])}"><meta property="og:description" content="{e(q["sotto"])}"><link rel="canonical" href="{B}{s}/"><meta property="og:url" content="{B}{s}/"><link rel="icon" href="../../img/favicon.png"><link rel="stylesheet" href="../../stile.css"><style>{CSS}{extra}</style></head><body>
<a class="salta" href="#c">Vai al contenuto</a><header><div class="w capo"><b>Sergio Sollazzo</b><nav aria-label="Pagina"><a href="../index.html#primavera">Le squadre Primavera</a><a href="../index.html#contatti">Contatti</a></nav></div></header>
<main id="c"><section class="apre stretta"><div class="w"><div><h1>{e(q["tit"])}</h1><p>{e(q["sotto"])}</p></div></div></section>
{ult}<section class="w blocco"><h2>Che cosa funziona</h2><div class="testo"><ul>{"".join("<li>"+e(x)+"</li>" for x in q["forti"])}</ul></div></section>
<section class="w blocco"><h2>Tre indicazioni di lavoro</h2><div class="ind"><div>{punti}</div><figure>{SVG}<figcaption>In giallo, lo spazio che resta libero quando i due terzini salgono insieme. Schema semplificato.</figcaption></figure></div></section>
<section class="w blocco"><h2>{"La partita analizzata" if len(q["gare"])==1 else "Le partite analizzate"}</h2><div class="tab"><table class="gare" style="white-space:normal"><tr><th>Partita</th><th>Risultato</th><th>Nota</th></tr>{gare}</table></div><p class="sotto">{e(q["limite"])}</p><p class="sotto">Analisi preparata sui video delle partite, anche con strumenti di intelligenza artificiale. Sono osservazioni di chi guarda da fuori: il vostro staff conosce la squadra meglio di me.</p><p class="sotto">Nessun nome dei ragazzi: molti sono minorenni.</p></section>
<section class="chiama"><div class="w"><h2>Vi serve il report completo?</h2><p>Rispondete alla mia email, oppure scrivetemi su Instagram.</p><a class="bot" href="https://www.instagram.com/sollazzosergio">Scrivimi su Instagram</a></div></section></main>
<footer><div class="w"><b>Sergio Sollazzo</b><a href="../index.html">Portfolio</a><a href="../../index.html">Melting Post, il mio sito</a><a href="../../privacy/index.html">Privacy</a></div></footer></body></html>'''
    os.makedirs(S+'scouting/'+s,exist_ok=True);open(S+f'scouting/{s}/index.html','w').write(t)
    k=len(q['gare']);righe+=f'<a href="{s}/index.html"><h3>{e(q["tit"])}</h3><span>{e(q["camp"])}. {k} partit{"a" if k==1 else "e"}, aggiornata il {q["data"]}</span></a>'
    m=open(S+'sitemap.xml').read()
    if f'scouting/{s}/' not in m: open(S+'sitemap.xml','w').write(m.replace('</urlset>',f'<url><loc>{B}{s}/</loc></url>\n</urlset>'))
sez=f'<section class="w blocco" id="primavera"><h2>Squadre Primavera, tre indicazioni per ognuna</h2><div class="lav">{righe}</div><p class="sotto">Nessun nome dei ragazzi: molti sono minorenni.</p></section>\n'
P=re.sub(r'<section class="w blocco" id="primavera">.*?</section>\n','',P,flags=re.S)
open(S+'scouting/index.html','w').write(P.replace('<section class="w blocco" id="lavori">',sez+'<section class="w blocco" id="lavori">'))
