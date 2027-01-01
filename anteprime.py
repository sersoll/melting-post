# Immagine 1200x630 di ogni articolo, per WhatsApp, Telegram, Facebook e Google.
# Uso: python3 anteprime.py <cartella main> < elenco JSON [{id,titolo,tema,c,k}]. Crea solo quelle nuove o cambiate.
import sys,json,os,hashlib
from PIL import Image,ImageDraw,ImageFont
q=os.path.dirname(os.path.abspath(__file__));S=sys.argv[1];D=os.path.join(S,'img','a');os.makedirs(D,exist_ok=True)
T=lambda n,s:ImageFont.truetype(os.path.join(q,'font',n),s)
def segno(p):
    try:return Image.open(p).info.get('comment',b'').decode()
    except Exception:return ''
fav=Image.open(os.path.join(q,'img','favicon.png')).convert('RGBA').resize((64,64))
def righe(d,t,f,w):
    o=[];r=''
    for p in t.split():
        x=(r+' '+p).strip()
        if d.textlength(x,font=f)<=w or not r:r=x
        else:o.append(r);r=p
    return o+[r]
n=0
for a in json.load(sys.stdin):
    h=hashlib.md5('|'.join([a['titolo'],a['tema'],a['c'],a['k']]).encode()).hexdigest();p=os.path.join(D,a['id']+'.jpg')
    if segno(p)==h:continue
    im=Image.new('RGB',(1200,630),a['c']);d=ImageDraw.Draw(im)
    for s in range(92,40,-4):
        f=T('archivo.ttf',s);r=righe(d,a['titolo'],f,1072)
        if len(r)*s*1.14<=390 and all(d.textlength(x,font=f)<=1072 for x in r):break
    d.text((64,50),a['tema'].upper(),font=T('poppins-600.ttf',30),fill=a['k'])
    y=112
    for x in r:d.text((64,y),x,font=f,fill=a['k']);y+=s*1.14
    im.paste(fav,(64,518),fav);d.text((146,527),'Melting Post',font=T('archivo.ttf',36),fill=a['k'])
    t='Claims, checked with numbers' if a['id'].startswith('en-') else 'Lo provo, poi ti dico se è vero';g=T('poppins-600.ttf',24);d.text((1136-d.textlength(t,font=g),536),t,font=g,fill=a['k'])
    im.save(p,quality=86,optimize=True,comment=h);n+=1
print(f'Anteprime nuove: {n} (in img/a, da pubblicare insieme alle pagine)')
