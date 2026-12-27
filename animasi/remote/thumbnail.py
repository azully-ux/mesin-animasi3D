import skia,re,math
P='/home/user/animasi/alat/th/';H='/home/user/animasi/remote/';W,Hh=1080,1920
POLI=[skia.Point(*q) for q in((300,1500),(440,1425),(470,1414),(500,1420),(655,1506),(668,1520),(684,1545),(676,1580),(556,1846),(628,1925),(300,1925))]
s=open(H+'gabung.py').read();ex=next(l for l in s.split('\n') if 'TF=' in l);TF=eval(re.search(r'TF=(skia\.Typeface[^;\n]*)',ex).group(1),{'skia':skia,'HERE':H[:-1]})
def mat_(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return skia.ColorFilters.Matrix(M+[0,0,0,1,0])
S=skia.Surface(W,Hh);c=S.getCanvas();sm=skia.SamplingOptions(skia.CubicResampler.CatmullRom());R=skia.Rect.MakeWH(W,Hh)
def gb(n,f):im=skia.Image.open(P+n);z=1.06;q=skia.Rect.MakeXYWH(-W*(z-1)*.5,-Hh*(z-1)*.8,W*z,Hh*z);c.drawImageRect(im,q,sm,skia.Paint(ColorFilter=f))
gb('H4_0006.png',mat_(1.28,1.12,1.03,.88,1.10,.03));x1,x2=640,470   # garis belah miring
p=skia.Path();p.moveTo(x1,0);p.lineTo(W,0);p.lineTo(W,Hh);p.lineTo(x2,Hh);p.close();c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);gb('H3_0044.png',mat_(.45,.80,.95,1.18,1.16,-.03));c.restore()
for w,al,bl in((40,150,18),(9,255,0)):
    q=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,al),Style=skia.Paint.kStroke_Style,StrokeWidth=w)
    if bl:q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl))
    c.drawLine(x1,-20,x2,Hh+20,q)
# remote di tengah tetap utuh & terang: gambar hangat diulang lembut di atas garis
c.saveLayer(R,None);gb('H4_0006.png',mat_(1.15,1.08,1.03,.96,1.12,.05));m=skia.Paint(BlendMode=skia.BlendMode.kDstIn);pt=skia.Path.Polygon(POLI,True) if 'POLI' in globals() else None
if pt:m.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5));m.setAntiAlias(True);c.saveLayer(R,skia.Paint(BlendMode=skia.BlendMode.kDstIn));m.setBlendMode(skia.BlendMode.kSrcOver);c.drawPath(pt,m);c.restore()
else:c.clear(0)
c.restore()
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0xB0000000,0])))
def tx(t,x,y,sz,col,g):
    f=skia.Font(TF,sz);w=f.measureText(t);x-=w/2
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,x,y,f,q)
tx('JANGAN',540,440,190,0xFFFFFFFF,26);tx('DIPENCET!',540,640,196,0xFFFFCE2E,28)
tx('HARI INI',240,790,64,0xFFFFCE2E,14);tx('BESOK',722,790,64,0xFF9FD0FF,14)
S.makeImageSnapshot().save(H+'thumbnail_PART1.png',skia.kPNG)
