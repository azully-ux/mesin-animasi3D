import functools,cv2;cv2.setNumThreads(1)
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));spring=lambda u:0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u);CB_=skia.SamplingOptions(skia.CubicResampler.CatmullRom());LN=skia.SamplingOptions(skia.FilterMode.kLinear)
MT=os.environ.get('MT','akhir')
@functools.lru_cache(3)
def gb(sh,f):
    f=min(f,N.get(sh,1)-1)
    while f>0 and not os.path.exists(HERE+f'{MT}/{sh}_{f:04d}.png'):f-=1
    p=HERE+f'{MT}/{sh}_{f:04d}.png';return load(p).makeRasterImage() if os.path.exists(p) else None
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
HNG=(1.10,1.05,1.0,.95,1.05,.0);DNG=(.84,.95,1.0,1.05,1.0,.0)   # hangat pasar malam -> dingin
def dingin(t):return float(np.interp(t,[0,X_('A1')-.1,X_('A1'),X_('A4'),X_('B4'),JLN,X_('D1'),X_('E1'),RMH,RMH+.1,X_('H1'),X_('H3')],[.8,.8,0,.15,.5,.45,.7,1,1,.35,.55,1]))
@functools.lru_cache(64)
def _gam(k):return skia.TableColorFilter.Make([min(255,round(255*(i/255)**k)) for i in range(256)])
def warna(t):q=dingin(t);return skia.ColorFilters.Compose(skia.ColorFilters.Matrix(_mat(*[a+(b-a)*q for a,b in zip(HNG,DNG)])),_gam(round(1-.20*q,2)))   # bayangan diangkat supaya tetap kebaca di HP
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=.5,garis=14,al=1.):
    f=skia.Font(TF,sz);w=f.measureText(s);x-=w*rata
    if al<=0:return w
    al<1 and c.saveLayerAlpha(None,int(255*al))
    if garis:c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF0B0B0D,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,x,y,f,P_(col));al<1 and c.restore();return w
# titik yang didekati waktu zoom (0..1)
PST={'A2':(.5,.52),'A4':(.5,.46),'B1':(.5,.40),'B2':(.5,.36),'B3':(.5,.45),'C2':(.55,.45),'D2':(.74,.50),'E1':(.44,.42),'E3':(.44,.42),'E5':(.44,.41),'F1':(.47,.43),'G2':(.40,.42),'H2':(.62,.45),'H3':(.55,.6),'H4':(.64,.48),'H5':(.74,.47)}
JLN_=('A1','A3','C1','F2')
def kedip2(sh,ts,u,du):
    k=0
    if sh in('D3',) and u<.12:k=1-u/.12
    if sh in('H2',):
        for b in(1.9,5.6):k=max(k,1-abs(u-b)/.09)
    if sh=='C2':k=max(k,1-abs(u-2.9)/.085)
    if sh=='G2':k=max(k,1-abs(u-3.1)/.085)
    if sh=='D1' and u<.0:k=1
    return max(0,k)
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);teg=dingin(t)
    if sh[0]!='X':
        k=ease(u/du) if sh!='D2' else ease((u-WK['lihat2']-.3)/(du-WK['lihat2']-1.2));z=(z0+(z1-z0)*k);am=(4+6*teg) if sh not in JLN_ else 2;sx=am*(math.sin(t*1.7)+.6*math.sin(t*2.9+1))*.7;sy=am*(math.sin(t*2.2+2)+.5*math.sin(t*4.1))*.7;rot=(.30*math.sin(t*1.1)+.2*math.sin(t*2.3))*(1 if sh not in JLN_ else .4)
        if sh in('D3','E3','E5','G1','H3','H4','H5'):sy+=6*math.sin(t*2*math.pi/2.3)      # napas
        v=t-(X_('E5')+WK['tatap'])
        if 0<=v<.9:z*=1+.06*math.exp(-7*v);sx+=18*math.exp(-6*v)*math.sin(t*97);sy+=20*math.exp(-6*v)*math.cos(t*83)
        z*=1.04;x_,y_=PST.get(sh,(.5,.5));q=0 if z<=1.0401 else min(1,(z/1.04-1)/.35);hx,hy=.5/z,.5/z;cx=.5+(x_-.5)*q;cy=.5+(y_-.5)*q;m=.5-.5/z*1.035;cx=min(.5+max(0,m),max(.5-max(0,m),cx));cy=min(.5+max(0,m),max(.5-max(0,m),cy))
        c.save();c.saveLayer(None,skia.Paint(ColorFilter=warna(t)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-1080*cx,-1920*cy);im=gb(sh,int(u*24+1e-4))
        if im:c.drawImageRect(im,skia.Rect.MakeWH(W,H),CB_)
        c.restore();c.restore()
        if sh[0] not in 'G':kabut2(c,t,{'A':.03,'B':.07,'T':.05,'H':.05}.get(sh[0],.10),(150,165,185) if teg>.3 else (200,165,130))
    vg=.60+.35*teg;c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,930),1230,[0,skia.Color(0,0,0,int(45*vg)),skia.Color(0,0,0,int(205*vg))],[.30,.62,1])))
    if sh[0]!='X':c.drawImageRect(gren((n//2)%8),skia.Rect.MakeWH(W,H),LN,skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.26+.22*teg))
    k=kedip2(sh,ts,u,du)
    if k>0:
        for m in(-1,1):p=skia.Path();y=960+m*(1-k)*1250;p.moveTo(-50,y);p.quadTo(540,y+m*230*(1-k),1130,y);p.lineTo(1130,960+m*1400);p.lineTo(-50,960+m*1400);p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,34)))
    if sh=='T0' and u<.5:c.drawColor(skia.Color(0,0,0,int(255*(1-ease(u/.5)))))
    if sh=='A1' and u<.35:c.drawColor(skia.Color(0,0,0,int(255*(1-ease(u/.35)))))
    if t>=MATI:c.drawColor(0xFF000000)
    if sh=='X0':
        v=u-.35
        if v>0:al=ease(v/.9)*(1-ease((u-du+.45)/.4));d=3*math.sin(t*2);tulis(c,'BALON',540,860+d,210,0xFFFFFFFF,.5,0,al);tulis(c,'PULANG',540,1050+d,210,AKSEN,.5,0,al*ease((v-.55)/.6))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=104 if any(q[1] for q in ws) else 94;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1440);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.76+.24*sp-.06*out;c.save();c.translate(X+w_/2,20*(1-min(1,sp))-12*out);c.scale(sc,sc);y=size*.35;c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF0E0E10,Style=skia.Paint.kStroke_Style,StrokeWidth=17,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,P_(AKSEN if q[1] else 0xFFFFFFFF));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
if __name__=='__main__' and len(sys.argv)>3:   # cek: gabung.py x lembar.png t1,t2,...
    import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((360,640)) for q in sys.argv[3].split(',')];m=int(os.environ.get('KOL','7'));o=I.new('RGB',(360*m,640*math.ceil(len(L)/m)));[o.paste(a,(360*(i%m),640*(i//m))) for i,a in enumerate(L)];o.save(OUT)
