import json
D=json.load(open('/home/claude/gen/domande.json'))
extra=[
{"q":"Hai 100\u00a0€. Ne perdi la metà, poi guadagni il 50%. Quanto hai?","A":"100\u00a0€","B":"75\u00a0€","ok":"B","p":"Da 100 scendi a 50. Il 50% di 50 è 25, quindi arrivi a 75\u00a0€."},
{"q":"Chiedi 150.000\u00a0€ in 25 anni, tasso fisso al 3,5%. Quanti interessi paghi in tutto?","A":"25.000\u00a0€","B":"75.000\u00a0€","ok":"B","p":"La rata è di 750,94\u00a0€, ma la paghi 300 volte: gli interessi sono circa 75.281\u00a0€. Spese e assicurazioni escluse."},
{"q":"Serie B, dopo 19 giornate. L'Arezzo ha segnato 16 gol, il Vicenza 21. Chi ha più punti?","A":"Arezzo","B":"Vicenza","ok":"A","p":"Arezzo 23 punti, Vicenza 13. L'Arezzo ha segnato meno, ma ha subito 30 gol contro 37."}]
Q=[extra[0]]+[{"q":q["q"].replace('\n',' '),"A":q["A"],"B":q["B"],"ok":q["ok"],"p":' '.join(q["perche"])+(' '+q['nota'] if 'nota' in q else '')} for q in D]+extra[1:]
assert len(Q)==10
h=open('/home/claude/melting-post/chi-siamo/index.html').read()
a,b=h.index('<main'),h.index('</main>')+7
t='A o B? Dieci domande su soldi e numeri: quante ne indovini?';de='Dieci domande, due risposte, un conto per ognuna. Fai il gioco e sfida un amico su WhatsApp.'
import re
head=h[:a].replace(' aria-current="page"','')
def m(p,v):
    global head
    head,n=re.subn(p,lambda x:x.group(1)+v+x.group(2),head);assert n==1,(p,n)
m(r'(<title>).*?(</title>)',t);m(r'(name="description" content=")[^"]*(")',de);m(r'(og:title" content=")[^"]*(")',t);m(r'(og:description" content=")[^"]*(")',de)
B='https://sersoll.github.io/melting-post/'
m(r'(rel="canonical" href=")[^"]*(")',B+'gioco/');m(r'(og:url" content=")[^"]*(")',B+'gioco/');m(r'(og:image" content=")[^"]*(")',B+'img/a/gioco.jpg')
head=head.replace('</head>','''<style>
.gioco{background:#ff6b3d;color:#1a1033;padding-block:36px 48px}.gioco h1{font-size:clamp(30px,6vw,56px)}.gioco h2{font-size:clamp(26px,5vw,44px);margin:12px 0 22px;max-width:22ch}.gioco button,.gioco .az a{font:400 clamp(20px,4vw,28px)/1.2 Arc,Impact,sans-serif;border:3px solid #1a1033;border-radius:14px;cursor:pointer;color:#ff6b3d;background:#1a1033;padding:18px 22px;text-align:left;text-decoration:none}
.sc{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;max-width:760px}.sc button:disabled{cursor:default}.sc .si{background:#fff;color:#1a1033}.sc .no{background:none;color:#1a1033}.sp{max-width:60ch;font-size:19px;margin:20px 0}.az{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}.az .chiaro{background:#fff;color:#1a1033}.gioco button:focus-visible,.gioco .az a:focus-visible{outline:4px solid #fff;outline-offset:3px}</style></head>''')
main='''<main id="c"><section class="gioco"><div class="w"><h1>A o B?</h1><div id="g"><p class="sp">Per giocare serve JavaScript attivo nel browser.</p></div></div></section></main>'''
js='''<script>(function(){var Q='''+json.dumps(Q,ensure_ascii=False).replace('<','\\u003c')+''',g=document.getElementById('g'),i=0,n=0,U='https://sersoll.github.io/melting-post/gioco/';
function el(t,x,c){var e=document.createElement(t);if(x)e.textContent=x;if(c)e.className=c;return e}
function dom(f){var q=Q[i],s=el('div','','sc');g.replaceChildren(el('p','Domanda '+(i+1)+' di '+Q.length+'. Punti: '+n));var h=el('h2',q.q);h.tabIndex=-1;g.append(h,s);if(f)h.focus();
['A','B'].forEach(function(l){var b=el('button',l+': '+q[l]);b.type='button';b.dataset.l=l;b.onclick=function(){var ok=l==q.ok;if(ok)n++;[].forEach.call(s.children,function(x){x.disabled=true;x.className=x.dataset.l==q.ok?'si':'no'});var r=el('p','','sp');r.setAttribute('role','status');r.append(el('b',ok?'Giusto! ':'No, è '+q.ok+'. '),q.p);var a=el('div','','az'),v=el('button',i<Q.length-1?'Prossima domanda':'Vedi il risultato');v.type='button';v.onclick=function(){i++;i<Q.length?dom(1):fine()};a.append(v);g.append(r,a);v.focus()};s.append(b)})}
function fine(){var t='Ho fatto '+n+' su '+Q.length+' ad "A o B?". Tu quante ne indovini? ',h=el('h2','Hai fatto '+n+' su '+Q.length+'.');h.tabIndex=-1;g.replaceChildren(h,el('p',n>=8?'Difficile farti fregare dai numeri.':n>=5?'Più della metà: alcune ingannano quasi tutti.':'Sono fatte apposta per ingannare. Riprova: adesso i conti li hai visti.','sp'));
var a=el('div','','az'),w=el('a','Sfida un amico su WhatsApp'),y=el('a','Una domanda al giorno su YouTube','chiaro'),r=el('button','Rigioca','chiaro');w.href='https://wa.me/?text='+encodeURIComponent(t+U+'?utm_source=whatsapp');w.target=y.target='_blank';w.rel=y.rel='noopener';y.href='https://youtube.com/@ilcercalavoro';r.type='button';r.onclick=function(){i=n=0;dom(1)};a.append(w,y,r);g.append(a,el('p','Le domande sui soldi sono informazione, non consulenza finanziaria. Classifica di Serie B dopo la 19ª giornata, 2026-27.'));h.focus()}
dom()})()</script>'''
foot=h[b:].replace('</body>',js+'</body>')
import os;os.makedirs('/home/claude/melting-post/gioco',exist_ok=True)
open('/home/claude/melting-post/gioco/index.html','w').write(head+main+foot)
