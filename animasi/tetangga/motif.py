"""motif daster: bunga besar di atas kain terang, ubin menyambung"""
import skia,math,random
N=1024;s=skia.Surface(N,N);c=s.getCanvas();c.clear(0xFFF2B21C);R=random.Random(4);P=lambda k:skia.Paint(AntiAlias=True,Color=k)
def bunga(x,y,r,a,k):
    for dx in(-N,0,N):
        for dy in(-N,0,N):
            c.save();c.translate(x+dx,y+dy);c.rotate(a)
            for q in range(3):c.save();c.rotate(q*120+30);c.drawOval(skia.Rect.MakeXYWH(r*.7,-r*.22,r*.95,r*.44),P(0xFF2E7D4F));c.restore()
            for q in range(5):c.save();c.rotate(q*72);c.drawOval(skia.Rect.MakeXYWH(r*.12,-r*.36,r*.92,r*.72),P(k));c.drawOval(skia.Rect.MakeXYWH(r*.2,-r*.10,r*.55,r*.2),P(0x55FFFFFF));c.restore()
            c.drawCircle(0,0,r*.26,P(0xFFFFE08A));c.drawCircle(0,0,r*.13,P(0xFFB3401A));c.restore()
for i,(x,y,r,k) in enumerate(((210,230,150,0xFFD8325C),(710,180,120,0xFFF7F0E2),(480,560,155,0xFFE4572E),(900,620,130,0xFFD8325C),(170,760,125,0xFFF7F0E2),(640,890,130,0xFFD8325C))):bunga(x,y,r,i*47,k)
for _ in range(46):x,y=R.uniform(0,N),R.uniform(0,N);[c.drawCircle(x+a,y+b,9,P(0xFFFFF3C9)) for a in(-N,0,N) for b in(-N,0,N)]
s.makeImageSnapshot().save('/home/user/animasi/tetangga/daster.png',skia.kPNG)
