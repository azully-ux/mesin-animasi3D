"""gambar coretan spidol bocah (PNG transparan) -> coretan.png (mobil/tembok), corettas.png, wajah.png"""
import skia,math,random
def pena(col,w):return skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
HT=0xFF14141C;MR=0xFFD81E2C;HJ=0xFF0E8A3A;UG=0xFF7A22B8
R=random.Random(7)
def garis(c,P,col=HT,w=13,tutup=False):
    p=skia.Path();Q=[(x+R.uniform(-4,4),y+R.uniform(-4,4)) for x,y in P];Q=Q+[Q[0]] if tutup else Q;p.moveTo(*Q[0])
    for a,b in zip(Q,Q[1:]):p.quadTo(*a,(a[0]+b[0])/2,(a[1]+b[1])/2)
    p.lineTo(*Q[-1]);c.drawPath(p,pena(col,w))
def bulat(c,x,y,r,col=HT,w=13,ry=None):garis(c,[(x+r*math.cos(i*.42),y+(ry or r)*math.sin(i*.42)) for i in range(17)],col,w)
def dino(c,x,y,s,col=HT,balik=1):
    c.save();c.translate(x,y);c.scale(s*balik,s)
    garis(c,[(-230,40),(-150,20),(-90,-60),(0,-95),(80,-90),(120,-150),(125,-215),(170,-250),(240,-240),(265,-205),(240,-175),(185,-165),(175,-90),(150,10),(95,55),(90,120),(50,120),(45,62),(-30,65),(-35,122),(-75,122),(-80,55),(-150,45),(-230,40)],col,15)
    for i in range(6):u=i/5;X=-120+225*u;Y=-45-55*math.sin(u*2.4);garis(c,[(X-20,Y),(X,Y-46),(X+22,Y-6)],MR if i%2 else HJ,12)
    c.drawCircle(195,-212,9,skia.Paint(AntiAlias=True,Color=col));garis(c,[(205,-190),(225,-182),(250,-196)],col,9);garis(c,[(160,-60),(200,-50),(205,-30)],col,11);c.restore()
def matahari(c,x,y,r,col):
    bulat(c,x,y,r,col)
    for i in range(9):a=i*.698;garis(c,[(x+r*1.3*math.cos(a),y+r*1.3*math.sin(a)),(x+r*1.8*math.cos(a),y+r*1.8*math.sin(a))],col,11)
def orang(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);bulat(c,0,-90,42,col);garis(c,[(0,-48),(0,50)],col);garis(c,[(-60,-10),(0,-25),(60,-10)],col);garis(c,[(-40,120),(0,50),(40,120)],col);garis(c,[(-18,-82),(0,-68),(18,-82)],col,8);[c.drawCircle(a,-102,6,skia.Paint(AntiAlias=True,Color=col)) for a in(-15,15)];c.restore()
def ulir(c,x,y,r,col):garis(c,[(x+r*i/40*math.cos(i*.6),y+r*i/40*math.sin(i*.6)) for i in range(41)],col,11)
def tulis(c,s,x,y,sz,col):f=skia.Font(skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf'),sz);p=skia.Path();c.save();c.translate(x,y);c.rotate(-6);c.drawString(s,0,0,f,pena(col,9));c.restore()
def simpan(n,W,H,f):s=skia.Surface(W,H);c=s.getCanvas();c.clear(0);f(c);s.makeImageSnapshot().save(n,skia.kPNG)
def besar(c):   # 2000x480: samping mobil, bawah kaca
    dino(c,560,300,.92,HT);dino(c,1400,300,.80,UG,-1);matahari(c,960,130,44,MR);orang(c,990,320,.85,HJ);ulir(c,1830,250,80,MR);ulir(c,130,230,75,HJ);tulis(c,'DODO',1090,150,100,MR)
def layar(c):   # layar game: bukan game asli
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,720)],[0xFF3B1D6E,0xFFE0567A])));g=lambda x,y,w,h,q,r=0:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),skia.Paint(AntiAlias=True,Color=q))
    [g(120*i,330-60*((i*7)%4),100,400,0xFF2A1450) for i in range(12)];g(0,560,1280,160,0xFF1D8F5A);g(0,560,1280,16,0xFF43D68A)
    for x,q,d in((400,0xFF46C8FF,1),(860,0xFFFF5145,-1)):g(x-45,390,90,110,q,22);g(x-36,310,72,72,0xFFFFD9B0,30);g(x-40,300,80,28,q,12);g(x-42,495,34,70,0xFF222633,8);g(x+8,495,34,70,0xFF222633,8);g(x+(30 if d>0 else -120),420,90,26,q,12)
    F=lambda t,x,y,z,q:c.drawString(t,x,y,skia.Font(skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf'),z),skia.Paint(AntiAlias=True,Color=q))
    g(50,50,520,44,0xFF14101F,12);g(54,54,440,36,0xFF38E07B,10);g(710,50,520,44,0xFF14101F,12);g(1192,54,34,36,0xFFFF4338,10);F('KAMU',54,146,46,0xFFFFFFFF);F('MUSUH',1066,146,46,0xFFFFFFFF)
    F('1 PUKULAN LAGI!',350,250,72,0xFFFFFFFF)
def tas(c):dino(c,260,320,.72,0xFFFFFFFF);matahari(c,420,90,34,0xFFFFE14A);garis(c,[(40+32*i,440+(16 if i%2 else -16)) for i in range(14)],0xFFFFFFFF,10)
simpan('coretan.png',2000,480,besar);simpan('layar.png',1280,720,layar);simpan('corettas.png',512,512,tas)
