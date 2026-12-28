"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Kamu *laper. / Duit sisa / *dua *ribu.',N2='Terus... / kamu nyium / bau *rendang.',P1='Temennya siapa, / Mas?',K1='Temennya... / yang *nikah.',P2='Ya iya, / yang *mana?',K2='Yang... / *cowok?',N3='Katanya cuma / mau *nyicip.',
 I1='Lahap bener, Mas. / Temen deket, ya?',K3='Deket banget, Bu. / Udah kayak *sodara.',I2='!YA !AMPUN! / !PAK !MC! / *INI *SODARANYA!',M1='Silakan, Mas. / Sepatah dua patah / kata.',K4='Dia itu... / orangnya... / *orang.',B1='*Dalem banget...',
 C1='Bentar. / Lu *siapa, dah?',K5='Hehe... / *numpang *makan, / Mas.',C2='Siapa lagi yang / *numpang *makan?!',M2='Saya juga, Mas. / Mic-nya aja / *nemu.',I3='!KABUUUR!',O1='Awas, awas! / *Kuahnya!',M3='Hadirin, / *hati-hati / di jalan!',
 C3='Woi! / *Motor gua jangan / dibawa lari!',S1='*...Rendangnya / aman?',N4='Siapa yang pernah / *numpang *makan? / *Ngaku / di komen!')
def suku(w):
    w=w.lower();return {'mc!':2,'mic-nya':2,'kabuuur!':3}.get(w.strip('*!'),max(1,len(re.findall('[aiueo]+' if 'ai' in w or 'au' in w else '[aiueo]',w))))
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:_au[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
BISU={k for k in TX if k not in VO};DK={k:(sum(suku(w) for w in TX[k].replace(' / ',' ').split())/5.6+.12+.28*TX[k].count('...')+.12*TX[k].count('. /')) for k in BISU}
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
def omong(k,s):KL.append((k,s));WK[k]=s-t;WK['d'+k]=D(k);return s+D(k)
def ucap(k,s):return omong(k,t+s)-t   # s = detik di dalam adegan
BESAR=[]
def besar(w,s,d=.9):BESAR.append((w,t+s,t+s+d))
KILAT=[]
def adegan(k,d,z0=1.,z1=1.03,py=.5):
    global t
    SH.append((k,t,d,z0,z1,py));N[k]=int(math.ceil(d*24))+1;t+=d
ev=lambda n,s,g=1:EV.append((n,t+s,g))
sapu=lambda s=1:CB.append((t,s))
tj=lambda s,a=.06:PZ.append((t+s,a*.65))
exec(open(HERE+'urutan.py').read())
OUT=sys.argv[2];CUES=[];LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for w,a_,b_ in BESAR:CUES.append([[(w,2)],[a_],b_])
CUES.sort(key=lambda q:q[1][0])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
exec(open(HERE+'rek.py').read())
# ---------- gambar ----------
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
TE=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
import functools
@functools.lru_cache(4)
def gb(sh,f):
    while f>0 and not os.path.exists(f'{FR}/{sh}_{f:04d}.png'):f-=1
    p=f'{FR}/{sh}_{f:04d}.png';return load(p) if os.path.exists(p) else None
MM=[1.13,-.05,-.02,0,-.035,-.03,1.10,-.02,0,-.035,-.03,-.05,1.14,0,-.035,0,0,0,1,0]   # sedikit lebih hidup
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;im=gb(sh,int((float(np.interp(u,*zip(*RM[sh]))) if sh in RM else max(0,u-LB if sh in BIBIR else u))*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF202020);z=(z0+(z1-z0)*ease(u/du))*1.025;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*(1-math.exp(-16*v)*math.cos(15*v))
    rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)
    for q0,q1,a in GETAR:
        if q0<=t<q1:e=a*(1-(t-q0)/(q1-q0))**.6;sx+=e*math.sin(t*97);sy+=e*math.cos(t*83);rot+=e*.05*math.sin(t*61);z+=.0015*e
    if sh in HENING:rot*=.3
    wb=0
    for q,s_ in CB:
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*60*m_;z+=.14*m_   # tanpa kabur: user nggak suka gambar yang kelihatan distorsi
    c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
    c.restore();wb>1 and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x3C000000],[0,.55,1])))
    for q in KILAT:
        if 0<=t-q<.35:c.drawColor(skia.ColorSetARGB(int(235*(1-(t-q)/.35)**2),255,255,255))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=170 if big else 104 if any(q[1]==1 for q in ws) else 94;fn=skia.Font(TF,size);fe=skia.Font(TE,size*.95);wd=[(fe if '☠' in q[0] else fn).measureText(q[0][:1] if '☠' in q[0] else q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1390);c.scale(fit,fit)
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
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())
