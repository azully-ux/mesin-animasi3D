import skia,math
def buat(n,dasar,f):
    s=skia.Surface(2048,1024);c=s.getCanvas();c.clear(skia.Color(*dasar))
    for i in(0,1):c.save();c.translate(1024*i,0);c.clipRect(skia.Rect(0,0,1024,1024));f(c,i);c.restore()
    s.makeImageSnapshot().save('baju/'+n+'.png',skia.kPNG)
P=lambda *k:skia.Paint(AntiAlias=True,Color=skia.Color(*k));T=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def tl(c,s,x,y,z,p):f=skia.Font(T,z);c.drawString(s,x-f.measureText(s)/2,y,f,p)
def riki(c,i):
    for y in(560,700):c.drawRect(skia.Rect(0,y,1024,y+58),P(245,240,232))
    if i==0:
        q=skia.Path();[(q.moveTo if k==0 else q.lineTo)(512+(105 if k%2==0 else 45)*math.sin(k*math.pi/5),400-(105 if k%2==0 else 45)*math.cos(k*math.pi/5)) for k in range(10)];q.close();c.drawPath(q,P(245,240,232))
def tio(c,i):
    for y in range(120,1024,170):c.drawRect(skia.Rect(0,y,1024,y+70),P(232,240,226))
def dika(c,i):
    for x in range(-40,1100,176):c.drawRect(skia.Rect(x,0,x+84,1024),P(240,246,250))
    tl(c,'10',512,560 if i else 480,330 if i else 190,P(18,30,80))
    if i:tl(c,'DIKA',512,250,110,P(18,30,80))
def ucup(c,i):
    if i:return
    g=P(120,225,190);d=P(40,30,60);c.drawOval(skia.Rect(380,430,620,640),g);c.drawOval(skia.Rect(540,330,700,470),g);[c.drawRoundRect(skia.Rect(x,600,x+52,700),20,20,g) for x in(430,530)];q=skia.Path();q.moveTo(400,560);q.quadTo(280,560,290,440);q.quadTo(340,520,420,480);q.close();c.drawPath(q,g);c.drawCircle(640,385,13,d)
    for k in range(5):q=skia.Path();x=400+k*42;y=440-20*math.sin(k*.8);q.moveTo(x,y+14);q.lineTo(x+20,y-34);q.lineTo(x+42,y+10);q.close();c.drawPath(q,P(255,120,150))
def gede(c,i):
    if i:return
    g=P(150,165,185);w=P(235,240,245);c.drawRect(skia.Rect(494,0,530,1024),P(196,212,228));[c.drawCircle(512,y,8,w) for y in range(180,1000,130)];c.drawRoundRect(skia.Rect(610,330,740,480),12,12,P(176,196,216))
    q=P(200,40,40);q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(16);c.drawLine(410,60,500,520,q);c.drawLine(614,60,524,520,q);c.drawRoundRect(skia.Rect(452,510,572,680),10,10,w);c.drawRect(skia.Rect(482,540,542,610),P(90,130,180));c.drawRect(skia.Rect(472,630,552,642),g)
buat('gede',(178,200,222),gede);buat('riki',(204,30,34),riki);buat('tio',(28,140,72),tio);buat('dika',(40,150,225),dika);buat('ucup',(122,72,176),ucup)
