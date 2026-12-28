"""Gambar baju: python3 gambar.py -> gbr/*.png (kiri=depan, kanan=belakang)"""
import skia,math
def P(*k,s=0):
    q=skia.Paint(AntiAlias=True,Color=skia.Color(*k))
    if s:q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(s);q.setStrokeCap(skia.Paint.kRound_Cap)
    return q
def buat(n,dasar,f):
    s=skia.Surface(2048,1024);c=s.getCanvas();c.clear(skia.Color(*dasar))
    for i in(0,1):c.save();c.translate(1024*i,0);c.clipRect(skia.Rect(0,0,1024,1024));f(c,i);c.restore()
    s.makeImageSnapshot().save('gbr/'+n+'.png',skia.kPNG)
def arka(c,i):   # perahu kertas putih
    for y in(930,):c.drawRect(skia.Rect(0,y,1024,y+30),P(240,246,252))
    if i:return
    def pl(L,p):q=skia.Path();q.moveTo(*L[0]);[q.lineTo(*a) for a in L[1:]];q.close();c.drawPath(q,p)
    pl([(512,330),(610,500),(414,500)],P(250,250,248));pl([(512,330),(610,500),(512,500)],P(214,226,240));pl([(330,470),(420,500),(604,500),(694,470),(620,590),(404,590)],P(250,250,248));pl([(512,500),(604,500),(694,470),(620,590),(512,590)],P(224,234,246))
    q=skia.Path();q.moveTo(330,640);[q.quadTo(330+45*(2*k+1),(615 if k%2 else 665),330+90*(k+1),640) for k in range(4)];c.drawPath(q,P(250,250,248,s=14))
def kotak(c,i):   # kemeja kotak bapak: marun
    for x in range(0,1100,150):c.drawRect(skia.Rect(x,0,x+62,1024),P(60,14,20,130));c.drawRect(skia.Rect(x+100,0,x+110,1024),P(236,214,184,150))
    for y in range(0,1100,150):c.drawRect(skia.Rect(0,y,1024,y+62),P(60,14,20,130));c.drawRect(skia.Rect(0,y+100,1024,y+110),P(236,214,184,150))
    if i==0:
        c.drawRect(skia.Rect(490,0,534,1024),P(120,34,38));[c.drawCircle(512,y,11,P(238,226,206)) for y in range(150,1000,140)];c.drawRoundRect(skia.Rect(600,330,730,480),10,10,P(120,34,38));c.drawLine(600,360,730,360,P(60,14,20,s=5))
def rompi(c,i):   # rompi pelampung oranye
    for x in(0,170,340,684,854):c.drawRect(skia.Rect(x,0,x+8,1024),P(150,50,10))
    for y in(430,700):c.drawRect(skia.Rect(0,y,1024,y+58),P(226,230,226));c.drawRect(skia.Rect(0,y-12,1024,y),P(40,40,44));c.drawRect(skia.Rect(0,y+58,1024,y+70),P(40,40,44))
    if i==0:c.drawRect(skia.Rect(500,0,524,1024),P(40,40,44));[c.drawRoundRect(skia.Rect(462,y,562,y+36),8,8,P(26,26,30)) for y in(440,710)]
buat('arka',(66,158,238),arka);buat('kotak',(150,42,44),kotak);buat('rompi',(238,92,20),rompi)
s=skia.Surface(1024,1024);c=s.getCanvas();c.clear(0);q=skia.Path();L=[(370,70),(430,40),(594,40),(654,70),(1000,300),(880,470),(740,390),(750,980),(274,980),(284,390),(144,470),(24,300)];q.moveTo(*L[0]);[q.lineTo(*a) for a in L[1:]];q.close();c.save();c.clipPath(q,True);c.clear(skia.Color(150,42,44));kotak(c,0);[c.drawLine(a,60,a+30,980,P(40,8,12,60,s=26)) for a in(300,420,600,710)];c.drawPath(q,P(60,14,20,s=16));c.restore();s.makeImageSnapshot().save('gbr/kemeja.png',skia.kPNG)
def sprei(n,d,a,b,k):
    s=skia.Surface(1024,1024);c=s.getCanvas();c.clear(skia.Color(*d))
    for y in range(8):
        for x in range(8):
            X=64+x*128+(64 if y%2 else 0);Y=64+y*128
            if k=='bunga':[c.drawCircle(X+26*math.cos(i*1.257),Y+26*math.sin(i*1.257),17,P(*a)) for i in range(5)];c.drawCircle(X,Y,13,P(*b))
            else:c.save();c.translate(X,Y);c.rotate(45);c.drawRect(skia.Rect(-34,-34,34,34),P(*a));c.drawRect(skia.Rect(-15,-15,15,15),P(*b));c.restore()
    c.drawRect(skia.Rect(12,12,1012,1012),P(*b,s=14));s.makeImageSnapshot().save('gbr/'+n+'.png',skia.kPNG)
sprei('sprei1',(246,238,224),(222,120,128),(150,60,70),'bunga');sprei('sprei2',(240,226,200),(170,84,48),(94,44,28),'batik');sprei('sprei3',(226,236,222),(96,150,108),(48,96,70),'bunga')
