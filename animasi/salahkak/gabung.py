"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1a='Kalo kamu / *manggil *orang,',N1b='!KAK,',N2='terus dia / *nengok,',N3='ternyata / *bapak-bapak,',N4='kamu *ngapain?',N5='Biasanya / orang bakal / *minta *maaf.',N6='*Bukan *gitu.',N7='Panggil *Kak / *lagi.',N8='Yang *kenceng.',N9='Dia bakal / *bingung.',N10='Terus bilang, / rambutnya *bagus, / *Kak.',N11='Nah, / dia bakal / *kibas *rambut.',
 N12a='Besoknya,',N12b='semua orang / ikut manggil / dia *Kak.',N13a='*Tukang *parkir.',N13b='*Ibu *warung.',N13c='*Istrinya.',N14='Tiap dipanggil, / dia *kibas / *rambut.',N15='Makin lama, / makin *kenceng.',N16a='Terus suatu hari,',N16b='satu kampung / *mati *lampu.',N17='Kipas angin / *mati *semua.',N18a='*Tenang.',N18b='Panggil aja, / *Kak.',N19='!Adem.',N20='Warga sampe / bawa *tiker.',
 N21='Jadi, / kamu *nggak *salah / manggil.',N22='Kamu *nyelametin / satu *kampung.')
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
SH=[];KL=[];EV=[];PZ=[];CB=[];DIAM=[];t=0;N={};WK={}
def omong(k,s):KL.append((k,s));return s+D(k)
def adegan(k,d,z0=1.,z1=1.03,py=.5):
    global t
    SH.append((k,t,d,z0,z1,py));N[k]=int(math.ceil(d*24))+1;t+=d
ev=lambda n,s,g=1:EV.append((n,t+s,g))
sapu=lambda s=1:CB.append((t,s))
tj=lambda s,a=.06:PZ.append((t+s,a))
exec(compile(open(HERE+'urutan.py').read(),'urutan','exec'))
OUT=sys.argv[2];CUES=[];LT=.06;LB=0   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
REK=dict(sendok=('../../kebelet/sfx/cari/sendok_234470.mp3',0,3.2,.16),piring=('../../kebelet/sfx/cari/sendok_847653.mp3',0,None,.16),wus=('../../kebelet/sfx/cari/wus_169867.mp3',.55,.75,.17),wusk=('../../kebelet/sfx/cari/wus_169867.mp3',.55,.45,.22),
 pluk=('../../kebelet/sfx/cari/jatuh_244259.mp3',0,.35,.50))
exec(open(HERE+'rek.py').read()) if os.path.exists(HERE+'rek.py') else None
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();Kn=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={}
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def kayu(t,fs,g,p,dc=30):q=tt(.22);w=sum(a_*np.sin(6.283*f*q+i)*np.exp(-dc*(1+.5*i)*q) for i,(f,a_) in enumerate(zip(fs,(1,.6,.35,.2))));add(X,t,w*np.minimum(1,q*2500),g,p)
    ujung=lambda s0:next(s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2])
    for nm,s,g in EV:
        if nm in REK:
            f,a,d,v=REK[nm]
            if nm not in C:C[nm]=ambil(f,a,d)
            w=C[nm]
            if nm in('lari','gas','sandal','sendal'):
                w=w[:int((ujung(s+1e-3)-s)*SR)].copy();q=min(len(w),int(.12*SR));w[-q:]*=np.linspace(1,0,q)
            add(X,s,w,v*g,{'piring':.2}.get(nm,0))
        if nm=='plak':kayu(s,(300,520,900,1500),.10,0,70)
        if nm=='tok':kayu(s,(330,760,1350,2100),.30*g,.1,42)
        if nm=='tepuk':q=tt(.12);add(X,s,(np.sin(6.283*(150*q-300*q*q))*.8+filt(R.normal(size=len(q)),200,2200)*.7)*np.exp(-38*q)*np.minimum(1,q*900),.26*g)
        if nm=='jreng2':q=tt(1.1);add(X,s,(np.sin(6.283*(62*q+3*(1-np.exp(-20*q))))+.35*np.sin(6.283*124*q)*np.exp(-6*q)+.25*filt(R.normal(size=len(q)),60,700)*np.exp(-22*q))*np.exp(-4*q)*np.minimum(1,q*500),.30*g)
        if nm in('jreng',) or nm[:4]=='ting':
            for m,o_ in(((72,0),(76,.07),(79,.14),(84,.21),(88,.28)) if nm=='jreng' else ((79+(0,2,4,7,12)[int(nm[4])],0),)):q=tt(1.1);f=440*2**((m-69)/12);add(X,s+o_,(np.sin(6.283*f*q)+.3*np.sin(6.283*2.76*f*q)*np.exp(-7*q))*np.exp(-3.6*q)*np.minimum(1,q*600),.075*g)
        if nm=='sapu':
            q=tt(ujung(s+1e-3)-s);w=filt(R.normal(size=len(q)),1800,7500)*np.clip(np.sin(6.283*2.05*q),0,1)**1.5;add(X,s,w,.035*g,.2)
        if nm=='kresek':
            q=tt(1.6);w=filt(R.normal(size=len(q)),2500,9000)*(R.random(len(q)//900+1).repeat(900)[:len(q)]**5);add(X,s,w*np.minimum(1,q*20)*np.minimum(1,(1.6-q)*4),.10*g)
        if nm[:5]=='angin':   # hembusan: g=keras, lama dari nama
            d=float(nm[5:]);q=tt(d);v=q/d;en=np.sin(np.pi*np.clip(v,0,1)**.55)**2;a_=filt(R.normal(size=len(q)),90,700);b_=filt(R.normal(size=len(q)),700,3800);w=a_/abs(a_).max()*en+.55*b_/abs(b_).max()*en**2.2;add(X,s,w*(1+.18*np.sin(6.283*5.3*q)),.42*g)
        if nm=='padam':q=tt(.9);f=260*np.exp(-3.2*q)+38;add(X,s,(np.sin(6.283*np.cumsum(f)/SR)+.35*np.sign(np.sin(6.283*np.cumsum(f)/SR)))*np.exp(-2.6*q)*np.minimum(1,q*300),.22*g)
        if nm=='kilau':[add(X,s+o_,(np.sin(6.283*f_*tt(.7))+.3*np.sin(6.283*2.76*f_*tt(.7)))*np.exp(-6*tt(.7))*np.minimum(1,tt(.7)*600),.035*g) for o_,f_ in((0,2093),(.07,2637),(.14,3136),(.22,4186))]
        if nm=='mundur':q=tt(.55);f=500+900*(q/.55)+260*np.sign(np.sin(6.283*17*q));w=np.sin(6.283*np.cumsum(f)/SR)*.35+filt(R.normal(size=len(q)),900,5000)*(.55+.45*np.sin(6.283*17*q));add(X,s-.12,w*np.minimum(1,q/.05)*np.minimum(1,(.55-q)/.1),.075)
    suara_tamu=lambda k:75
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3;add(V,s-.05,y)
    sys.path.insert(0,'/home/user/animasi/tidur');import musik as M;LG=np.zeros((n+SR*6,2));P=os.path.join(HERE,'sfx/')
    def lagu(f,s,e,*a,g=1.):x=f(P+'_'+f.__name__+'.wav',e-s,*a);i=int(s*SR);LG[i:i+len(x)]+=x*g
    lagu(M.siang,.02,BPK);lagu(M.siang,S0['B1'],MUN);lagu(M.siang,MUN2+.02,S0['D3']);lagu(M.heboh,S0['D4']+.0,S0['E1']-.12,99);lagu(M.siang,S0['E1'],S0['F1']);lagu(M.heboh,S0['F1'],MTL,99);lagu(M.siang,S0['G4'],S0['G5']-.05);lagu(M.heboh,S0['G5']+.02,S0['H1'],99);lagu(M.siang,S0['H1'],AKH+2.95);LG=LG[:n]
    tm=np.arange(n)/SR
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    JALAN={s[0]:1 for s in SH if s[0][0]!='G' and s[0] not in('E4','H1','H2')};KMP={s[0]:1 for s in SH if s[0] not in JALAN}
    A_=rek('city',1,80,4000)*lajur({**{k:.009 for k in JALAN},**{k:.003 for k in KMP}})+rek('birds',14,250,7000)*lajur({**{k:.004 for k in JALAN},**{k:.007 for k in KMP}})+rek('wind',8,60,900)*lajur({k:.004 for k in(*JALAN,*KMP)})
    A_*=np.interp(tm,[0,.05,TOT-.12,TOT-.02],[0,1,1,0])[:,None]
    q=tt(.30);ir=R.normal(size=(len(q),2))*np.exp(-18*q)[:,None];ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2
    gema=lambda x:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(q)),x[:,c]]),ir[:,c]) for c in(0,1)],1)[k_:],np.zeros((k_,2))])[:len(x)]
    Z=X+.18*gema(X)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.80);sx=np.ones(len(X))
    for k,s in KL:
        i,j=int((s-.1)*SR),int((s+D(k)+.1)*SR);i=max(0,i);sx[i:j]=.55
        if k in BISU:dk[i:j]=.45
        else:
            m_=r(LG,s,min(TOT,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-13)/20) if m_>-70 else 1)
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(X)]
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:n,None]+A_;m=np.tanh(mix*1.1);m*=.75/abs(m).max();sf.write(FR+'/mix.wav',m,SR)
    print('per adegan dB',[(s[0],round(r(m,s[1],s[1]+s[2]))) for s in SH])
# ---------- gambar ----------
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
import functools
@functools.lru_cache(4)
def gb(sh,f):
    if sh=='C1':sh='B1'
    f=min(f,N.get(sh,1)-1)
    while f>0 and not os.path.exists(f'{FR}/{sh}_{f:04d}.png'):f-=1
    p=f'{FR}/{sh}_{f:04d}.png';return load(p) if os.path.exists(p) else None
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;im=gb(sh,int((float(np.interp(u,*zip(*RM[sh]))) if sh in RM else u)*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);z=(z0+(z1-z0)*ease(u/du))*1.025;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*(1-math.exp(-16*v)*math.cos(15*v))
    rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)
    if sh=='C1':sx+=8*math.sin(t*97);sy+=6*math.cos(t*83)
    wb=0
    for q,s_ in CB:
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_
    bl=0
    c.save();(wb>1 or bl>.5) and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(max(wb,bl,.1),max(bl,.1),skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:
        k=max(W/im.width(),H/im.height());R_=skia.Rect.MakeXYWH(540-im.width()*k/2,960-im.height()*k/2,im.width()*k,im.height()*k);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=warna(sh,t)))
    c.restore();(wb>1 or bl>.5) and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x3C000000],[0,.55,1])))
    bawah(c,sh,t,u)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=170 if big else 104 if any(q[1]==1 for q in ws) else 94;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1360);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=6*math.sin(t*88) if big and v<.5 else 0;c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=AKSEN if q[1] else 0xFFFFFFFF;y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=19))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=19,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:   # cuma cek: gabung.py FOLDER x.png t1,t2,...
        import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((270,480)) for q in sys.argv[3].split(',')];o=I.new('RGB',(270*len(L),480));[o.paste(m,(270*i,0)) for i,m in enumerate(L)];o.save(OUT);sys.exit()
    audio()
    if OUT=='suara':sys.exit()
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())
