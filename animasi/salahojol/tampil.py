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
    if sh=='I2':a=(1.10,1.09,1.0,.86,1.05,.012)
    if sh=='C1':a=(.55,.98,1.0,1.05,1.05,.01)
    if sh in('L2','L3','L4'):a=(1.02,.99,1.0,1.02,1.07,.0)
    return skia.ColorFilters.Matrix(_mat(*a))
def bintang(c,x,y,r,rot,al=1.):
    p=skia.Path()
    for i in range(10):q=r if i%2==0 else r*.46;a=-math.pi/2+i*math.pi/5;(p.lineTo if i else p.moveTo)(q*math.cos(a),q*math.sin(a))
    p.close();c.save();c.translate(x,y);c.rotate(rot);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x80000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF8A5200,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join));c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFC91F,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=6,StrokeJoin=skia.Paint.kRound_Join));c.restore()
def bawah(c,sh,t,u):   # di bawah teks
    if MUN-.02<=t<MUN2:k=min(1,(t-MUN+.02)/.08);garisvhs(c,t,k);ikonmundur(c,540,330,.8+.2*spring(t-MUN),k)
    for a in(MUN2,):
        q=t-a
        if 0<=q<.16:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(150*(1-ease(q/.16))))))
    if sh=='D3' and u>.75:   # tanda tanya
        v=u-.75;s=spring(v);c.save();c.translate(800,440);c.rotate(12+7*math.sin(t*6));c.scale(s,s);tulis(c,'?',0,80,250,0xFFFFCE2E,.5,18);c.restore()
    if sh=='I2':
        for i,q in enumerate(BT):
            v=t-q
            if v>0:s=spring(v);bintang(c,540+190*(i-2),330-(26 if i==2 else 12 if i in(1,3) else 0),84*s*(1+.04*math.sin(t*5+i)),-140*(1-min(1,v/.25))+4*math.sin(t*3+i))
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,800),1150,[0,0x00FFB040,0x46FFA030],[0,.5,1])))
    if t>=KRT and t<LWT+AKH-.25 and sh in('K1','L1'):   # kartu orderan
        v=t-KRT;s=spring(v);o=ease((t-(LWT+AKH-.40))/.15);c.save();c.translate(540,330-420*(1-min(1,s))-500*o);c.rotate(1.2*math.exp(-3*v)*math.sin(v*40));kotak(c,-450,-150,900,330,48,0x60000000);kotak(c,-450,-162,900,330,48,0xFFFDFDFD);kotak(c,-450,-162,900,92,48,0xFF12A64A);c.drawRect(skia.Rect.MakeXYWH(-450,-120,900,50),P_(0xFF12A64A));tulis(c,'ORDERAN MASUK!',0,-94,56,0xFFFFFFFF,.5)
        c.drawCircle(-345,45,70,P_(0xFFFFA82E));c.drawCircle(-345,24,25,P_(0xFFFFFFFF));c.save();c.clipRect(skia.Rect.MakeXYWH(-415,50,140,54));c.drawCircle(-345,102,46,P_(0xFFFFFFFF));c.restore();tulis(c,'Penumpang',-245,18,42,0xFF6A7280);tulis(c,'Kamu',-245,102,86,0xFF10131A);c.restore()
