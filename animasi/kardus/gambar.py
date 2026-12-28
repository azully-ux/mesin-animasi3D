"""Gambar baju & kertas: python3 gambar.py -> gbr/*.png (baju: kiri=depan, kanan=belakang)"""
import skia,math,os
os.chdir('/home/user/animasi/kardus');TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
def P(*k,s=0):
    q=skia.Paint(AntiAlias=True,Color=skia.Color(*k))
    if s:q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(s);q.setStrokeCap(skia.Paint.kRound_Cap)
    return q
def tl(c,s,x,y,k,p,T=TF):f=skia.Font(T,k);c.drawString(s,x-f.measureText(s)/2,y,f,p)
def buat(n,dasar,f):
    s=skia.Surface(2048,1024);c=s.getCanvas();c.clear(skia.Color(*dasar))
    for i in(0,1):c.save();c.translate(1024*i,0);c.clipRect(skia.Rect(0,0,1024,1024));f(c,i);c.restore()
    s.makeImageSnapshot().save('gbr/'+n+'.png',skia.kPNG)
def nara(c,i):   # awan putih senyum
    if i:return
    w=P(250,251,253);[c.drawCircle(x,y,r,w) for x,y,r in((420,560,74),(505,505,100),(600,555,82))];c.drawRoundRect(skia.Rect(350,548,680,636),44,44,w);k=P(60,72,96);[c.drawCircle(x,556,11,k) for x in(478,548)];c.drawArc(skia.Rect(488,556,538,596),20,140,False,P(60,72,96,s=8));[c.drawCircle(x,584,15,P(255,170,176)) for x in(446,580)]
def napi(c,i):
    if i:tl(c,'TAHANAN',512,420,118,P(38,26,22));return
    c.drawLine(512,0,512,1024,P(150,54,14,s=7));c.drawRoundRect(skia.Rect(590,300,740,372),8,8,P(240,232,214));tl(c,'0417',665,356,52,P(38,26,22))
def sipir(c,i):
    if i:tl(c,'PETUGAS',512,400,104,P(238,226,190));return
    c.drawRect(skia.Rect(494,0,530,1024),P(98,86,56));[c.drawCircle(512,y,10,P(224,200,130)) for y in range(170,1000,130)]
    for x in(290,600):c.drawRoundRect(skia.Rect(x,330,x+140,480),10,10,P(104,92,60));c.drawRect(skia.Rect(x,330,x+140,366),P(88,76,48));c.drawCircle(x+70,366,8,P(224,200,130))
    c.drawRoundRect(skia.Rect(606,280,734,318),6,6,P(30,28,26));c.drawRect(skia.Rect(0,880,1024,950),P(28,24,20));c.drawRoundRect(skia.Rect(462,872,562,958),10,10,P(214,184,96))
def toga(c,i):   # jubah pengacara hitam, dalaman biru langit
    if i:return
    q=skia.Path();q.moveTo(330,0);q.lineTo(512,640);q.lineTo(694,0);q.close();c.drawPath(q,P(66,158,238));c.drawPath(q,P(50,50,58,s=16))
    for x in(484,524):c.drawRoundRect(skia.Rect(x-20,120,x+16,420),6,6,P(250,250,250))
    c.drawLine(512,640,512,1024,P(46,46,54,s=9))
def kantor(c,i):c.drawLine(512,0,512,1024,P(70,92,70,s=8)) if not i else None
buat('nara',(66,158,238),nara);buat('napi',(208,86,28),napi);buat('sipir',(122,108,70),sipir);buat('toga',(20,20,24),toga);buat('kantor',(104,130,100),kantor)
F2=skia.Typeface('DejaVu Serif');F2B=skia.Typeface('DejaVu Serif',skia.FontStyle.Bold())
def kertas(n,judul,isi,dasar,tt=None,kusut=0,cap=None):
    s=skia.Surface(900,1270);c=s.getCanvas();c.clear(skia.Color(*dasar))
    tl(c,judul,450,170,62,P(30,28,30),F2B);c.drawLine(110,205,790,205,P(30,28,30,s=5))
    y=330
    for j,(t,k,b) in enumerate(isi):
        if t=='-':[c.drawLine(110,y+34*q,(790 if q<b-1 else 520),y+34*q,P(120,116,116,s=9)) for q in range(b)];y+=34*b+30
        else:tl(c,t,450,y+k*.7,k,P(22,20,24),F2B);y+=k*1.45
    if tt:q=skia.Path();q.moveTo(560,1110);[q.quadTo(575+34*k,1040+30*(k%2),590+34*k,1110-10*(k%3)) for k in range(5)];c.drawPath(q,P(24,40,120,s=8));c.drawLine(530,1150,800,1150,P(60,58,60,s=4))
    if cap:c.save();c.translate(280,1060);c.rotate(-14);c.drawCircle(0,0,104,P(*cap,200,s=12));c.drawCircle(0,0,78,P(*cap,200,s=5));tl(c,'SAH',0,22,62,P(*cap,220));c.restore()
    if kusut:
        for a,b,d in((0,420,1),(0,846,1),(450,0,0)):
            for w,al in((26,10),(9,26),(3,60)):c.drawLine(a,b,900 if d else 450,b if d else 1270,P(80,60,30,al,s=w))
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((450,635),900,[0,skia.Color(120,80,30,90)],[.5,1])))
    s.makeImageSnapshot().save('gbr/'+n+'.png',skia.kPNG)
kertas('ngaku','SURAT PERNYATAAN',[('-',0,2),('SAYA',120,0),('MENGAKU',120,0),('MENCURI',120,0),('-',0,3)],(236,226,200),tt=1,kusut=1)
kertas('putusan','PUTUSAN',[('-',0,3),('TIDAK',124,0),('BERSALAH',124,0),('-',0,3)],(250,249,245),tt=1,cap=(190,30,40))
s=skia.Surface(1300,900);c=s.getCanvas();c.clear(skia.Color(250,244,228))   # buku belajar baca
for k,(a,b) in enumerate((('BA','PAK'),('BU','KU'))):
    x=325+650*k;tl(c,a+(' - ' )+b,x,300,130,P(30,30,36));tl(c,a+b,x,520,150,P(196,60,48) if k==0 else P(46,120,70));[c.drawLine(x-230,y,x+230,y,P(170,160,140,s=7)) for y in(620,690,760)]
c.drawRect(skia.Rect(640,0,660,900),P(170,150,120,120));s.makeImageSnapshot().save('gbr/buku.png',skia.kPNG)
s=skia.Surface(1024,800);c=s.getCanvas();c.clear(skia.Color(186,132,78))   # sisi kardus
for y in range(0,800,16):c.drawLine(0,y,1024,y,P(150,100,54,26,s=5))
tl(c,'ROTI',512,430,300,P(120,44,26));tl(c,'jangan dibanting',512,560,74,P(120,44,26));c.drawRoundRect(skia.Rect(70,110,954,640),30,30,P(120,44,26,s=14));s.makeImageSnapshot().save('gbr/roti.png',skia.kPNG)
