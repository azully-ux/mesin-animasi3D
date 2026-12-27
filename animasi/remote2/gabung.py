"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Kalian milih / *C.',N2='Jadi... / kamu *lari!',N3='Soalnya, / kamu udah lihat / hari *besok.',N4='Dapur kamu / *gosong,',N5='dan kamu / *udah *nggak *ada.',N6='Kejadiannya / jam *tujuh *malam.',N7='*Lima *menit *lagi!',
 N8='Terus, / sendal kamu / *copot.',N9='Udah *bahaya, / masih mikirin / *sendal.',N10='Semuanya...',N11='*berhenti.',N12='Padahal, / remote kamu / *mati.',N13='Terus, / siapa yang / *mencet?',
 N14='Ternyata, / *Mamah punya / remote *juga.',N15='*Pantesan.',N16='Tiap kamu *bohong, / Mamah selalu / *tahu.',N17='Akhirnya, / kamu *selamat.',N18='Kamu cari / *sendal dulu.',N19='Eh, / *tunggu.',N20='Besok kan... / dapurnya *gosong.',
 N21='Kamu *lari / *pulang.',N22='Dapurnya / bau *gas. / Mamah udah mau / *nyalain *kompor!',N23='*Satu *menit *lagi, / jam *tujuh.',N24='Kamu bakal / *ngapain?',N25='A, tarik Mamah keluar.',N26='B, teriak, jangan masak, Mah!',N27='C, kabur lagi.',
 N28='*Pilih / di *komen!',N29='Siapa tahu, / *nama *kamu / masuk *Part *3.',N30='*Subscribe, / biar nggak / ketinggalan.',K1='!Mamah?!',K2='Udah *mandi / kok, Mah.',K3='Mah?',K4='!Mamah?!',
 M1='Kamu ngapain / di *tengah *jalan?!',M2='*Untung kamu / megang *remote.',M3='Kalau nggak, / kamu *ikut / *berhenti!',M4='Mamah udah punya / remote ini / dari kamu *TK.',M5='*Mandi apanya?',M6='Handuknya aja / *kering!',M7='Mamah *pulang duluan, ya. / Mau *masak.',T1='Lah? / *Woi! / Mau *ke *mana?!')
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
OUT=sys.argv[2];CUES=[];BIBIR=('A2','B2','B3','C2','C3','D2');LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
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
        if nm=='tik':
            for i in range(int((ujung(s+1e-3)-s))+1):
                q0=s+.72+i if i else s+.72
                if q0<ujung(s+1e-3):kayu(q0,(1900 if i%2 else 2300,3600,5200,7000),.13,.1,120)
        if nm=='ting':
            for m,o_ in((84,0),(91,.09)):q=tt(.9);f=440*2**((m-69)/12);add(X,s+o_,(np.sin(6.283*f*q)+.3*np.sin(17.3*f*q)*np.exp(-6*q))*np.exp(-4*q)*np.minimum(1,q*500),.07)
        if nm=='mati':q=tt(.4);f=900*np.exp(-5*q)+110;add(X,s,np.sin(6.283*np.cumsum(f)/SR)*np.exp(-8*q)*np.minimum(1,q*600),.12)
        if nm=='mundur':q=tt(.55);f=500+900*(q/.55)+260*np.sign(np.sin(6.283*17*q));w=np.sin(6.283*np.cumsum(f)/SR)*.35+filt(R.normal(size=len(q)),900,5000)*(.55+.45*np.sin(6.283*17*q));add(X,s-.12,w*np.minimum(1,q/.05)*np.minimum(1,(.55-q)/.1),.075)
        if nm=='klik':kayu(s,(1400,2300,3100,4200),.12,0,160)
        if nm=='detak':   # detak jantung makin cepat
            q0=s
            while q0<BLK-.1:
                for o_,g_ in((0,.30),(.17,.20)):q=tt(.20);add(X,q0+o_,np.sin(6.283*(52*q-60*q*q))*np.exp(-20*q)*np.minimum(1,q*300),g_)
                q0+=.95-.40*(q0-s)/max(.1,BLK-s)
        if nm in('gebrak','tendang'):q=tt(.7);add(X,s,np.sin(6.283*(48*q-14*q*q))*np.exp(-6*q)*np.minimum(1,q*400),.42)
    suara_tamu=lambda k:75
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3;add(V,s-.05,y)
    sys.path.insert(0,'/home/user/animasi/tidur');import musik as M;LG=np.zeros((n+SR*6,2));P=os.path.join(HERE,'sfx/')
    def lagu(f,s,e,*a,g=1.):x=f(P+'_'+f.__name__+'.wav',e-s,*a);i=int(s*SR);LG[i:i+len(x)]+=x*g
    from dingin import dingin as _d
    def dingin(w,d,k):return _d(w,d,k)
    def dg(f,a,b,k,g=1.):x=_d(P+f+'.wav',b-a,k);i=int(a*SR);LG[i:i+len(x)]+=x[:len(LG)-i]*g
    lagu(M.heboh,.02,DIAM[0][0],99);dg('_d1',S0['A8'],S0['B2']-.05,0,.9);lagu(M.siang,S0['B2'],DIAM[1][0]);dg('_d2',TEG-.05,PL0+.1,1);dg('_d3',PL0+.1,TOT-.3,1,.8);LG=LG[:n]
    tm=np.arange(n)/SR
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    LR={k:.010 for k in('A2','A3','A4','A5','D1b','D2','E1','E2','E3','B1')};LR.update(A8=.0,A7=.0,A7b=.0,B1=.0,A0=.004,A1=.008,D1=.006)
    A_=rek('summer-night',5,180,7000)*lajur(LR)+rek('birds',14,180,6500)*lajur({'C2':.006,'C3':.006})+rek('wind',8,60,900)*lajur({k:.006 for k in('A7','A7b','A8','B1','B2','B3','C1','C1b','E2')})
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
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:n,None]+A_;m=np.tanh(mix*1.1);m*=.80/abs(m).max();sf.write(FR+'/mix.wav',m,SR)
    print('per adegan dB',[(s[0],round(r(m,s[1],s[1]+s[2]))) for s in SH])
# ---------- gambar ----------
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
TE=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
import functools
@functools.lru_cache(4)
def gb(sh,f):
    LM={'A3b':HERE+'../remote/simpan/B5_bg.png','E1b':HERE+'../remote/simpan/B5_bg.png','A3c':HERE+'../remote/simpan/B3_bg.png'}
    if sh in LM:return load(LM[sh])
    if sh=='F1':sh,f='E6',9999
    f=min(f,N.get(sh,1)-1) if sh!='E6' else min(f,ceil_(LN['E6']))
    while f>0 and not os.path.exists(f'{FR}/{sh}_{f:04d}.png'):f-=1
    p=f'{FR}/{sh}_{f:04d}.png';return load(p) if os.path.exists(p) else None
ceil_=lambda d:int(math.ceil(d*24))
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;im=gb(sh,int((float(np.interp(u,*zip(*RM[sh]))) if sh in RM else max(0,u-(LB if sh in BIBIR else 0)))*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);z=(z0+(z1-z0)*ease(u/du))*1.025;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*(1-math.exp(-16*v)*math.cos(15*v))
    rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)
    if sh=='A6':q=ease((u-.1)/1.2);sx+=9*q*math.sin(t*91);sy+=9*q*math.cos(t*83);z+=.05*q
    if BEKU<=t<BEKU+3:rot*=.2
    if sh=='D1' and u>.45:q=math.exp(-((u-.80)/.35)**2);sx+=20*q*math.sin(t*89);sy+=16*q*math.cos(t*79);z+=.03*q
    wb=0
    for q,s_ in CB:
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_
    bl=22 if sh=='F1' else 9*(1-ease((t-LARI)/.3)) if sh=='A0' else 0
    c.save();(wb>1 or bl>.5) and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(max(wb,bl,.1),max(bl,.1),skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:
        k=max(W/im.width(),H/im.height());R_=skia.Rect.MakeXYWH(540-im.width()*k/2,960-im.height()*k/2,im.width()*k,im.height()*k);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=warna(sh,t)))
        if sh not in('C2','C3','A3b','A3c','E1b','F1'):   # pendar lampu & tepi biru
            c.drawImageRect(im,R_,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kScreen,ImageFilter=skia.ImageFilters.Blur(26,26,skia.TileMode.kDecal,skia.ImageFilters.ColorFilter(BLM))))
    c.restore();(wb>1 or bl>.5) and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x3C000000],[0,.55,1])))
    bawah(c,sh,t,u)
    if t<LARI+.4:komentar(c,t)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end) or ws[0][0] in('A,','B,','C,') or (t>S0['F1'] and ws[0][0] in('Pilih','di')):continue
        big=ws[0][1]==2;size=170 if big else 104 if any(q[1]==1 for q in ws) else 94;fn=skia.Font(TF,size);fe=skia.Font(TE,size*.95);wd=[(fe if '☠' in q[0] else fn).measureText(q[0][:1] if '☠' in q[0] else q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1480 if sh=='A0' else 1390 if sh!='F1' else 1560 if t>=NM-.1 else 1430);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=6*math.sin(t*88) if big and v<.5 else 0;c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=0xFFFFCE2E if q[1] else 0xFFFFFFFF;y=size*.35
                if '☠' in q[0]:c.scale(1+.25*math.exp(-5*max(0,v)),1+.25*math.exp(-5*max(0,v)));c.rotate(9*math.exp(-3*v)*math.sin(v*16));c.saveLayerAlpha(None,int(255*al));c.drawString(q[0][:1],-w_/2,y,fe,skia.Paint(AntiAlias=True));c.restore();c.restore();X+=w_+gp;continue
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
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
