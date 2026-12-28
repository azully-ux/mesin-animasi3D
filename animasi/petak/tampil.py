"""Gambar akhir 60 per detik: kamera 2D halus di atas gambar 3D 12 per detik, warna, pendar, hujan, kilat, peralihan, judul, poin, subtitle"""
sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');load=skia.Image.open;AK=((AKSEN>>16)&255,(AKSEN>>8)&255,AKSEN&255);CR=skia.SamplingOptions(skia.CubicResampler.CatmullRom());LN=skia.SamplingOptions(skia.FilterMode.kLinear)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
@functools.lru_cache(8)
def gb(sh,f):
    f=max(0,min(f,N[sh]-1));g=f
    while g>0 and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g-=1
    p=f'{FR}/{sh}_{g:04d}.png';return load(p) if os.path.exists(p) else None
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
MLM=(1.14,1.04,1.0,.98,1.30,.105);DLM=(1.10,1.02,1.0,.99,1.14,.045);SNG=(1.16,1.02,1.0,.97,1.12,.030);SRE=(1.06,1.0,1.0,1.0,1.13,.040);EMS=(1.14,1.02,1.0,.95,1.13,.045);PGI=(1.06,1.0,1.0,1.0,1.12,.03)
WRNA={}
for k in N:WRNA[k]={'A':MLM,'B':SNG,'C':DLM,'D':DLM,'E':MLM,'G':MLM,'H':PGI,'I':SNG,'J':SRE,'K':MLM}[k[0]]
WRNA.update(A2=(1.14,1.05,1.0,.97,1.62,.10),K5=DLM,K6=EMS,K7=EMS,K8=EMS,K9=EMS,I4=(1.05,1.0,1.0,1.02,1.18,.07))
HJN={**{k:1. for k in N if k[0] in 'AE'},'G1':1.,'G2':1.,'G3':.8,'G4':.6,'G5':.45,'G6':.4,'G7':.4,'K1':.9,'K2':1.1,'K3':.9,'K4':.8,'K5':.25}
KILAT={'A3':.22,'E1':.15,'G2':1.15,'K2':.05}
ALIH={'B1':(.9,'hitam'),'C1':(.9,'hitam'),'E1':(.6,'hitam'),'H1':(1.0,'hitam'),'I1':(.5,'larut'),'I4':(.7,'larut'),'J1':(1.2,'hitam'),'J5':(.35,'larut'),'K6':(.45,'putih'),'K9':(.8,'larut')}
import cv2;cv2.setNumThreads(1)
def _cm(m):M=np.array(m,np.float32).reshape(4,5);A=M[:3,:3][::-1,::-1];return np.c_[A,M[:3,4][::-1]*255].astype(np.float32)
def _bocor(t,k):   # cahaya matahari sore bocor ke lensa (BGR)
    x=270*(1.02+.10*math.sin(t*.55));y=480*(.22+.12*math.sin(t*.37+1));X,Y=np.meshgrid(np.arange(270),np.arange(480));r=np.clip(np.hypot(X-x,Y-y)/220,0,1);w=np.interp(r,[0,.45,1],[80/255,28/255,0])*k;q=np.clip(r/.45,0,1)[...,None];return ((np.array([80,160,255])*(1-q)+np.array([60,110,255])*q)*w[...,None]).astype(np.float32)
@functools.lru_cache(5)
def jadi(sh,f,hg=0.,t0=0.):   # BGR 1080x1920: warna, pendar, penajaman ringan
    f=max(0,min(f,N[sh]-1));g=f
    while g>0 and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g-=1
    im=cv2.imread(f'{FR}/{sh}_{g:04d}.png')
    if im is None:return
    k=cv2.transform(im,_cm(_mat(*WRNA[sh])));kc=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA).astype(np.float32);P=cv2.GaussianBlur(np.clip(kc*np.array([1.3,1.45,1.6],np.float32)-204,0,255),(0,0),7.5)
    if hg:P=P+_bocor(t0,hg)
    k=cv2.resize(k,(W,H),interpolation=cv2.INTER_CUBIC);k=cv2.addWeighted(k,1.55,cv2.GaussianBlur(k,(0,0),1.6),-.55,0);P=cv2.resize(np.clip(P,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
    return cv2.add(k,cv2.subtract(P,cv2.multiply(k,P,scale=1/255.)))
_hr=np.random.default_rng(5);HJ=_hr.random((260,5));RK=_hr.random((46,4))
def hujan(c,t,k,sh):
    for i,(x,y,z,p,q) in enumerate(HJ[:int(230*min(1.1,k))]):
        d=.35+.65*z**1.6;v=1.7+1.5*d;Y=((y+t*v)%1.25-.12)*H;X=((x+t*.10*v)%1.15-.07)*W-Y*.05;L=34+110*d;a=int((26+58*d)*min(1,k+.15)*(.6+.4*q));c.drawLine(X,Y,X-L*.075,Y-L,skia.Paint(AntiAlias=True,Color=skia.Color(190,208,232,a),StrokeWidth=.9+1.9*d*d,StrokeCap=skia.Paint.kRound_Cap))
    if sh[0] in 'AGK':   # lingkaran kecil di permukaan air
        for x,y,p,q in RK:
            u=(t*(1.3+.5*q)+p)%1;yy=.76+.24*y;r=(10+46*(yy-.70)/.30)*ease(u)**.7;n=int(t*(1.3+.5*q)+p);X=((x+n*.377)%1)*W;c.drawOval(skia.Rect.MakeLTRB(X-r,yy*H-r*.30,X+r,yy*H+r*.30),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.6,Color=skia.Color(196,212,232,int(74*(1-u)*k))))
HTM=np.zeros((H,W,3),np.uint8)
def dasar(i,t):   # gambar 3D + kamera 2D halus
    sh,ts,du,z,g,src,ml=SH[i];u=max(0,t-ts)
    if src=='-':return HTM.copy()
    f=int((u+ml)*FPG+1e-4);im=jadi(src,f,HANGAT.get(sh,0)*.55,round(f/FPG,3))
    if im is None:return HTM.copy()
    e=u/du;e=e*.55+.45*ease(e);zz=(z[0]+(z[1]-z[0])*e)*1.015;gx=(g[0]+(g[2]-g[0])*e+.0018*math.sin(t*.9))*W;gy=(g[1]+(g[3]-g[1])*e+.0014*math.sin(t*1.17+1))*H
    if sh[0]=='K' and sh not in('K8','K9'):zz*=1+.022*math.exp(-7*u)
    return cv2.warpAffine(im,np.array([[zz,0,540+gx-540*zz],[0,zz,880+gy-880*zz]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def atas(c,i,t,al=1.):
    sh,ts,du,z,g,src,ml=SH[i];u=max(0,t-ts)
    k=HJN.get(src,0)*al
    if k and src!='-':hujan(c,t,k,src)
    if sh in KILAT:
        v=u-KILAT[sh];a=0 if v<0 else math.exp(-9*v)+.7*math.exp(-14*max(0,v-.16))*(v>.16);a>.01 and c.drawPaint(skia.Paint(Color=skia.Color(150,178,235,int(120*min(1,a))),BlendMode=skia.BlendMode.kScreen))
_rg=np.random.default_rng(8);DBU=_rg.random((34,6));_X,_Y=np.meshgrid(np.arange(W),np.arange(H));_v=1-np.interp(np.hypot(_X-540,_Y-900)/1300,[0,.55,1],[0,0,.36])
BTR=[np.repeat((255*np.clip(_v*(.982+cv2.resize(_rg.normal(0,.022,(960,540)).astype(np.float32),(W,H))),0,1)).astype(np.uint8)[...,None],3,2) for _ in range(4)]   # butir film + tepi gelap
def campur(a,b,k):return cv2.addWeighted(a,1-k,b,k,0)
def cat(a,P0,k):return campur(a,np.full_like(a,P0[::-1]),k)
def debu(c,t,k):
    for x,y,r,s_,p,q in DBU:X=(x*1.2-.1+.025*math.sin(t*.5+p*6.3))*W;Y=((y-t*(.018+.03*s_))%1.1-.05)*H;R_=5+26*r**3;al=k*(.10+.16*q)*(.55+.45*math.sin(t*(.8+s_)+p*6.3));c.drawCircle(X,Y,R_,skia.Paint(AntiAlias=True,Color=skia.Color(255,214,150,int(255*max(0,al))),BlendMode=skia.BlendMode.kScreen,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.5+R_*.22)))
HANGAT={'B1':.5,'B2':.4,'B3':.4,'B5':.5,'B6':.7,'J1':.6,'J2':.6,'J3':.6,'J4':.6,'J5':.7,'KF1':.7,'KF2':.7,'KF5':.8,'K6':1.1,'K7':1.2,'K8':1.2,'K9':1.}
def teks(c,s,y,size,al,sp=0,col=(255,255,255),x=540,tepi=0):
    if al<=0:return
    fn=skia.Font(TF,size);wd=[fn.measureText(q)+sp for q in s];X=x-(sum(wd)-sp)/2;a=int(255*min(1,al))
    for L in((0,1) if tepi else (1,)):
        X_=X
        for q,w in zip(s,wd):
            if tepi and L==0:c.drawString(q,X_,y,fn,skia.Paint(AntiAlias=True,Color=skia.Color(8,10,16,a),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=tepi,StrokeJoin=skia.Paint.kRound_Join))
            if L:
                if not tepi:c.drawString(q,X_,y+3,fn,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(a*.65)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
                c.drawString(q,X_,y,fn,skia.Paint(AntiAlias=True,Color=skia.Color(*col,a)))
            X_+=w
SUBY={'A2':1560}
POIN={'C3':('+10','B4',1.05),'C5':('+20','B5',.25),'C5b':('+50','B6',.75),'E3':('+100','B8',2.75)}
KET={'B1':('BEBERAPA HARI SEBELUMNYA',.75,3.0),'C1':('MALAM ITU',.6,2.5),'J1':('20 TAHUN KEMUDIAN',.9,3.6)}
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du=SH[i][:3];u=t-ts;L=[(i,t,1.)]
    if sh in ALIH and u<ALIH[sh][0] and i:
        d,j=ALIH[sh];v=u/d;P0=(3,4,9) if j=='hitam' else (255,240,214)
        if j in('hitam','putih'):
            if v<.40:B_=cat(dasar(i-1,ts-1e-3),P0,ease(v/.38));L=[(i-1,ts-1e-3,1-ease(v/.38))]
            else:q=ease((v-.40)/.60);B_=cat(dasar(i,t),P0,1-q);L=[(i,t,q)]
        else:q=ease(v);B_=campur(dasar(i-1,ts-1e-3),dasar(i,t),q);L=[(i-1,t,1-q),(i,t,q)]
    else:B_=dasar(i,t)
    if sh!='X1':B_=cv2.multiply(B_,BTR[(n//3)%4],scale=1/255.)
    A_=cv2.cvtColor(B_,cv2.COLOR_BGR2RGBA);s=skia.Surface(A_,colorType=skia.kRGBA_8888_ColorType);c=s.getCanvas()
    for j_,t_,k_ in L:atas(c,j_,t_,k_)
    if sh in HANGAT:debu(c,t,.55*HANGAT[sh]*ease(u/.4))
    if sh[:2]=='KF' or sh=='K1':u<.14 and c.drawPaint(skia.Paint(Color=skia.Color(255,238,210,int((70 if sh=='K1' else 42)*(1-u/.14))),BlendMode=skia.BlendMode.kScreen))
    if sh[:2]=='KF':c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1150,[0,skia.Color(255,226,170,18),skia.Color(255,226,170,86)],[0,.55,1]),BlendMode=skia.BlendMode.kScreen))
    if sh=='A3':
        v=u-.35;q=ease(v/.5)*(1-ease((u-du+.10)/.25));e=1.06-.06*ease(v/.8);c.save();c.translate(540,480);c.scale(e,e);c.translate(-540,-480);teks(c,'PETAK',420,168,q,4,(255,255,255),tepi=26);teks(c,'UMPET',590,188,q*ease((v-.12)/.5),4,AK,tepi=26);teks(c,'PART 1',678,46,q*.95,8);c.restore()
    if sh=='G1':q=ease((u-.2)/.4)*(1-ease((u-3.0)/.4));teks(c,'PETAK UMPET',300,64,q,4,(255,255,255),tepi=14);teks(c,'PART 2',376,58,q,8,AK,tepi=14)
    if sh=='X1':q=ease((u-2.25)/.4)*(1-ease((u-du+.25)/.22));teks(c,'LANJUT',900,104,q,4,(255,255,255));teks(c,'PART 2',1030,128,q,6,AK)
    if sh in KET:a,b0,b1=KET[sh];teks(c,a,330,46,ease((u-b0)/.4)*(1-ease((u-b1)/.4)),6,tepi=10)
    if sh in POIN:
        a,k,dt=POIN[sh];v=t-(ts+WK[k]+dt)
        if v>0:sp=spring(v);q=min(1,v/.08)*(1-ease((v-1.15)/.3));c.save();c.translate(540,430-24*min(1,v));c.scale(.6+.4*sp,.6+.4*sp);teks(c,a,0,150,q,2,AK,0,24);teks(c,'POIN',74,58,q,8,(255,255,255),0,14);c.restore()
    if sh=='K9':
        for z,(a,y,b) in enumerate((('Buat semua Bapak',350,1.5),('yang selalu bilang,',418,1.8),('"Bapak nggak apa-apa."',520,2.5))):teks(c,a,y,52 if z<2 else 66,ease((u-b)/.6),1,(255,255,255) if z<2 else AK,tepi=12)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=100 if any(q[1]==1 for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.12)/.12);c.save();c.translate(540,SUBY.get(sh,1430));c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v) if q[1] else 1-math.exp(-12*v);al=ease(v/.12)*(1-out);sc=.90+.10*sp;c.save();c.translate(X+w_/2,16*(1-min(1,sp)));c.scale(sc,sc);col=AKSEN if q[1] else 0xFFFFFFFF;y=size*.35;c.saveLayerAlpha(None,int(255*al))
                c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0x9A000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=11));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF0B0D12,Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    if t<.25:c.drawPaint(skia.Paint(Color=skia.Color(3,4,9,int(255*(1-ease(t/.25))))))
    if sh=='G1' and u<.3:c.drawPaint(skia.Paint(Color=skia.Color(3,4,9,int(255*(1-ease(u/.3))))))
    if t>TOT-.8:c.drawPaint(skia.Paint(Color=skia.Color(6,3,8,int(255*ease((t-TOT+.8)/.75)))))
    s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None;return A_
