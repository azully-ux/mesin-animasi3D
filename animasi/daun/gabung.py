"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=json.load(open(HERE+'naskah.json'))
def suku(w):
    w=w.lower();return {'s.pd.':3,'spp-nya':4}.get(w.strip('*!'),max(1,len(re.findall('[aiueo]+' if 'ai' in w or 'au' in w else '[aiueo]',w))))
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:_au[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
BISU={k for k in TX if k not in VO};DK={k:(sum(suku(w) for w in TX[k].replace(' / ',' ').split())/5.4+.12+.28*TX[k].count('...')+.12*TX[k].count('. /')) for k in BISU}
D=lambda k:DK[k] if k in BISU else VO[k][2]-VO[k][1]
def kata(k):   # [(kata,gaya,awal)] per potong teks, awal dihitung dari energi suara asli
    cs=[[(w.lstrip('*!'),1 if w[0]=='*' else 2 if w[0]=='!' else 0,suku(w)) for w in q.split()] for q in TX[k].split(' / ')];ws=[w for q in cs for w in q];d=D(k)
    if k in BISU:on=np.ones(int((d+.2)*100))
    else:x=klip(k);n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);on=(e>max(.004,e.max()*.045)).astype(float)
    on[:5]=0;on[int((d+.06)*100):]=0;ck=np.cumsum(on);ck/=ck[-1];tot=sum(w[2] for w in ws);c=0;T=[]
    for w in ws:T.append(max(0,int(np.searchsorted(ck,c/tot+1e-6))/100-.05));c+=w[2]
    if k not in BISU:   # kunci kata sesudah tanda baca ke jeda asli
        v=[i for i in range(len(on)) if on[i]];J=[(i,j) for i,j in zip(v,v[1:]) if j-i>13];pt=[i for i in range(1,len(ws)) if ws[i-1][0][-1] in ',.?!']
        if len(J)>len(pt):J=sorted(sorted(J,key=lambda q:q[0]-q[1])[:len(pt)])
        if len(J)==len(pt) and pt:
            B=[(0,0.)]+[(p,j/100-.05) for p,(i,j) in zip(pt,J)]+[(len(ws),d)]
            for (k0,x0),(k1,x1) in zip(B,B[1:]):
                i0,i1=int((x0+.05)*100),int(min(d+.05,x1+.05)*100);s=np.cumsum(on[i0:i1]);s=s/max(1,s[-1]);wt=[w[2] for w in ws[k0:k1]];c=0
                for q in range(k0,k1):T[q]=x0 if q==k0 else (i0+int(np.searchsorted(s,c/sum(wt)+1e-6)))/100-.05;c+=ws[q][2]
        else:print('jeda beda',k,len(J),len(pt))
    if os.environ.get('SEL')!='1' and k in KJ and len(KJ[k])==len(ws):T=KJ[k]
    o=[];i=0
    for q in cs:o.append([(w[0],w[1],T[i+j]) for j,w in enumerate(q)]);i+=len(q)
    return o
KJ=json.load(open(HERE+'kata.json')) if os.path.exists(HERE+'kata.json') else {}   # waktu kata hasil penyelarasan (selaras.py)
KT={k:kata(k) for k in TX}
mulai=lambda k,p:next(w[2] for q in KT[k] for w in q if w[0].lower().startswith(p))
exec(compile(open(HERE+'urutan.py').read(),'urutan','exec'))
WK=json.load(open(HERE+'waktu.json'));N=json.load(open(HERE+'jumlah.json'));SH=[(k,MUL[i],MUL[i+1]-MUL[i]) for i,(k,_) in enumerate(POT)];S0={k:a for k,a,_ in SH};TOT=MUL[-1];KL=[(k,A_t(VO[k][1])) for k in VO];OUT=sys.argv[2] if len(sys.argv)>2 else '';CUES=[];LT=.05
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
exec(open(HERE+'rek.py').read())
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={}
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:max(0,len(m)-i)];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    for nm,q,g,*e in EV:   # e: durasi, geser stereo
        s=A_t(q)
        if nm in REK:
            f,a,d,v=REK[nm]
            if nm not in C:C[nm]=ambil(f,a,d)
            w=C[nm]
            if e and e[0]:
                L=int(e[0]*SR)
                while len(w)<L:k=int(.08*SR);r_=np.linspace(0,1,k);w=np.concatenate([w[:-k],w[-k:]*(1-r_)+C[nm][:k]*r_,C[nm][k:]])
                w=w[:L].copy();k=min(len(w)//3,int(.15*SR));w[-k:]*=np.linspace(1,0,k);w[:k//2]*=np.linspace(0,1,k//2)
            add(X,s,w,v*g,e[1] if len(e)>1 else 0)
        elif nm=='sirine':
            q_=tt(e[0]);f=520+330*np.sin(6.283*q_/1.15-1.2);p=6.283*np.cumsum(f)/SR;w=np.tanh(1.8*(np.sin(p)+.45*np.sin(2*p)+.25*np.sin(3*p)));w=filt(w,300,3800)*np.minimum(1,q_/.12)*np.minimum(1,(e[0]-q_)/.25);add(X,s,w,.085*g)
        elif nm=='bum':q_=tt(1.1);add(X,s,(np.sin(6.283*(52*q_-14*q_*q_))+.35*filt(R.normal(size=len(q_)),40,240))*np.exp(-4.5*q_)*np.minimum(1,q_*400),.42*g)
        elif nm=='ting':
            for m,o_ in((84,0),(88,.07),(91,.14)):q_=tt(.9);f=440*2**((m-69)/12);add(X,s+o_,(np.sin(6.283*f*q_)+.3*np.sin(17.3*f*q_)*np.exp(-6*q_))*np.exp(-4*q_)*np.minimum(1,q_*500),.055*g)
        elif nm=='salah':
            for o_ in(0,.17):q_=tt(.14);add(X,s+o_,np.tanh(3*np.sin(6.283*155*q_))*np.minimum(1,q_*300)*np.minimum(1,(.14-q_)*60),.07*g)
        elif nm=='tik':
            for k in range(int(e[0]/.33)):q_=tt(.05);add(X,s+.33*k,sum(np.sin(6.283*f*q_)*a_ for f,a_ in((1900 if k%2 else 2400,1),(3700,.5)))*np.exp(-110*q_),.10*g)
        elif nm=='naik':q_=tt(e[0]);f=180*2**(2.2*q_/e[0]);add(X,s,(np.sin(6.283*np.cumsum(f)/SR)*.5+filt(R.normal(size=len(q_)),600,5000)*.4)*(q_/e[0])**1.5*np.minimum(1,(e[0]-q_)/.03),.10*g)
    for k,s in KL:
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());add(V,s-.05,np.tanh(x*(.16/r)**.92*1.3)/1.3)
    q=ambil_('narator',43.10,43.36);add(V,A_t(43.10),q,1.0);q=ambil_('narator',121.95,122.42);add(V,A_t(121.95),q,1.3)
    L,_=sf.read(HERE+'suara/musik.wav');LG=np.zeros((n+SR*6,2));LG[:n]=L[:n];tm=np.arange(n)/SR;M=np.zeros(n)   # musik kiriman pemilik channel
    LP=np.stack([filt(LG[:n,c],30,330) for c in(0,1)],1)*1.7
    for a,b in REDAM:M=np.maximum(M,np.clip((tm-A_t(a))/.12,0,1)*np.clip((A_t(b)-tm)/.10,0,1))
    LG[:n]=LG[:n]*(1-M)[:,None]+LP*M[:,None];H_=np.ones(n)
    for a,b in HENTI:H_*=1-np.clip((tm-A_t(a))/.05,0,1)*np.clip((A_t(b)-tm)/.03,0,1)
    H_*=np.clip((TOT-.05-tm)/.12,0,1);LG[:n]*=H_[:,None]
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def ada(L):
        g=np.zeros(n)
        for a,b,v in L:g=np.maximum(g,v*np.clip((tm-A_t(a))/.2,0,1)*np.clip((A_t(b)-tm)/.2,0,1))
        return g[:,None]
    A_=rek('birds',14,300,7000)*ada([(0,5.6,.007),(12,44.8,.006),(112.8,121.8,.004)])+rek('wind',8,60,1100)*ada([(3.3,10.3,.012),(61.3,73.3,.010),(106.3,121.8,.011)])
    A_*=np.clip((TOT-.02-tm)/.1,0,1)[:,None]
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.62);sx=np.ones(len(X))
    for k,s in KL:i,j=max(0,int((s-.08)*SR)),int((s+D(k)+.08)*SR);sx[i:j]=.55;m_=r(LG,s,min(TOT,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-13)/20) if m_>-60 else 1)
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(X)]
    mix=V[:n]+(X*sm(sx)[:,None])[:n]+LG[:n]*sm(dk)[:n,None]+A_;m=np.tanh(mix*1.1);m*=.75/abs(m).max();sf.write(FR+'/mix.wav',m,SR);print('mix',round(r(m,0,TOT),1))
def ambil_(f,a,b):x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',HERE+'suara/'+f+'.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float).copy();k=int(.02*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);return filt(x,80,14000)*1.3
# ---------- gambar ----------
import sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
import functools
@functools.lru_cache(4)
def gb(sh,f):
    f=min(f,N.get(sh,1)-1)
    while f>0 and not os.path.exists(f'{FR}/{sh}_{f:04d}.png'):f-=1
    p=f'{FR}/{sh}_{f:04d}.png';return load(p) if os.path.exists(p) else None
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du=SH[i];u=t-ts;im=gb(sh,int(u*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);z0,z1=((1.,1.035),(1.035,1.))[i%2];z=(z0+(z1-z0)*ease(u/du))*1.02;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*math.exp(-3.2*v)*(1-math.exp(-40*v))
    for q,a,d in GC:
        if 0<=t-q<d*3:v=t-q;k=a*math.exp(-v/d);sx+=k*math.sin(t*97);sy+=k*math.cos(t*83);z+=k*.0012
    rot=.25*math.sin(t*1.9);sx+=3*math.sin(t*2.3);sy+=3*math.sin(t*2.9+1);wb=0
    for q,s_ in CB:
        if -.08<t-q<.14:v=(t-q)/.14 if t>=q else (q-t)/.08;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*140*m_;z+=.30*m_;wb=60*m_
    c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:
        k=max(W/im.width(),H/im.height());R_=skia.Rect.MakeXYWH(540-im.width()*k/2,960-im.height()*k/2,im.width()*k,im.height()*k);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=WRN))
    c.restore();wb>1 and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1300,[0,0,0x26000000],[0,.6,1])));bawah(c,sh,t,u)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=176 if big else 108 if any(q[1]==1 for q in ws) else 98;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1400);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.70+.30*sp-.08*out;jx=6*math.sin(t*88) if big and v<.5 else 0;c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=AKSEN if q[1] else 0xFFFFFFFF;y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=16))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=20,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:   # cuma cek: gabung.py FOLDER x.png t1,t2,...
        import PIL.Image as I;Q=sys.argv[3].split(',');K_=8;o=I.new('RGB',(240*K_,427*math.ceil(len(Q)/K_)));[o.paste(I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((240,427)),(240*(i%K_),427*(i//K_))) for i,q in enumerate(Q)];o.save(OUT);sys.exit()
    audio()
    if OUT=='suara':sys.exit()
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())
