import skia,math,random
W,H=1510,650;s=skia.Surface(W,H);c=s.getCanvas();A=lambda **k:skia.Paint(AntiAlias=True,**k);C=skia.Color
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(W,H)],[C(214,70,78),C(247,178,170),C(238,130,128),C(196,44,58)],[0,.38,.62,1])))
for k in range(26):   # guilloche
    p=skia.Path()
    for i in range(0,W+8,8):
        y=H/2+(150+k*6)*math.sin(i/W*6.28*2+k*.24)*math.cos(i/W*3.14+k*.05);(p.moveTo if i==0 else p.lineTo)(i,y)
    c.drawPath(p,A(Color=C(170,24,44,70),Style=skia.Paint.kStroke_Style,StrokeWidth=2.2))
for k in range(40):
    a=k*math.pi/20;c.drawOval(skia.Rect.MakeXYWH(330+70*math.cos(a)-95,330+70*math.sin(a)-95,190,190),A(Color=C(255,240,215,75),Style=skia.Paint.kStroke_Style,StrokeWidth=2))
F=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def T(t,x,y,z,col,al=0):
    f=skia.Font(F,z);w=f.measureText(t);c.drawString(t,x-(w/2 if al==1 else w if al==2 else 0),y,f,A(Color=col))
D=C(122,10,28);T('BANK INDONESIA',60,92,50,D);T('REPUBLIK INDONESIA',60,140,28,D);T('100000',58,590,128,D);T('SERATUS RIBU RUPIAH',62,455,40,D);T('100000',1455,95,68,D,2)
def orang(x,y,k,kc):   # dua tokoh berpeci, digambar kartun
    c.save();c.translate(x,y);c.scale(k,k);p=skia.Path();p.moveTo(-190,330);p.cubicTo(-180,170,-90,150,-45,130);p.lineTo(45,130);p.cubicTo(90,150,180,170,190,330);p.close();c.drawPath(p,A(Color=C(120,18,34)))
    p=skia.Path();p.moveTo(-45,120);p.lineTo(0,240);p.lineTo(45,120);p.close();c.drawPath(p,A(Color=C(250,225,212)));p=skia.Path();p.moveTo(-12,165);p.lineTo(12,165);p.lineTo(9,250);p.lineTo(-9,250);p.close();c.drawPath(p,A(Color=C(90,8,22)))
    c.drawRoundRect(skia.Rect.MakeXYWH(-38,70,76,80),20,20,A(Color=C(226,160,146)));c.drawOval(skia.Rect.MakeXYWH(-78,-85,156,200),A(Color=C(240,184,168)));[c.drawOval(skia.Rect.MakeXYWH(q*80-13,-5,26,46),A(Color=C(230,168,152))) for q in(-1,1)]
    p=skia.Path();p.moveTo(-88,-30);p.lineTo(-76,-128);p.quadTo(0,-146,76,-128);p.lineTo(88,-30);p.quadTo(0,-52,-88,-30);p.close();c.drawPath(p,A(Color=C(66,8,20)))
    L=A(Color=C(92,14,28),Style=skia.Paint.kStroke_Style,StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap)
    for q in(-1,1):c.drawLine(q*52,-6,q*20,-10,L);c.drawOval(skia.Rect.MakeXYWH(q*35-8,8,16,12),A(Color=C(80,10,24)));kc and c.drawCircle(q*35,14,24,A(Color=C(92,14,28),Style=skia.Paint.kStroke_Style,StrokeWidth=4))
    p=skia.Path();p.moveTo(0,12);p.lineTo(-9,46);p.lineTo(8,48);c.drawPath(p,A(Color=C(170,90,84),Style=skia.Paint.kStroke_Style,StrokeWidth=5));p=skia.Path();p.moveTo(-26,74);p.quadTo(0,88,26,74);c.drawPath(p,L);c.restore()
orang(790,300,1.12,0);orang(1110,310,1.08,1)
c.drawRect(skia.Rect.MakeXYWH(1330,120,26,530),A(Color=C(205,190,120,210)));[c.drawRect(skia.Rect.MakeXYWH(1330,130+j*60,26,26),A(Color=C(130,20,40,170))) for j in range(9)]
c.drawRect(skia.Rect.MakeXYWH(9,9,W-18,H-18),A(Color=C(255,240,230,220),Style=skia.Paint.kStroke_Style,StrokeWidth=14));s.makeImageSnapshot().save('uang.png')
