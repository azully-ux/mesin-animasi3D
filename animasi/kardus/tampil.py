"""Gabungan gambar per 1/60 detik: warna, gerak kamera 2D, peralihan halus, judul, subtitle (kata penting AKSEN)"""
import sys,bisect;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');load=skia.Image.open
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
TENANG=set('B3 C1 C2 D3 D5 E1 F1 F2 F3 F4 F5 G1 H1 H2 H3 I2 I3 I4 I5 J1 J3 J4 J5 K1 K2 K3 K5 K6'.split())
@functools.lru_cache(None)
def ada(sh):return sorted(int(f[len(sh)+1:-4]) for f in os.listdir(FR) if f.startswith(sh+'_') and f.endswith('.png'))
def tetangga(sh,x):   # nomor gambar sebelum & sesudah x, bobot lebur
    L=ada(sh)
    if not L:return 0,0,0.
    i=bisect.bisect_right(L,x)-1;a=L[max(0,i)];b=L[min(len(L)-1,i+1)];return a,b,(x-a)/(b-a) if b>a and x>a else 0.
@functools.lru_cache(8)
def gb(sh,f):
    f=max(0,f);g=f
    while g>0 and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g-=1
    p=f'{FR}/{sh}_{g:04d}.png';return load(p) if os.path.exists(p) else None
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
SIANG=(1.10,1.03,1.0,.98,1.09,.020);MLM=(1.10,1.05,1.0,.95,1.12,.040);KLB=(.88,1.0,1.0,1.04,1.10,.025);SDG=(1.08,1.04,1.0,.95,1.08,.015);SOR=(1.10,1.04,1.0,.96,1.08,.020);KNG=(.80,1.10,1.0,.86,1.05,.05)
WRNA={s[0]:SIANG for s in SH};WRNA.update({k:MLM for k in WRNA if k[0] in 'EFGH' or k in('I2','I4')});WRNA.update({k:KLB for k in('B3',)});WRNA['I1']=(1.10,1.02,1.0,1.0,1.10,.03);WRNA.update({k:SDG for k in WRNA if k[0]=='J' or k in('K1','K2','K3','K4','K5','K6')});WRNA.update({k:SOR for k in('K7','K8')});WRNA.update({k:KNG for k in WRNA if k[:2]=='KF'})
BLM=skia.ColorFilters.Matrix([1.6,0,0,0,-.86,0,1.45,0,0,-.86,0,0,1.3,0,-.86,0,0,0,1,0])
# peralihan masuk: (lama, jenis)
ALIH={'B1':(.45,'larut'),'C1':(.40,'larut'),'E1':(.55,'hitam'),'G1':(.90,'masuk'),'H1':(.45,'larut'),'I1':(.70,'hitam'),'I2':(.45,'larut'),'I3':(.35,'larut'),'I4':(.35,'larut'),'I5':(.35,'larut'),'J1':(.90,'hitam'),'K1':(.35,'larut'),'K4':(.22,'terang'),'K7':(.60,'putih'),'K8':(.70,'larut')}
HANGAT={'B1':.7,'C3':.5,'E1':.7,'E2':.8,'E3':1.,'H1':.5,'H3':.6,'I1':.6,'J1':.5,'J2':.5,'K1':.7,'K2':.8,'K4':.9,'K5':1.,'K6':1.1,'K7':.9,'K8':1.,**{f'KF{i}':1.1 for i in range(1,7)}}
IX={s[0]:i for i,s in enumerate(SH)}
@functools.lru_cache(8)
def jadi(src,f,wr):
    im=gb(src,f)
    if im is None:return
    s=skia.Surface(W,H);c=s.getCanvas();R_=skia.Rect.MakeWH(W,H);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mat(*wr))))
    q=skia.Surface(270,480);q.getCanvas().clear(0xFF000000);q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(270,480),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(7.5,7.5,skia.TileMode.kClamp,skia.ImageFilters.ColorFilter(BLM))));c.drawImageRect(q.makeImageSnapshot(),R_,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kScreen))
    return s.makeImageSnapshot()
def lukis(c,sh,t,al=1.):
    _,ts,du,(z0,z1),g,pk,ml=SH[IX[sh]];u=t-ts
    if pk=='-':return
    pt=peta(pk) if pk==sh else None;ug=max(0,float(np.interp(u,*pt)) if pt else ml+u)*FPG;a_,b_,v_=tetangga(pk,ug+1e-4);im=jadi(pk,a_,WRNA[sh]);im2=jadi(pk,b_,WRNA[sh]) if pk in TENANG and v_>.02 and 2<=b_-a_<=4 else None
    if im is None:return
    z=(z0+(z1-z0)*ease(u/du)*.6+(z1-z0)*.4*min(1,max(0,u/du)))*1.015;i=IX[sh];dx=(g[0]+(g[2]-g[0])*ease(u/du))*W+2.6*math.sin(t*.9+i);dy=(g[1]+(g[3]-g[1])*ease(u/du))*H+2.2*math.sin(t*.7+i*2)
    if sh[:2]=='KF' or sh=='K4':z*=1+.035*math.exp(-7*max(0,u))
    if sh=='D2':v=u-(WK['A1']+D('A1')*.62);z*=1+(.018*math.exp(-8*v) if v>0 else 0)
    c.save();al<1 and c.saveLayerAlpha(None,int(255*al));c.translate(540+dx,960+dy);c.scale(z,z);c.translate(-540,-960);c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint());al<1 and c.restore();c.restore()
WR_=json.load(open(FR+'/waktu_render.json')) if os.path.exists(FR+'/waktu_render.json') else {}   # ada kalau gambar di FR dirender sebelum suara asli masuk
@functools.lru_cache(None)
def peta(sh):   # titik (waktu video, waktu gambar) per shot: awal & akhir tiap kalimat
    ts,du=SH[IX[sh]][1:3];ks=[k for k,s in KL if ts-1e-6<=s<ts+du]
    if not WR_ or 'L_'+sh not in WR_ or sh in RINCI:return None
    P=[(0,0)]
    for k in ks:P+=[(WK[k],WR_[k]),(WK[k]+D(k),WR_[k]+WR_['D_'+k])]
    P.append((du,WR_['L_'+sh]));return tuple(zip(*P))
RINCI=set(json.load(open(HERE+'rinci.json'))) if os.path.exists(HERE+'rinci.json') else set()   # shot yang sudah dirender dengan suara asli
_rg=np.random.default_rng(8);DBU=_rg.random((30,6))
def _siap(w,h,f):s=skia.Surface(w,h);f(s.getCanvas());return s.makeImageSnapshot().makeRasterImage()   # lapisan disiapkan sekali, digambar 1:1 (jauh lebih cepat)
_gr=_rg.normal(0,1,(6,960,540));_ga=lambda g:np.repeat(np.repeat(np.dstack([np.where(g>0,255,0)]*3+[(np.abs(g)*2.0).clip(0,9)]).astype(np.uint8),2,0),2,1).copy()
GRN=[skia.Image.fromarray(_ga(g),colorType=skia.kRGBA_8888_ColorType) for g in _gr]
def butiran(c,n,a):c.drawImage(GRN[(n//3)%6],0,0)
VGN={}
def vinyet(c,dk):
    k=round(dk*20)
    if k not in VGN:VGN[k]=_siap(W,H,lambda q:q.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1300,[0,0,skia.Color(4,4,14,int(85+255*k/20*.6))],[0,.55-.2*k/20,1]))))
    c.drawImage(VGN[k],0,0)
BCR=_siap(1760,1760,lambda q:q.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((880,880),880,[skia.Color(255,150,66,78),skia.Color(255,96,60,28),0],[0,.45,1]))))
def debuc(c,t,k):   # titik cahaya lembut melayang
    for x,y,r,s_,p,q in DBU:
        X=(x*1.2-.1+.025*math.sin(t*.5+p*6.3))*W;Y=((y-t*(.018+.03*s_))%1.1-.05)*H;R_=4+22*r**3;al=k*(.08+.14*q)*(.55+.45*math.sin(t*(.8+s_)+p*6.3));c.drawCircle(X,Y,R_,skia.Paint(AntiAlias=True,Color=skia.Color(255,214,150,int(255*max(0,al))),BlendMode=skia.BlendMode.kScreen,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.5+R_*.22)))
def bocor(c,t,k):c.drawImage(BCR,round(W*(1.02+.10*math.sin(t*.55))-880),round(H*(.22+.12*math.sin(t*.37+1))-880),skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kScreen,Alphaf=min(1,k)))
def teks(c,s,y,size,al,sp=0,col=PUTIH,x=540,tepi=0,sk=1.):
    if al<=0:return
    fn=skia.Font(TF,size);wd=[fn.measureText(q)+sp for q in s];X0=-(sum(wd)-sp)/2;c.save();c.translate(x,y);c.scale(sk,sk);c.saveLayerAlpha(None,int(255*al))
    for lp in(0,1,2):
        X=X0
        for q,w in zip(s,wd):
            if lp==0:c.drawString(q,X,4,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,11)))
            elif lp==1 and tepi:c.drawString(q,X,0,fn,skia.Paint(AntiAlias=True,Color=0xFF0C0C12,Style=skia.Paint.kStroke_Style,StrokeWidth=tepi,StrokeJoin=skia.Paint.kRound_Join))
            elif lp==2:c.drawString(q,X,0,fn,skia.Paint(AntiAlias=True,Color=col))
            X+=w
    c.restore();c.restore()
KARTU=os.environ.get('KARTU','LANJUT KE');P0={'hitam':(4,4,10),'putih':(255,246,232),'masuk':(0,0,0)}
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t+1e-6);sh,ts,du=SH[i][:3];u=t-ts;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000)
    if sh in ALIH and u<ALIH[sh][0] and i:
        d,j=ALIH[sh];v=u/d;pv=SH[i-1][0]
        if j=='masuk':lukis(c,sh,t);c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*(1-ease(v))))))
        elif j in P0:
            if v<.42:lukis(c,pv,ts-1e-3);c.drawPaint(skia.Paint(Color=skia.Color(*P0[j],int(255*ease(v/.40)))))
            else:lukis(c,sh,t);c.drawPaint(skia.Paint(Color=skia.Color(*P0[j],int(255*(1-ease((v-.42)/.58))))))
        else:
            lukis(c,pv,ts-1e-3);lukis(c,sh,t,ease(v))
            if j=='terang':c.drawPaint(skia.Paint(Color=skia.Color(255,214,150,int(90*math.sin(math.pi*v))),BlendMode=skia.BlendMode.kScreen))
    else:lukis(c,sh,t)
    if sh!='X1':
        if sh in HANGAT:q=.50*HANGAT[sh]*ease(u/.5);bocor(c,t,q);debuc(c,t,q)
        if sh[:2]=='KF' and u<.16:c.drawPaint(skia.Paint(Color=skia.Color(255,235,205,int(44*(1-u/.16))),BlendMode=skia.BlendMode.kScreen))
        butiran(c,n,.055)
        dk={'G1':.35,'F5':.25*ease(u/2),'F2':.15}.get(sh,0);vinyet(c,dk)
    if sh=='A2':   # judul
        a=WK['N2']+D('N2')-.05;q=ease((u-a)/.28)*(1-ease((u-du+.10)/.10))
        if q>0:k=.92+.08*spring(u-a);teks(c,'ANAK DI DALAM',360,86,q,2,PUTIH,tepi=20,sk=k);teks(c,'KARDUS',500,150,q,4,AKSEN,tepi=28,sk=k)
    if sh=='J1':q=ease((u-.75)/.5)*(1-ease((u-du+.35)/.35));teks(c,'17 TAHUN KEMUDIAN',330,60,q,5,PUTIH,tepi=12)
    if sh=='X1':
        q=ease((u-.85)/.5)
        if KARTU:teks(c,KARTU,900,78,q,4,PUTIH);teks(c,'PART 2',1060,170,ease((u-1.05)/.5),4,AKSEN)
        else:teks(c,'PART 2',1000,150,q*(1-ease((u-du+.5)/.45)),6,AKSEN)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=100 if any(q[1]==1 for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.12)/.12);c.save();c.translate(540,1600 if sh in('F2','K3','B3') else 1430);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v) if q[1] else 1-math.exp(-12*v);al=ease(v/.12)*(1-out);sc=.90+.10*sp;c.save();c.translate(X+w_/2,16*(1-min(1,sp)));c.scale(sc,sc);y=size*.35;c.saveLayerAlpha(None,int(255*al))
                c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0x9A000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=11));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF101014,Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=AKSEN if q[1] else PUTIH));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    if t>TOT-.9:c.drawPaint(skia.Paint(Color=skia.Color(6,3,8,int(255*ease((t-TOT+.9)/.80)))))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
