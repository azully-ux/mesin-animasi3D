"""Gabungan gambar per 1/60 detik: warna, peralihan, layar chat, subtitle"""
exec(compile(open(HERE+'layar.py').read().split("if __name__")[0],'layar','exec'))
load=skia.Image.open;TF=TF_;ease=ez_
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
@functools.lru_cache(6)
def gb(sh,f):
    f=max(0,min(f,N.get('I1' if sh=='I1k' else sh,1)-1));g=f
    while g>0 and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g-=1
    p=f'{FR}/{sh}_{g:04d}.png'
    if not os.path.exists(p):
        g=f
        while g<N.get('I1' if sh=='I1k' else sh,1) and not os.path.exists(f'{FR}/{sh}_{g:04d}.png'):g+=1
        p=f'{FR}/{sh}_{g:04d}.png'
    return load(p) if os.path.exists(p) else None
SD=json.load(open(HERE+'sudut.json')) if os.path.exists(HERE+'sudut.json') else None
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
KCL=(1.20,1.05,1.01,.97,1.10,.018)
WRNA={**{k:KCL for k in('A1','B1','B3','C1','C1b','C2','C3','C4','C5','C6','C7','C8','B2')},**{k:(1.20,1.05,1.0,1.02,1.10,.022) for k in('D1','D2','D3','D4')},'E0':(.72,.99,1.0,1.04,1.08,.02),'E1':(.74,1.0,1.0,1.03,1.08,.02),'E2':(.72,.99,1.0,1.04,1.08,.02),'E3':(.98,1.0,1.0,1.03,1.10,.02),'F1':(1.05,1.0,1.0,1.05,1.12,.025),'F2':(1.05,1.0,1.0,1.05,1.12,.025),'F3':(1.02,1.02,1.0,1.03,1.12,.03),**{k:(1.02,1.04,1.01,.97,1.10,.018) for k in('G1','G2','G3','G4','H1','H2')},'I1':(1.02,1.03,1.0,.98,1.09,.018),'I1k':(1.25,1.09,1.02,.92,1.08,.03)}
BLM=skia.ColorFilters.Matrix([1.6,0,0,0,-.86,0,1.45,0,0,-.86,0,0,1.3,0,-.86,0,0,0,1,0])
ALIH={'B1':(.55,'terang'),'E0':(.70,'larut'),'F1':(.45,'larut'),'G1':(.95,'hitam'),'I1':(.50,'larut'),'F2':(.25,'larut')}
@functools.lru_cache(4)
def jadi(sh,f):   # gambar sudah diwarnai + pendar, disimpan supaya tidak dihitung ulang
    im=gb(sh,f)
    if im is None:return
    s=skia.Surface(W,H);c=s.getCanvas();R_=skia.Rect.MakeWH(W,H);c.drawImageRect(im,R_,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mat(*WRNA[sh]))))
    if sh!='H1':q=skia.Surface(270,480);q.getCanvas().clear(0xFF000000);q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(270,480),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(7.5,7.5,skia.TileMode.kClamp,skia.ImageFilters.ColorFilter(BLM))));c.drawImageRect(q.makeImageSnapshot(),R_,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kScreen))
    return s.makeImageSnapshot()
def lukis(c,sh,t,al=1.):
    ts,du,z0,z1=next((s[1],s[2],s[3],s[4]) for s in SH if s[0]==('I1' if sh=='I1k' else sh));u=t-ts;im=jadi(sh,int(max(0,u-(LB if sh not in('H1','A1','F2') else 0))*24+1e-4))
    if im is None:return
    z=(z0+(z1-z0)*ease(u/du))*1.012;c.save();al<1 and c.saveLayerAlpha(None,int(255*al));c.translate(540,960);c.scale(z,z);c.translate(-540,-960);k=max(W/im.width(),H/im.height());R_=skia.Rect.MakeXYWH(540-im.width()*k/2,960-im.height()*k/2,im.width()*k,im.height()*k)
    c.drawImageRect(im,R_,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint())
    if sh=='H1' and SD:
        x=min(len(SD)-1.001,max(0,u*24));i=int(x);q=[[SD[i][j][m]*(1-x+i)+SD[i+1][j][m]*(x-i) for m in(0,1)] for j in range(4)];M_=skia.Matrix();M_.setPolyToPoly([skia.Point(0,0),skia.Point(LW,0),skia.Point(LW,LH),skia.Point(0,LH)],[skia.Point(*p) for p in q]);c.save();c.concat(M_);c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(LW,LH),26,26),True);gambar(c,u,WK,None);c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(LW,LH)],[0x1CFFFFFF,0x00FFFFFF,0x12000000],[0,.4,1])));c.restore()
    al<1 and c.restore();c.restore()
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1=SH[i];u=t-ts;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000)
    if sh in ALIH and u<ALIH[sh][0] and i:
        d,j=ALIH[sh];v=u/d;pv=SH[i-1][0];pv='I1k' if pv=='I1' else pv
        if j=='hitam':
            if v<.45:lukis(c,pv,ts-1e-3);c.drawPaint(skia.Paint(Color=skia.Color(4,4,10,int(255*ease(v/.42)))))
            else:lukis(c,sh,t);c.drawPaint(skia.Paint(Color=skia.Color(4,4,10,int(255*(1-ease((v-.45)/.55))))))
        else:
            lukis(c,pv,ts-1e-3);lukis(c,sh,t,ease(v))
            if j=='terang':c.drawPaint(skia.Paint(Color=skia.Color(255,205,140,int(150*math.sin(math.pi*v))),BlendMode=skia.BlendMode.kScreen))
    elif sh=='I1':
        v=ease((u-WK['bocil'])/1.5);v<1 and lukis(c,'I1',t);v>0 and lukis(c,'I1k',t,v)
        if 0<v<1:c.drawPaint(skia.Paint(Color=skia.Color(255,196,120,int(110*math.sin(math.pi*v))),BlendMode=skia.BlendMode.kScreen))
    else:lukis(c,sh,t)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1300,[0,0,0x4A060010],[0,.55,1])))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=132 if big else 100 if any(q[1]==1 for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.12)/.12);c.save();c.translate(540,1430);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v) if q[1] else 1-math.exp(-12*v);al=ease(v/.12)*(1-out);sc=.86+.14*sp;c.save();c.translate(X+w_/2,16*(1-min(1,sp)));c.scale(sc,sc);col=0xFFFFD34A if q[1] else 0xFFFFFFFF;y=size*.35;c.saveLayerAlpha(None,int(255*al))
                c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0x9A000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    if t>TOT-.9:c.drawPaint(skia.Paint(Color=skia.Color(6,3,8,int(255*ease((t-TOT+.9)/.85)))))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
