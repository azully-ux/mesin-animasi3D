# ---------- gambar: mata kamu ----------
import functools,cv2;cv2.setNumThreads(1)
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));spring=lambda u:0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u);CB_=skia.SamplingOptions(skia.CubicResampler.CatmullRom());LN=skia.SamplingOptions(skia.FilterMode.kLinear)
MT=os.environ.get('MT','jadi')
@functools.lru_cache(3)
def gb(sh,f):
    if sh=='A2b':sh='A2'
    if sh in DIAMK:p=HERE+f'diam/{sh}_0000.png'
    else:
        f=min(f,N.get(sh,1)-1)
        while f>0 and not os.path.exists(HERE+f'{MT}/{sh}_{f:04d}.png'):f-=1
        p=HERE+f'{MT}/{sh}_{f:04d}.png'
    return load(p).makeRasterImage() if os.path.exists(p) else None
@functools.lru_cache(3)
def foto(k):return load(HERE+f'foto/{k}.png').makeRasterImage()
SDT=json.load(open(HERE+'sudut.json')) if os.path.exists(HERE+'sudut.json') else {}
# pusat dorongan di foto (0..1 dari kiri-atas) : sosoknya
PST={'A2':(.70,.52,1.25),'A2b':(.70,.52,1.75),'B4':(.31,.44,2.5),'B5':(.36,.44,2.1),'B6':(.38,.42,2.0),'B7':(.52,.33,2.3),'B8':(.36,.45,1.8),'D4':(.33,.50,2.5),'D5':(.35,.50,2.1),'D6':(.40,.50,3.3)}
if os.path.exists(HERE+'pusat.json'):PST.update({k:tuple(v) for k,v in json.load(open(HERE+'pusat.json')).items()})
def _n(sd,w,h,s):
    r=np.random.default_rng(sd);a=sum(cv2.resize(r.random((max(2,int(h/s*2**i)),max(2,int(w/s*2**i)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)/2**i for i in range(4));a=(a-a.min())/(a.max()-a.min());return np.clip((a-.42)/.5,0,1)
@functools.lru_cache(1)
def kbt():   # dua lapis kabut tipis yang hanyut
    o=[]
    for sd,s in((1,620),(2,400)):a=_n(sd,1500,1000,s);a=np.concatenate([a,a[:,::-1]],1);y_=np.linspace(0,1,a.shape[0])[:,None];a=(a*np.clip(y_/.35,0,1)**1.5*np.clip((1-y_)/.06,0,1)).astype(np.float32);o.append(skia.Image.fromarray(np.dstack([np.full_like(a,q)*a*255 for q in(1,1,1)]+[a*255]).astype(np.uint8)).makeRasterImage())
    return o
def kabut2(c,t,al,col):
    for i,(im,v) in enumerate(zip(kbt(),(26,-41))):
        x=(t*v)%3000;p=skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn),Alphaf=al*(.8+.2*math.sin(t*.5+i)),BlendMode=skia.BlendMode.kScreen)
        c.save();c.translate(0,900+30*math.sin(t*.3+i*2)-i*260)
        for q in(-1,0,1):c.drawImageRect(im,skia.Rect.MakeXYWH(-x+3000*q+960*0,0,3000,1100+i*260),LN,p)
        c.restore()
@functools.lru_cache(8)
def gren(i):
    r=np.random.default_rng(i);a=np.clip(128+r.normal(size=(960,540))*22,0,255).astype(np.uint8);return skia.Image.fromarray(np.dstack([a,a,a,np.full_like(a,255)])).makeRasterImage()
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for q in(r,g,b):
        i=len(M)//5;M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.42*q]
    return M+[0,0,0,1,0]
HNG=(1.06,1.03,1.0,.96,1.06,.0);DNG=(.78,.92,1.0,1.08,1.10,-.004)
def dingin(t):return float(np.interp(t,[0,X_('A1')-.1,X_('A1'),X_('B5'),TEG,X_('C2'),X_('D1'),FOTO,FOTO+3],[.6,.6,.0,.05,.45,.75,1,1,.45]))
def warna(t):q=dingin(t);return skia.ColorFilters.Matrix(_mat(*[a+(b-a)*q for a,b in zip(HNG,DNG)]))
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=.5,garis=14,al=1.):
    f=skia.Font(TF,sz);w=f.measureText(s);x-=w*rata
    if al<=0:return w
    al<1 and c.saveLayerAlpha(None,int(255*al))
    if garis:c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF0B0B0D,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,x,y,f,P_(col));al<1 and c.restore();return w
def lensa(sh,ts,u,du):   # (kedip) kelopak menutup: 0 terbuka .. 1 tertutup
    k=0
    if sh[0] in 'ABCDEG' and sh not in('G1','G2','C3','E3','E5','B4','B5','B6','B7','B8','A2b'):
        if u<.10:k=max(k,1-u/.10)
        for j in range(1,4):
            b=j*3.7+.9*((ts*.618+j*.37)%1)
            if b<du-.6:k=max(k,1-abs(u-b)/.085)
    if sh=='G1' and u<.0:k=1
    return max(0,k)
def halaman_(c,sh,u,du,t):   # album diam: dorong masuk ke foto, foto asli tajam ditempel tepat di halamannya
    im=gb(sh,0);q=SDT.get('A2' if sh=='A2b' else sh);cx,cy,zm=PST[sh]
    if q:X=q[0][0]*(1-cx)*(1-cy)+q[1][0]*cx*(1-cy)+q[2][0]*cx*cy+q[3][0]*(1-cx)*cy;Y=q[0][1]*(1-cx)*(1-cy)+q[1][1]*cx*(1-cy)+q[2][1]*cx*cy+q[3][1]*(1-cx)*cy
    else:X,Y=1080*cx,1920*cy
    a,b={'A2':(.3,du),'A2b':(-2,du),'B4':(1.2,3.6),'B5':(2.9,6.2),'B6':(.6,6.2),'B7':(.5,WK['tengok']+.9),'B8':(.5,2.2),'D4':(.9,4.6),'D5':(.05,1.6),'D6':(.0,du-.8)}.get(sh,(0,du));k=ease((u-a)/(b-a));z=zm**k if sh!='A2b' else zm**(.45+.55*k)
    tx=540+(X-540)*0;ty=900;c.save();e=k if z>1.02 else 0;px=X+(540-X)*0;c.translate(X+(540-X)*e,Y+(ty-Y)*e);c.scale(z,z);c.translate(-X,-Y)
    if im:c.drawImageRect(im,skia.Rect.MakeWH(W,H),CB_)
    if q and FT_.get(sh):
        al=ease((z-1.0)/.30);f=foto(FT_[sh]);M=skia.Matrix();M.setPolyToPoly([skia.Point(0,0),skia.Point(f.width(),0),skia.Point(f.width(),f.height()),skia.Point(0,f.height())],[skia.Point(*p) for p in q]);g=.80 if sh[0]!='D' else .86
        if al>0:c.save();c.concat(M);c.drawImage(f,0,0,CB_,skia.Paint(Alphaf=al,ColorFilter=skia.ColorFilters.Matrix([g,0,0,0,0,0,g,0,0,0,0,0,g,0,0,0,0,0,1,0])));c.restore()
    c.restore()
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);teg=dingin(t)
    if sh[0]!='X':
        z=(z0+(z1-z0)*ease(u/du))*1.045;am=5+9*teg;sx=am*(math.sin(t*1.7)+.6*math.sin(t*2.9+1))*.7;sy=am*(math.sin(t*2.2+2)+.5*math.sin(t*4.1))*.7;rot=.35*math.sin(t*1.1)+.22*math.sin(t*2.3)
        if sh in('D1','E1','E2','C2'):sy+=7*math.sin(t*2*math.pi/2.4)          # napas
        
        v=t-PUNCAK
        if 0<=v<1.2:z*=1+.10*math.exp(-9*v);sx+=30*math.exp(-4*v)*math.sin(t*97);sy+=34*math.exp(-4*v)*math.cos(t*83)
        if sh=='C2' and u<1.2:sx+=8*math.sin(t*23)*(1-u/1.2)
        if sh=='C3':sx+=16*math.exp(-5*u)*math.sin(t*80)
        if sh in('G1','G2'):sx=sy=rot=0;z=1.0+.0*u
        c.save();c.saveLayer(None,skia.Paint(ColorFilter=warna(t)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
        if sh in('T0','T1'):
            f=foto('F5');k=max(W/f.width(),H/f.height());q=ease(u/du);zz,cx,cy=(1.0+.05*q,.5,.5) if sh=='T0' else (1.25+1.05*ease(u/1.9),*[a+(b-a)*ease(u/1.9) for a,b in zip((.5,.5),PST['B5'][:2])]);ww,hh=f.width()*k*zz,f.height()*k*zz;x=min(0,max(W-ww,540-cx*ww));y=min(0,max(H-hh,900-cy*hh));c.drawImageRect(f,skia.Rect.MakeXYWH(x,y,ww,hh),CB_)
        elif sh=='A2b' or sh in DIAMK and sh not in('D2','D3'):halaman_(c,sh,u,du,t)
        else:
            im=gb(sh,int(u*24+1e-4))
            if im:
                if sh in('D2','D3'):q=ease(u/du);zz=1+(.45 if sh=='D2' else .12)*q;c.translate(540,960);c.scale(zz,zz);c.translate(-540,-960)
                c.drawImageRect(im,skia.Rect.MakeWH(W,H),CB_ if not os.environ.get('CPT') else LN)
        c.restore();c.restore()
        kabut2(c,t,(.055+.085*teg)*(1.25 if sh[0]=='E' else 1 if sh[0] not in 'T' else .5),(150,165,180) if teg>.3 else (190,165,130))
        if sh in('G1','G2'):   # dibatasi tepi foto + pantulan kaca
            c.drawPath(_ring(),P_(0xFFCFC6AE));[c.drawLine(*p,skia.Paint(Color=0x50000000,StrokeWidth=5,AntiAlias=True)) for p in((46,60,1034,60),(46,60,46,1860))];pth=skia.Path();x=-300+260*math.sin(t*.35);pth.moveTo(x,1860);pth.lineTo(x+330,1860);pth.lineTo(x+1130,60);pth.lineTo(x+800,60);pth.close();c.save();c.clipRect(skia.Rect(46,60,1034,1860));c.drawPath(pth,skia.Paint(AntiAlias=True,Color=0x10FFFFFF,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,22)))
            for a_,b_ in((KMT,.9),(KNT,1.2)):   # telapak menekan kaca: bekas embun
                v=t-a_
                if 0<v<b_+2.5:
                    for m,(hx,hy) in((-1,(290,1390)),(1,(790,1430))):telapak(c,hx,hy,m,.26*ease(v/.12)*(1-ease((v-b_)/2.4)))
            c.restore()
    vg=.62+.30*teg;c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,930),1230,[0,skia.Color(0,0,0,int(70*vg)),skia.Color(0,0,0,int(255*vg))],[.30,.62,1])))
    if sh[0]!='X':
        for a in(TJB,):pass
        c.drawImageRect(gren((n//2)%8),skia.Rect.MakeWH(W,H),LN,skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.30+.25*teg))
    k=lensa(sh,ts,u,du)
    if k>0:
        for m in(-1,1):
            p=skia.Path();y=960+m*(1-k)*1250;p.moveTo(-50,y-m*0);p.quadTo(540,y+m*230*(1-k),1130,y);p.lineTo(1130,960+m*1400);p.lineTo(-50,960+m*1400);p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,34)))
    for a in FL:
        if 0<=t-a<.55:c.drawColor(skia.Color(255,250,240,int(255*math.exp(-9*(t-a)))))
    if sh=='C2' and u>du-.35 or sh=='E1' and u<.0:pass
    if sh=='X0':
        v=u-.6
        if v>0:al=ease(v/1.2)*(1-ease((u-du+.4)/.35));tulis(c,'FOTO',540,800+4*math.sin(t*2),190,0xFFFFFFFF,.5,0,al);tulis(c,'ULANG TAHUN',540,950+4*math.sin(t*2),128,AKSEN,.5,0,al*(1 if int(t*31)%19 else .45))
    if sh=='X4':
        v=u-.05;k=.9+.1*spring(v);c.save();c.translate(540,760);c.scale(k,k);tulis(c,'Ada yang NGADEP',0,0,98,0xFFFFFFFF,.5,0,ease(v/.2));tulis(c,'BELAKANG',0,130,132,AKSEN,.5,0,ease(v/.2));tulis(c,'di album lama lu?',0,240,86,0xFFFFFFFF,.5,0,ease(v/.2));tulis(c,'Cek, terus komen di bawah',0,345,56,0xFFB9C2CC,.5,0,ease((v-.5)/.3));c.restore();v=u-1.0
        if v>0:sc=spring(v);on=v>.9;c.save();c.translate(540,1330);c.scale(sc,sc);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-270,-66,540,132),66,66),P_(0xFF3A3F47 if on else 0xFFE5152B));tulis(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,64,0xFFFFFFFF,.5,0);c.restore()
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=104 if any(q[1] for q in ws) else 94;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1575 if sh=='A6' else 1440);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.76+.24*sp-.06*out;c.save();c.translate(X+w_/2,20*(1-min(1,sp))-12*out);c.scale(sc,sc);y=size*.35;c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF0E0E10,Style=skia.Paint.kStroke_Style,StrokeWidth=17,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,P_(AKSEN if q[1] else 0xFFFFFFFF));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
@functools.lru_cache(1)
def _ring():p=skia.Path();p.addRect(skia.Rect(-5,-5,1085,1925));p.addRect(skia.Rect(46,60,1034,1860));p.setFillType(skia.PathFillType.kEvenOdd);return p
def telapak(c,x,y,m,al):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(205,215,222,int(255*al)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9));c.save();c.translate(x,y);c.scale(m,1);c.saveLayer(None,skia.Paint());c.drawOval(skia.Rect(-85,-60,85,115),p)
    for a,l,o in((-28,250,-62),(-10,300,-24),(5,290,18),(20,240,56)):c.save();c.translate(o,-30);c.rotate(a);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-19,-l,19,0),19,19),p);c.restore()
    c.save();c.translate(-70,30);c.rotate(-68);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-20,-175,20,0),20,20),p);c.restore();c.restore();c.restore()
KMT,KNT=[next(s for k,s in KL if k==q) for q in('KM','KN')]
if __name__=='__main__' and len(sys.argv)>3:   # cek: gabung.py x lembar.png t1,t2,...
    import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((360,640)) for q in sys.argv[3].split(',')];m=int(os.environ.get('KOL','7'));o=I.new('RGB',(360*m,640*math.ceil(len(L)/m)));[o.paste(a,(360*(i%m),640*(i//m))) for i,a in enumerate(L)];o.save(OUT)
