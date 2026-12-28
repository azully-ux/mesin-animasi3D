"""Gabungan gambar per 1/60 detik: warna, pendar, peralihan, keterangan tahun, subtitle"""
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');load=skia.Image.open
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
@functools.lru_cache(6)
def gb(sh,f):
    f=max(0,min(f,N[sh]-1));g=f
    while g>0 and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g-=1
    p=f'{FR}/{sh}_{g:04d}.png';return load(p) if os.path.exists(p) else None
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
WR=(1.12,1.03,1.0,.98,1.10,.020);DG=(1.05,1.0,1.0,1.04,1.10,.022);SD_=(.86,1.0,1.0,1.03,1.09,.02);EM=(1.10,1.05,1.0,.94,1.08,.024)
WRNA={s[0]:WR for s in SH};WRNA.update({k:DG for k in('A1','B1','F2','F6','F8','F9','F10','F11','G1')});WRNA.update({k:SD_ for k in('E2','E4','E5','H1')});WRNA.update({k:EM for k in('B3','B4','C2','G2','G3a','G3b','G3c','G4','I2')})
BLM=skia.ColorFilters.Matrix([1.6,0,0,0,-.86,0,1.45,0,0,-.86,0,0,1.3,0,-.86,0,0,0,1,0])
ALIH={'B1':(.60,'hitam'),'C1':(.40,'larut'),'D1':(.40,'larut'),'E1':(.45,'larut'),'E2':(.35,'larut'),'E3':(.35,'larut'),'E5':(.40,'larut'),'E7a':(.30,'larut'),'G2':(.35,'larut'),'G3b':(.22,'terang'),'G3c':(.25,'terang'),'G4':(.35,'terang'),'H1':(1.10,'putih'),'I1':(.80,'larut'),'I2':(.60,'larut')}
KET={'A1':('KISAH NYATA','Tokyo, 1935',.9,5.2),'B1':('SEBELAS TAHUN SEBELUMNYA','Januari 1924',.45,3.9),'E1':('21 MEI 1925',None,.35,2.5),'H1':('8 MARET 1935',None,1.0,4.4),'I1':('SHIBUYA, SEKARANG',None,.6,3.6)}
@functools.lru_cache(4)
def jadi(sh,f):
    im=gb(sh,f)
    if im is None:return
    s=skia.Surface(W,H);c=s.getCanvas();R_=skia.Rect.MakeWH(W,H);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mat(*WRNA[sh]))))
    q=skia.Surface(270,480);q.getCanvas().clear(0xFF000000);q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(270,480),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(7.5,7.5,skia.TileMode.kClamp,skia.ImageFilters.ColorFilter(BLM))));c.drawImageRect(q.makeImageSnapshot(),R_,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kScreen))
    return s.makeImageSnapshot()
def lukis(c,sh,t,al=1.):
    ts,du,z0,z1=next((s[1],s[2],s[3],s[4]) for s in SH if s[0]==sh);u=t-ts;im=jadi(sh,int(max(0,u)*24+1e-4))
    if im is None:return
    z=(z0+(z1-z0)*ease(u/du))*1.012
    if sh[0]=='F':z*=1+.014*math.exp(-9*max(0,u))
    c.save();al<1 and c.saveLayerAlpha(None,int(255*al));c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint());al<1 and c.restore();c.restore()
# ---- efek editan
_rg=np.random.default_rng(8);GRN=[skia.Image.fromarray(np.dstack([np.repeat((128+_rg.normal(0,26,(480,270,1))).clip(0,255).astype(np.uint8),3,2),np.full((480,270,1),255,np.uint8)]),colorType=skia.kRGBA_8888_ColorType) for _ in range(6)]
DBU=_rg.random((34,6));HANGAT={'B3':.8,'B4':1.,'C1':.6,'C2':1.,'D1':.7,'D2b':.6,'D3':1.,'E1':.7,'E2':.9,'G2':1.,'G3a':.6,'G3b':.9,'G3c':1.2,'G4':1.1,'I1':.5,'I2':1.}
FOTO={'C2':'C1','C3':'C2'};PITA=('G1','G2','G3a','G3b','G3c','G4')
def butir(c,n,a):c.drawImageRect(GRN[(n//3)%6],skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=a,BlendMode=skia.BlendMode.kOverlay))
def debu(c,t,k):   # titik cahaya lembut melayang
    for x,y,r,s_,p,q in DBU:
        X=(x*1.2-.1+.025*math.sin(t*.5+p*6.3))*W;Y=((y-t*(.018+.03*s_))%1.1-.05)*H;R_=5+26*r**3;al=k*(.10+.16*q)*(.55+.45*math.sin(t*(.8+s_)+p*6.3));c.drawCircle(X,Y,R_,skia.Paint(AntiAlias=True,Color=skia.Color(255,214,150,int(255*max(0,al))),BlendMode=skia.BlendMode.kScreen,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.5+R_*.22)))
def bocor(c,t,k):   # cahaya bocor hangat di pinggir
    x=W*(1.02+.10*math.sin(t*.55));y=H*(.22+.12*math.sin(t*.37+1));c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial((x,y),880,[skia.Color(255,150,66,int(82*k)),skia.Color(255,96,60,int(30*k)),0],[0,.45,1])))
def foto(c,pv,ts,v,arah):   # adegan sebelumnya jadi foto kenangan lalu jatuh keluar
    e=ease(min(1,v/.42));o=max(0,(v-.52)/.48)**2.2;c.save();c.translate(540+arah*150*e+arah*520*o,900+90*e+1750*o);c.rotate(arah*(7*e+24*o));k=1-.42*e;c.scale(k,k)
    c.drawRect(skia.Rect.MakeXYWH(-585,-700*e-960*(1-e)-45*e,1170,(1400*e+1920*(1-e))+250*e),skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(120*e)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,34)))
    h_=700*e+960*(1-e);c.drawRect(skia.Rect.MakeLTRB(-540-46*e,-h_-46*e,540+46*e,h_+205*e),skia.Paint(AntiAlias=True,Color=0xFFF6F0E4));c.save();c.clipRect(skia.Rect.MakeLTRB(-540,-h_,540,h_),True);c.translate(-540,-960);lukis(c,pv,ts-1e-3);c.drawPaint(skia.Paint(Color=skia.Color(255,190,110,int(34*e)),BlendMode=skia.BlendMode.kScreen));c.restore();c.restore()
    if v<.20:c.drawPaint(skia.Paint(Color=skia.Color(255,250,240,int(80*(1-v/.20)))))
def jenuh(sh,u,du):   # warna memudar saat semua tahu, kembali saat tinggal Hachi
    return 1-.45*ease(u/du) if sh=='E4' else .55 if sh=='E5' else .55+.45*ease((u-1.1)/1.2) if sh=='E6' else 1-.25*(1-ease(u/3)) if sh=='H1' else 1
def teks(c,s,y,size,al,sp=0,col=(255,255,255),x=540):
    if al<=0:return
    fn=skia.Font(TF,size);wd=[fn.measureText(q)+sp for q in s];X=x-(sum(wd)-sp)/2;a=int(255*al)
    for q,w in zip(s,wd):
        c.drawString(q,X,y+3,fn,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(a*.65)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)));c.drawString(q,X,y,fn,skia.Paint(AntiAlias=True,Color=skia.Color(*col,a)));X+=w
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1=SH[i];u=t-ts;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000)
    js=jenuh(sh,u,du);js<.995 and c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mat(js,1,1,1,1,0))))
    if sh in FOTO and u<.95:lukis(c,sh,t);foto(c,FOTO[sh],ts,u/.95,-1 if sh=='C3' else 1)
    elif sh in ALIH and u<ALIH[sh][0] and i:
        d,j=ALIH[sh];v=u/d;pv=SH[i-1][0];P0=(4,4,10) if j=='hitam' else (255,246,232)
        if j in('hitam','putih'):
            if v<.42:lukis(c,pv,ts-1e-3);c.drawPaint(skia.Paint(Color=skia.Color(*P0,int(255*ease(v/.40)))))
            else:lukis(c,sh,t);c.drawPaint(skia.Paint(Color=skia.Color(*P0,int(255*(1-ease((v-.42)/.58))))))
        else:
            lukis(c,pv,ts-1e-3);lukis(c,sh,t,ease(v))
            if j=='terang':c.drawPaint(skia.Paint(Color=skia.Color(255,214,150,int(120*math.sin(math.pi*v))),BlendMode=skia.BlendMode.kScreen))
    else:lukis(c,sh,t)
    js<.995 and c.restore()
    if sh in HANGAT:q=.55*HANGAT[sh]*ease(u/.5);bocor(c,t,q);debu(c,t,q)
    butir(c,n,.10 if sh in('A1','B1','B2') else .06)
    if sh[0]=='F' and u<.16:c.drawPaint(skia.Paint(Color=skia.Color(255,235,205,int(26*(1-u/.16))),BlendMode=skia.BlendMode.kScreen))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1300,[0,0,0x55040410],[0,.55,1])))
    if sh in PITA or sh=='H1' and u<.5:q=ease((t-S0['G1'])/.7) if sh!='H1' else 1-ease(u/.45);[c.drawRect(skia.Rect.MakeXYWH(0,y_,W,150),skia.Paint(Color=0xFF000000)) for y_ in(-150+150*q,H-150*q)]
    if sh in KET:
        a,b,t0,t1=KET[sh]
        if sh=='B1':b='Januari %d'%(1935-round(11*ease((u-.5)/1.1)))
        q=ease((u-t0)/.5)*(1-ease((u-t1)/.45));teks(c,a,330,46 if b else 50,q,7,(255,211,74) if sh=='A1' else (255,255,255));b and teks(c,b,398,42,q*.92,3)
    if sh[0]=='F':   # angka tahun bergulir
        th=1924+int(sh[1:]);v=1-(1-min(1,u/.20))**3;c.save();c.clipRect(skia.Rect.MakeXYWH(0,262,W,118));teks(c,str(th),350+92*(1-v),82,v,6);v<1 and teks(c,str(th-1),350-92*v,82,1-v,6);c.restore()
    if sh=='I2':
        q=ease((u-(WK['N9b']-ts+D('N9b')+.42))/.6)
        if q>0:teks(c,'HACHIKO',1360,84,q,12,(255,211,74));teks(c,'1923 – 1935',1436,48,q,4);teks(c,'Diangkat dari kisah nyata.',1520,38,q*.9,1);teks(c,'Beberapa adegan didramatisasi.',1570,34,q*.75,1)
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=100 if any(q[1]==1 for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.12)/.12);c.save();c.translate(540,1430);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v) if q[1] else 1-math.exp(-12*v);al=ease(v/.12)*(1-out);sc=.90+.10*sp;c.save();c.translate(X+w_/2,16*(1-min(1,sp)));c.scale(sc,sc);col=0xFFFFD34A if q[1] else 0xFFFFFFFF;y=size*.35;c.saveLayerAlpha(None,int(255*al))
                c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0x9A000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    if t>TOT-.8:c.drawPaint(skia.Paint(Color=skia.Color(6,3,8,int(255*ease((t-TOT+.8)/.75)))))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
