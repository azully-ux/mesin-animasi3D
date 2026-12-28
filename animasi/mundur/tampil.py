# ---------- lapisan di atas gambar ----------
TX2=TF
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def kotak(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),P_(col))
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=0,garis=0,al=1.):
    f=skia.Font(TX2,sz);w=f.measureText(s);x-=w*rata;al<1 and c.saveLayerAlpha(None,int(255*max(0,al)))
    if garis:c.drawString(s,x,y+4,f,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,x,y,f,P_(col));al<1 and c.restore();return w
def ikonmundur(c,x,y,s,al):
    c.saveLayerAlpha(None,int(255*max(0,min(1,al))));c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,80,P_(0xC815110F))
    for a in(-38,4):p=skia.Path();p.moveTo(-a,-34);p.lineTo(-(a+40),0);p.lineTo(-a,34);p.close();c.drawPath(p,P_(0xFFFFFFFF))
    c.restore();c.restore()
def garisvhs(c,t,k):
    r=np.random.default_rng(int(t*30))
    for i in range(int(16*k)):y=r.uniform(0,1920);c.drawRect(skia.Rect.MakeXYWH(r.uniform(-300,500),y,r.uniform(300,1200),r.uniform(2,9)),skia.Paint(Color=skia.Color(255,255,255,int(r.uniform(20,95)*k))))
    y=(t*2600)%2300-200;c.drawRect(skia.Rect.MakeXYWH(0,y,1080,90),skia.Paint(Color=skia.Color(255,255,255,int(28*k))))
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
def warna(sh,t):
    a=(1.16,1.02,1.0,.98,1.07,.0)
    if sh=='C1':a=(.55,.98,1.0,1.05,1.05,.01)
    if sh[0]=='L':a=(1.02,.99,1.0,1.02,1.07,.0)
    return skia.ColorFilters.Matrix(_mat(*a))
def bintang(c,x,y,r,rot,al=1.):
    p=skia.Path()
    for i in range(10):q=r if i%2==0 else r*.46;a=-math.pi/2+i*math.pi/5;(p.lineTo if i else p.moveTo)(q*math.cos(a),q*math.sin(a))
    p.close();c.save();c.translate(x,y);c.rotate(rot);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x80000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF8A5200,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join));c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFC91F,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=6,StrokeJoin=skia.Paint.kRound_Join));c.restore()
def bawah(c,sh,t,u,ts_=None):   # di bawah teks
    ts_=CBT
    if MUN-.02<=t<MUN2:k=min(1,(t-MUN+.02)/.08);garisvhs(c,t,k);ikonmundur(c,540,330,.8+.2*spring(t-MUN),k)
    for a in(MUN2,):
        q=t-a
        if 0<=q<.16:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(150*(1-ease(q/.16))))))
    def tanya(v,x,y,sz=250):
        if v>0:s=spring(v);c.save();c.translate(x,y);c.rotate(12+7*math.sin(t*6+x));c.scale(s,s);tulis(c,'?',0,80,sz,0xFFFFCE2E,.5,18);c.restore()
    if sh=='F2':tanya(u-.55,300,420)
    if sh=='G2':tanya(u-.35,620,400)
    if sh=='A3':   # layar hape yang lagi merekam
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,960),1200,[0,0,0x78000000],[0,.62,1])))
        g=skia.Paint(AntiAlias=True,Color=0xE6FFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap)
        for x,y,a_,b_ in((90,190,1,1),(990,190,-1,1),(90,1730,1,-1),(990,1730,-1,-1)):c.drawLine(x,y,x+110*a_,y,g);c.drawLine(x,y,x,y+110*b_,g)
        if int(t*3)%2==0:c.drawCircle(400,260,24,P_(0xFFFF2D2D))
        tulis(c,'REC 00:07',445,282,66,0xFFFFFFFF)
    if sh=='D1' and u>.95:k=min(1,(u-.95)/.15);garisvhs(c,t,.35*k);ikonmundur(c,540,330,.8+.2*spring(u-.95),k)
    if sh=='H2':   # bintang lima dicabut satu-satu
        for i in range(5):
            v=t-ts_[4-i];x=540+190*(i-2);y=350-(26 if i==2 else 12 if i in(1,3) else 0)
            if v<0:bintang(c,x,y,84*(1+.03*math.sin(t*5+i)),4*math.sin(t*3+i))
            elif v<.6:bintang(c,x+260*v*(1 if i%2 else -1),y-900*v+3400*v*v,84*(1-v*.5),500*v)
            if v>=0:p=skia.Paint(AntiAlias=True,Color=0x90FFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=7);c.drawCircle(x,y,34*min(1,v/.12),p)
