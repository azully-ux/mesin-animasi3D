"""gambar motif: tegel kunci, kain batik parang, kertas dinding, potret tua, kaca patri"""
import skia,numpy as np,math
P=lambda c,**k:skia.Paint(AntiAlias=True,Color=c,**k);ST=dict(Style=skia.Paint.kStroke_Style)
def noda(s,f,k=14,sd=0):
    a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(float);h,w=a.shape[:2];r=np.random.default_rng(sd);import cv2;g=sum(cv2.resize(r.normal(size=(2**i,2**i)),(w,h),interpolation=cv2.INTER_CUBIC)/(i-3) for i in(4,5,6,7,8));a[...,:3]=np.clip(a[...,:3]+g[...,None]*k*.35,0,255);skia.Image.fromarray(a.astype(np.uint8)).save(f,skia.kPNG)
# tegel 2x2
s=skia.Surface(1024,1024);c=s.getCanvas();c.clear(0xFFB9A98A)
for ix in(0,1):
    for iy in(0,1):
        c.save();c.translate(256+512*ix,256+512*iy);c.drawRect(skia.Rect(-254,-254,254,254),P(0xFFC4B594))
        for q in range(4):
            c.save();c.rotate(90*q);p=skia.Path();p.moveTo(-254,-254);p.lineTo(-90,-254);p.quadTo(-110,-110,-254,-90);p.close();c.drawPath(p,P(0xFF4A2620));p=skia.Path();p.moveTo(-254,-254);p.lineTo(-150,-254);p.quadTo(-165,-165,-254,-150);p.close();c.drawPath(p,P(0xFFB58A3C))
            p=skia.Path();p.moveTo(0,0);p.quadTo(70,-90,0,-210);p.quadTo(-70,-90,0,0);c.drawPath(p,P(0xFF23483F));p=skia.Path();p.moveTo(0,-30);p.quadTo(28,-95,0,-165);p.quadTo(-28,-95,0,-30);c.drawPath(p,P(0xFFC4B594));c.rotate(45);p=skia.Path();p.moveTo(0,0);p.quadTo(34,-80,0,-150);p.quadTo(-34,-80,0,0);c.drawPath(p,P(0xFF6B2C24));c.restore()
        c.drawCircle(0,0,30,P(0xFFB58A3C));c.drawCircle(0,0,14,P(0xFF4A2620));c.restore()
[c.drawLine(x,0,x,1024,P(0xFF3A332A,StrokeWidth=7,**ST)) or c.drawLine(0,x,1024,x,P(0xFF3A332A,StrokeWidth=7,**ST)) for x in(0,512,1024)];noda(s,'motif/tegel.png',16)
# parang
s=skia.Surface(512,512);c=s.getCanvas();c.clear(0xFF2A1710)
for k in range(-8,16):
    c.save();c.translate(k*64,0);c.skew(-1,0)
    c.drawRect(skia.Rect(-3,-10,5,530),P(0xFFB08A52))
    for j in range(-1,9):p=skia.Path();y=j*64;p.moveTo(10,y);p.cubicTo(60,y+4,56,y+44,24,y+40);p.cubicTo(44,y+34,40,y+16,10,y+22);p.close();c.drawPath(p,P(0xFF9C6E38));c.drawCircle(36,y+52,4.5,P(0xFFC9A66B))
    c.restore()
noda(s,'motif/parang.png',12)
# kertas dinding damask
s=skia.Surface(512,768);c=s.getCanvas();c.clear(0xFF27332F)
for ox,oy in((256,192),(0,576),(512,576)):
    for m in(-1,1):
        c.save();c.translate(ox,oy);c.scale(m,1)
        for a,b,g in((0,-170,60),(0,150,70)):p=skia.Path();p.moveTo(0,a);p.quadTo(g,(a+b)/2,0,b);c.drawPath(p,P(0xFF3B4B44))
        for y,r in((-90,64),(0,88),(80,58)):p=skia.Path();p.moveTo(0,y+30);p.cubicTo(r,y+30,r*1.7,y-26,r*.9,y-56);p.cubicTo(r*1.1,y-14,r*.4,y,0,y+4);c.drawPath(p,P(0xFF43554D));c.drawCircle(r*1.18,y-50,9,P(0xFF55675C))
        c.restore()
noda(s,'motif/dinding.png',10)
# potret tua tanpa muka jelas
for i in range(4):
    s=skia.Surface(384,512);c=s.getCanvas();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((192,200),360,[0xFF8E7A58,0xFF2A2218])));w=[120,105,130,96][i];p=skia.Path();p.moveTo(192-w,512);p.cubicTo(192-w,330,150,320,192,320);p.cubicTo(234,320,192+w,330,192+w,512);bl=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5);c.drawPath(p,P([0xFF1C1712,0xFFB7A588,0xFF221A14,0xFF9A8768][i],MaskFilter=bl));c.drawRect(skia.Rect(172,280,212,335),P(0xFF8A7252,MaskFilter=bl));c.drawOval(skia.Rect(140,150,244,298),P(0xFF9C8460,MaskFilter=bl));c.drawArc(skia.Rect(132,136,252,280),180,180,True,P(0xFF15110D,MaskFilter=bl))
    if i%2:c.drawCircle(192,140,34,P(0xFF15110D,MaskFilter=bl))
    for x in(168,216):c.drawOval(skia.Rect(x-13,208,x+13,226),P(0xC01A130D,MaskFilter=bl))
    noda(s,f'motif/potret{i}.png',18,i)
# kaca patri
s=skia.Surface(1024,512);c=s.getCanvas();c.clear(0xFF1C3A38);C=[0xFF8A2A22,0xFFB98528,0xFF2E6153,0xFF27506B]
for i in range(12):a0=math.pi+math.pi*i/12;p=skia.Path();p.moveTo(512,512);[p.lineTo(512+520*math.cos(a0+math.pi/12*u),512+500*math.sin(a0+math.pi/12*u)) for u in(0,.5,1)];p.close();c.drawPath(p,P(C[i%4]));c.drawPath(p,P(0xFF0C0B0A,StrokeWidth=9,**ST))
for r,k in((330,1),(170,3)):
    for i in range(12):
        if (i+k)%2:continue
        a0=math.pi+math.pi*i/12;c.drawCircle(512+r*math.cos(a0+math.pi/24),512+r*math.sin(a0+math.pi/24),30,P(C[(i+k)%4]));c.drawCircle(512+r*math.cos(a0+math.pi/24),512+r*math.sin(a0+math.pi/24),30,P(0xFF0C0B0A,StrokeWidth=7,**ST))
s.makeImageSnapshot().save('motif/patri.png',skia.kPNG)
