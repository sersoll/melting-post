import sys,math,json,subprocess,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/strumenti/font/';W,H,R=1080,1920,30
T=lambda s,n='archivo.ttf':ImageFont.truetype(F+n,s)
P=lambda s:T(s,'poppins-600.ttf')
D=json.load(open('/home/claude/gen/domande.json'))
SC=[('q',3.6),('o',3.4),('c',3.0),('r',2.4),('s',5.0),('e',3.6)];TOT=sum(x[1] for x in SC)
def wrap(d,t,f,w):
    o=[]
    for par in t.split('\n'):
        r=''
        for p in par.split(' '):
            x=(r+' '+p).strip()
            if d.textlength(x,font=f)<=w or not r:r=x
            else:o.append(r);r=p
        o.append(r)
    return o
def testo(d,x,y,t,f,c,w=920,lh=1.16):
    for r in wrap(d,t,f,w):d.text((x,y),r,font=f,fill=c);y+=f.size*lh
    return y
def fit(d,t,w,smax,maxr,smin=44):
    for s in range(smax,smin,-4):
        f=T(s);l=wrap(d,t,f,w)
        if len(l)<=maxr and max(d.textlength(x,font=f) for x in l)<=w:return f
    return T(smin)
lum=lambda c:sum(int(c[i:i+2],16)*k for i,k in((1,.299),(3,.587),(5,.114)))
class V:
    def __init__(s,q):s.q=q;s.bg,s.fg,s.hi=q['colori'];s.cache={}
    def base(s):
        im=Image.new('RGB',(W,H),s.bg);d=ImageDraw.Draw(im)
        d.text((80,168),'MELTING POST',font=T(36),fill=s.fg);t='A o B?';d.text((1000-d.textlength(t,font=T(36)),168),t,font=T(36),fill=s.fg);d.rectangle((80,226,1000,231),fill=s.fg)
        return im
    def box(s,d,y,l,v,st):
        b,f={'n':(s.fg,s.bg),'si':(s.hi,s.bg if lum(s.hi)-lum(s.bg)>70 else('#ffffff' if lum(s.hi)<120 else '#111111')),'no':(None,s.fg)}[st]
        d.rounded_rectangle((80,y,1000,y+350),36,fill=b,outline=s.fg,width=6)
        d.text((130,y+75),l,font=T(180),fill=f)
        ff=fit(d,v,560,92,2);ls=wrap(d,v,ff,560);h=len(ls)*ff.size*1.12;yy=y+175-h/2
        for r in ls:d.text((950-d.textlength(r,font=ff),yy),r,font=ff,fill=f);yy+=ff.size*1.12
    def layer(s,k):
        if k in s.cache:return s.cache[k]
        im=s.base();d=ImageDraw.Draw(im);q=s.q
        if k=='q':
            f=fit(d,q['q'],920,128,6);y=testo(d,80,330,q['q'],f,s.fg);testo(d,80,max(y+50,1130),'Scegli prima di vedere la risposta.',P(50),s.hi)
        elif k in('o','r'):
            f=fit(d,q['breve'],920,70,2);testo(d,80,290,q['breve'],f,s.fg)
            ok=q['ok'];g=lambda l:'n' if k=='o' else('si' if l==ok else'no')
            s.box(d,480,'A',q['A'],g('A'));s.box(d,870,'B',q['B'],g('B'))
            if k=='r':d.text((80,1270),'È '+ok+'!',font=T(110),fill=s.hi)
        elif k=='c':
            t='Scrivi A o B';f=T(100);d.text(((W-d.textlength(t,font=f))/2,340),t,font=f,fill=s.fg)
        elif k=='s':
            f=fit(d,q['num'],920,230,1);d.text((80,300),q['num'],font=f,fill=s.hi);y=300+f.size*1.25+30
            for r in q['perche']:y=testo(d,80,y,r,T(66),s.fg,lh=1.18)+26
            if q.get('nota'):testo(d,80,1340,q['nota'],P(34),s.fg)
        elif k=='e':
            y=testo(d,80,330,'Quante ne\nindovini su 10?',T(108),s.fg)+40
            y=testo(d,80,y,'Le altre domande sono sul sito: link nel profilo.',P(56),s.fg,lh=1.3)+50
            testo(d,80,y,'Metti like e iscriviti:\nogni giorno una domanda.',T(62),s.hi)
        a=np.asarray(im).astype(np.float32);s.cache[k]=a;return a
    def frame(s,t):
        a=0
        for i,(k,dur) in enumerate(SC):
            if t<a+dur or i==len(SC)-1:break
            a+=dur
        u=t-a;L=s.layer(k)
        if i and u<.2:p=u/.2;L=s.layer(SC[i-1][0])*(1-p)+L*p
        im=Image.fromarray(L.astype(np.uint8));d=ImageDraw.Draw(im)
        d.rectangle((80,240,80+920*min(1,t/TOT),250),fill=s.hi)
        if k=='c':
            n=3-int(min(u,2.999));f=T(420);b=d.textbbox((0,0),str(n),font=f);cx,cy=540,860
            d.arc((cx-330,cy-330,cx+330,cy+330),-90,-90+360*(1-u/3),fill=s.hi,width=34)
            d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),str(n),font=f,fill=s.fg)
        return im
def audio(p):
    sr=44100;n=int(TOT*sr);a=np.zeros(n,np.float32);t0=SC[0][1]+SC[1][1]
    def bip(t,f,l,v):
        m=int(l*sr);x=np.arange(m)/sr;w=np.sin(2*np.pi*f*x)*np.exp(-x*9/l*.6)*v;i=int(t*sr);a[i:i+m]+=w[:max(0,n-i)]
    for i in range(3):bip(t0+i,660,.18,.35)
    for f in(784,988,1175):bip(t0+3,f,.7,.16)
    import wave
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes());w.close()
def fai(q):
    v=V(q);o='/home/claude/gen/'+q['file'];audio(o+'.wav')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(R),'-i','-','-stream_loop','-1','-i','/home/claude/melting-post/audio/musica-2.mp3','-i',o+'.wav','-filter_complex',f'[1:a]volume=0.55,afade=t=out:st={TOT-1.2}:d=1.2[m];[m][2:a]amix=2:duration=first:normalize=0,alimiter=limit=0.9[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-t',str(TOT),'-movflags','+faststart',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(int(TOT*R)):p.stdin.write(v.frame(i/R).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4');v.frame(1).resize((540,960)).save(o+'.jpg',quality=85);return q['file']
if __name__=='__main__':
    if sys.argv[1]=='prova':
        s=Image.new('RGB',(6*270,len(D)*480))
        for j,q in enumerate(D):
            v=V(q);a=0
            for i,(k,dur) in enumerate(SC):s.paste(v.frame(a+min(1,dur/2)).resize((270,480)),(i*270,j*480));a+=dur
        s.save('/home/claude/gen/prova.png')
    else:
        from multiprocessing import Pool
        with Pool() as p:
            for x in p.imap_unordered(fai,D):print(x)
