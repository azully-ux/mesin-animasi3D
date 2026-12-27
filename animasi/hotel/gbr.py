import skia,math
C=skia.Color;A=lambda **k:skia.Paint(AntiAlias=True,**k);F=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def T(c,t,x,y,z,col):f=skia.Font(F,z);c.drawString(t,x-f.measureText(t)/2,y,f,A(Color=col))
def wajah(c,x,y,k,kulit,ibu,kc=0):
    c.save();c.translate(x,y);c.scale(k,k)
    baju=C(196,92,84) if ibu else C(240,165,40);p=skia.Path();p.moveTo(-150,260);p.cubicTo(-140,130,-70,110,0,110);p.cubicTo(70,110,140,130,150,260);p.close();c.drawPath(p,A(Color=baju))
    if ibu:c.drawOval(skia.Rect.MakeXYWH(-102,-112,204,250),A(Color=C(224,150,138)))
    else:c.drawOval(skia.Rect.MakeXYWH(-86,-104,172,150),A(Color=C(34,24,22)));c.drawRoundRect(skia.Rect.MakeXYWH(-26,70,52,60),16,16,A(Color=C(196,138,104)))
    c.drawOval(skia.Rect.MakeXYWH(-70,-72,140,170),A(Color=kulit));L=A(Color=C(60,34,28),Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap)
    for q in(-1,1):
        p=skia.Path();p.moveTo(q*34-14,10);p.quadTo(q*34,-6,q*34+14,10);c.drawPath(p,L);c.drawCircle(q*44,38,13,A(Color=C(230,120,100,110)))
    p=skia.Path();p.moveTo(-26,46);p.quadTo(0,74,26,46);c.drawPath(p,L);c.restore()
K=C(222,168,132)
s=skia.Surface(620,780);c=s.getCanvas();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,780)],[C(255,226,170),C(246,176,120)])));c.drawCircle(480,170,80,A(Color=C(255,244,214)));wajah(c,235,330,1.35,K,1);wajah(c,420,480,1.05,K,0);s.makeImageSnapshot().save('foto.png')
s=skia.Surface(720,1500);c=s.getCanvas();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1500)],[C(38,52,96),C(16,20,40)])));T(c,'memanggil...',360,200,52,C(190,200,230));T(c,'Ibu',360,340,150,C(255,255,255))
for r,a in((250,40),(215,60)):c.drawCircle(360,680,r,A(Color=C(255,200,150,a)))
c.save();p=skia.Path();p.addCircle(360,680,180);c.clipPath(p,True);c.drawPaint(A(Color=C(255,214,160)));wajah(c,360,660,1.25,K,1);c.restore()
for x,col,rt in((190,C(232,58,54),135),(530,C(46,196,92),0)):
    c.drawCircle(x,1230,96,A(Color=col));c.save();c.translate(x,1230);c.rotate(rt);p=skia.Path();p.moveTo(-34,-38);p.quadTo(-44,34,38,38);c.drawPath(p,A(Color=C(255,255,255),Style=skia.Paint.kStroke_Style,StrokeWidth=20,StrokeCap=skia.Paint.kRound_Cap));c.restore()
s.makeImageSnapshot().save('hp.png')
