"""muka.py: tiap tokoh punya banyak ekspresi. Bagian asli (alis, hidung, mulut) digeser/diputar, mata & mulut konyol digambar. -> muka/<tokoh>_<ekspresi>.png"""
import cv2,numpy as np,skia,math
A='/home/user/animasi/salahojol/muka/';M='/home/user/animasi/salahtepuk/muka/';PD=260
HT=0xFF0A0808;PT=0xFFFFFFFF;MR=0xFF7A1418;LD=0xFFE0656A
def buka(n):q=cv2.imread(A+n,-1);return cv2.copyMakeBorder(q,PD,PD,PD,PD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def ibu_():
    g=cv2.imread(M+'asal/ibu.jpg');g=cv2.resize(g,None,fx=1.9,fy=1.9,interpolation=cv2.INTER_CUBIC);g=cv2.GaussianBlur(g,(0,0),1.1);w=(g.min(2)>225).astype(np.uint8);h,l=w.shape;f=w.copy();f=cv2.copyMakeBorder(f,1,1,1,1,cv2.BORDER_CONSTANT,value=1);m=np.zeros((h+4,l+4),np.uint8);cv2.floodFill(f,m,(0,0),2);lu=(f[1:-1,1:-1]==2).astype(np.uint8)
    a=1-cv2.dilate(lu,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2);q=np.dstack([g,(a*255).astype(np.uint8)]);return cv2.copyMakeBorder(q,PD,PD,PD,PD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def pol(q,*P):   # potong bagian di dalam poligon (koordinat gambar asal)
    m=np.zeros(q.shape[:2],np.uint8);[cv2.fillPoly(m,[np.int32(p)+PD],1) for p in P];o=q.copy();o[...,3]=o[...,3]*m;return o
kt=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
def gs(q,dx=0,dy=0,r=0,s=1.,c=None,sy=None):   # geser, putar (derajat, + = searah jam), besar
    ys,xs=np.where(q[...,3]>90)
    if c is None:c=((xs.min()+xs.max())/2,(ys.min()+ys.max())/2)
    else:c=(c[0]+PD,c[1]+PD)
    a=math.radians(r);sy=sy or s;R=np.array([[math.cos(a)*s,-math.sin(a)*sy],[math.sin(a)*s,math.cos(a)*sy]]);t=np.array(c)+(dx,dy)-R@np.array(c);p=q.astype(np.float32);p[...,:3]*=p[...,3:]/255;p=cv2.warpAffine(p,np.c_[R,t],(q.shape[1],q.shape[0]),flags=cv2.INTER_CUBIC);k=np.clip(p[...,3:],1,255);p[...,:3]=np.clip(p[...,:3]/k*255,0,255);p[...,3]=np.clip(p[...,3],0,255);return p.astype(np.uint8)
class K:   # kanvas
    def __init__(s,q):s.h,s.w=q.shape[:2];s.S=skia.Surface(s.w,s.h);s.c=s.S.getCanvas();s.c.clear(0);s.c.save();s.n=None
    def tp(s,*L):
        s.c.restoreToCount(1);s.c.save()
        for q in L:p=q.astype(np.float32);p[...,:3]*=p[...,3:]/255;p=np.ascontiguousarray(p.astype(np.uint8)[...,[2,1,0,3]]);s.c.drawImage(skia.Image.fromarray(p,colorType=skia.kRGBA_8888_ColorType),0,0)
        s.c.save();s.c.translate(PD,PD);return s
    def P(s,col=HT,w=0):return skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    def mata(s,x,y,rx,ry,px=0,py=0,pr=26,w=17,lid=0.,ld2=0.,mr=0,kantung=1):   # lid: kelopak atas turun 0..1, mr: miring kelopak
        c=s.c;o=skia.Path();o.addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry));c.save();c.clipPath(o,skia.ClipOp.kIntersect,True)
        if lid or ld2:q=skia.Path();a=y-ry+2*ry*lid;b=y+ry-2*ry*ld2;q.moveTo(x-rx-9,a-mr);q.lineTo(x+rx+9,a+mr);q.lineTo(x+rx+9,b);q.lineTo(x-rx-9,b);q.close();c.clipPath(q,skia.ClipOp.kIntersect,True)
        c.drawPaint(s.P(PT));c.drawCircle(x+px,y+py,pr,s.P());c.drawCircle(x+px-pr*.3,y+py-pr*.35,pr*.26,s.P(PT));c.restore()
        if lid or ld2:
            c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPath(o,s.P(HT,w*1.5));c.restore();e=lambda z:rx*math.sqrt(max(0,1-min(1,abs(z-y)/ry)**2))
            if lid:c.drawLine(x-e(a-mr*.8)-6,a-mr*.9,x+e(a+mr*.8)+6,a+mr*.9,s.P(HT,w*1.9))
            if ld2:c.drawLine(x-e(b),b,x+e(b),b,s.P(HT,w))
        else:c.drawPath(o,s.P(HT,w));c.drawArc(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),195,150,False,s.P(HT,w*1.9))
        if kantung:c.drawArc(skia.Rect.MakeLTRB(x-rx*.8,y-ry*.4,x+rx*.8,y+ry+34),45,90,False,s.P(HT,9))
        return s
    def merem(s,x,y,r,up=1,w=34):   # mata terpejam: up=1 senyum (^), -1 pasrah (u)
        p=skia.Path();p.moveTo(x-r,y+up*r*.28);p.quadTo(x,y-up*r*.75,x+r,y+up*r*.28);s.c.drawPath(p,s.P(HT,w));return s
    def garis(s,P,w=30):
        p=skia.Path();p.moveTo(*P[0])
        for a,b in zip(P[1::2],P[2::2]):p.quadTo(*a,*b)
        s.c.drawPath(p,s.P(HT,w));return s
    def meringis(s,x,y,l,t,lk=0,w=18,n=6):   # gigi semua kelihatan, senyum maksa; lk>0 ujung naik
        c=s.c;p=skia.Path();p.moveTo(x-l,y-lk);p.quadTo(x,y+lk*.9-t*.3,x+l,y-lk);p.quadTo(x+l+30,y+t*.55-lk,x+l*.82,y+t-lk*.55);p.quadTo(x,y+t+lk*1.0,x-l*.82,y+t-lk*.55);p.quadTo(x-l-30,y+t*.55-lk,x-l,y-lk);p.close();c.drawPath(p,s.P(PT));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
        for i in range(1,n):u=x-l+2*l*i/n;c.drawLine(u,y-200,u,y+400,s.P(HT,8))
        m=skia.Path();m.moveTo(x-l-20,y+t*.5-lk);m.quadTo(x,y+t*.45+lk*1.0,x+l+20,y+t*.5-lk);c.drawPath(m,s.P(HT,9));c.restore();c.drawPath(p,s.P(HT,w))
        for q in(-1,1):c.drawArc(skia.Rect.MakeXYWH(x+q*(l+24)-34,y-lk-22,68,t*.9+40),-62 if q>0 else 118,124,False,s.P(HT,12))
        return s
    def mangap(s,x,y,l,t,gigi=1,lidah=1,atas=.12,w=20):   # mulut terbuka lebar; atas: cekung garis atas
        c=s.c;p=skia.Path();p.moveTo(x-l,y);p.quadTo(x,y+t*atas,x+l,y);p.cubicTo(x+l*.95,y+t*1.25,x-l*.95,y+t*1.25,x-l,y);p.close();c.drawPath(p,s.P(MR));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
        if lidah:c.drawOval(skia.Rect.MakeXYWH(x-l*.55,y+t*.58,l*1.1,t*.7),s.P(LD))
        if gigi:q=skia.Path();q.moveTo(x-l,y-60);q.lineTo(x+l,y-60);q.lineTo(x+l*.9,y+t*.20);q.quadTo(x,y+t*(atas*.5+.27),x-l*.9,y+t*.20);q.close();c.drawPath(q,s.P(PT));c.drawPath(q,s.P(HT,8))
        c.restore();c.drawPath(p,s.P(HT,w));return s
    def bulat(s,x,y,rx,ry,w=20):o=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry);s.c.drawOval(o,s.P(MR));s.c.drawOval(o,s.P(HT,w));return s
    def tetes(s,x,y,r=30,col=0xFF6FC3F2):   # keringat / air mata
        p=skia.Path();p.moveTo(x,y-r*1.9);p.cubicTo(x+r*1.3,y-r*.2,x+r,y+r,x,y+r);p.cubicTo(x-r,y+r,x-r*1.3,y-r*.2,x,y-r*1.9);s.c.drawPath(p,s.P(col));s.c.drawPath(p,s.P(0xFF1C5E8C,8));s.c.drawCircle(x-r*.3,y+r*.2,r*.22,s.P(PT));return s
    def urat(s,x,y,r=46):
        for a in range(4):f=a*math.pi/2+.5;p=skia.Path();u=lambda d,k:(x+k*r*math.cos(f+d),y+k*r*math.sin(f+d));p.moveTo(*u(-.5,1.2));p.quadTo(*u(0,.35),*u(.5,1.2));s.c.drawPath(p,s.P(0xFFC2181C,15))
        return s
    def simpan(s,n):s.S.makeImageSnapshot().save(M+n+'.png',skia.kPNG);HS.append((n,cv2.imread(M+n+'.png',-1)))
HS=[]
# ---------- KAMU ----------
q=buka('m4.png');MT1=[(75,205),(330,178),(470,215),(540,300),(540,350),(60,350)];MT2=[(860,172),(1100,182),(1320,240),(1320,345),(840,345)];al1=pol(q,kt(0,0,560,352));al1[...,3]=np.where(pol(q,MT1)[...,3]>0,0,al1[...,3]);al2=pol(q,kt(690,0,1320,700));al2[...,3]=np.where(pol(q,MT2)[...,3]>0,0,al2[...,3]);hd=pol(q,kt(600,715,1060,850));ml=pol(q,kt(500,985,1200,1318));ab=pol(q,kt(0,0,1320,700))
bz=[(690,150),(860,150),(860,330),(1010,700),(690,700)]   # garis hidung ikut alis kanan
def k_(a=(0,0,0),b=(0,0,0),h=1):s=K(q);return s.tp(gs(al1,*a),gs(al2,*b),*([hd] if h else []))
xa,xb,ye,xm=265,1065,262,830
K(q).tp(q).simpan('kamu_datar')
k_((0,-70,-4),(0,-70,4)).mata(xa,ye,170,120,20,6,24).mata(xb,ye,170,120,-20,6,24).meringis(xm-60,1040,300,170,-6).tetes(1290,60,44).simpan('kamu_kaku')
k_((0,-25,0),(0,-85,6)).mata(xa,ye+10,165,95,30,0,44,lid=.28).mata(xb,ye,165,100,10,0,44,lid=.20).meringis(xm-50,1010,290,165,58).simpan('kamu_senyum')
k_((0,-10,14),(-10,-40,-12)).mata(xa,ye+10,165,92,-60,16,40,lid=.42,mr=20).mata(xb,ye+10,165,92,-60,16,40,lid=.42,mr=-20).tp(gs(ml,-20,0,-9,.92)).simpan('kamu_sok')
k_((10,20,20),(-10,10,-16)).mata(xa,ye+34,160,100,20,8,30,lid=.22,mr=26).mata(xb,ye+34,160,100,-20,8,30,lid=.22,mr=-26).mangap(xm-30,1010,190,230,1,1,-.25).urat(1270,20).simpan('kamu_tersinggung')
k_((0,-60,0),(0,-60,0)).mata(xa,ye,170,105,-112,-10,42).mata(xb,ye,170,105,-112,-10,42).bulat(xm-90,1090,58,66).tetes(60,560,36).simpan('kamu_lirik')
k_((0,-30,-20),(0,-30,14)).mata(xa,ye+10,165,110,0,30,58,ld2=.06).mata(xb,ye+10,165,110,0,30,58,ld2=.06).garis([(610,1180),(720,1050),(830,1120),(940,1190),(1050,1090)],38).tetes(190,520,38).simpan('kamu_sedih')
k_((0,-10,-16),(0,-90,8)).mata(xa,ye+10,165,85,70,-34,38,lid=.25).mata(xb,ye-6,170,118,70,-56,38).garis([(620,1130),(760,1040),(860,1120),(960,1190),(1040,1080)],36).simpan('kamu_mikir')
k_((0,-60,-22),(0,-60,18)).mata(xa,ye,150,120,0,62,30).mata(xb,ye,150,120,0,62,30).garis([(700,1110),(745,1060),(790,1110),(835,1160),(880,1110),(925,1060),(970,1110)],30).tetes(1290,120,40).tetes(40,140,34).simpan('kamu_takut')
k_((0,-40,0),(0,-40,0)).merem(xa,ye+20,165).merem(xb,ye+20,165).mangap(xm-50,985,280,320).simpan('kamu_girang')
# ---------- ORANG ASING ----------
q=buka('m1.png');B1=[(0,0),(545,0),(545,135),(400,160),(350,158),(250,138),(120,150),(60,200),(0,215)];a1=pol(q,B1);a2=pol(q,kt(735,25,1282,222));a2[...,3]=np.where(pol(q,kt(735,180,1190,230))[...,3]>0,0,a2[...,3]);kr=pol(q,kt(400,600,860,945));kr2=pol(q,kt(880,620,1050,770));mk=pol(q,kt(290,1005,1000,1366));sp=pol(q,kt(300,1000,1000,1165));sp[...,3]=np.where(pol(q,kt(355,1145,920,1300),kt(540,1010,710,1110))[...,3]>0,0,sp[...,3]);kn=pol(q,kt(770,350,1080,605))
def a_(a=(0,0,0),b=(0,0,0)):return K(q).tp(gs(a1,*a),gs(a2,*b),kr,kr2)
xa,xb,ye,xm=255,1010,275,630
K(q).tp(q).simpan('asing_kaget')
a_((0,-90,-6),(0,-90,6)).mata(xa,ye,215,170,0,0,30).mata(xb,ye,215,170,0,0,30).bulat(xm,1160,95,125).simpan('asing_melotot')
a_((0,-20,18),(0,-100,8)).mata(xa,ye+10,205,110,80,-46,46,lid=.2).mata(xb,ye-10,205,140,80,-74,46).garis([(430,1190),(560,1080),(680,1150),(800,1220),(860,1100)],40).simpan('asing_mikir')
a_((0,-80,-16),(0,-80,16)).mata(xa,ye,205,135,28,0,34).mata(xb,ye,205,135,-28,0,34).meringis(xm,1060,330,185,62,n=7).tetes(1260,20,46).simpan('asing_maksa')
a_((0,-60,-18),(0,-60,18)).merem(xa,ye+20,200,1,38).merem(xb,ye+20,200,1,38).mangap(xm,1030,300,310).tetes(60,480,40).tetes(1200,480,40).simpan('asing_haru')
a_((0,-50,-26),(0,-50,26)).mata(xa,ye+10,200,130,0,40,62).mata(xb,ye+10,200,130,0,40,62).garis([(450,1200),(630,1040),(810,1200)],40).simpan('asing_melas')
a_((0,-10,0),(0,-10,0)).mata(xa,ye+20,200,110,0,10,46,lid=.40).mata(xb,ye+20,200,110,0,10,46,lid=.40).garis([(470,1150),(630,1150),(790,1150)],40).simpan('asing_lesu')
a_((0,-50,-4),(0,-50,4)).mata(xa,ye+10,200,120,0,0,52,lid=.15).mata(xb,ye+10,200,120,0,0,52,lid=.15).garis([(400,1060),(630,1290),(860,1060)],42).simpan('asing_senyum')
# ---------- IBU ----------
q=ibu_();k=1.9;R=lambda a,b,c,d:[(a*k,b*k),(c*k,b*k),(c*k,d*k),(a*k,d*k)]
b1=pol(q,[(0,0),(310*k,0),(310*k,142*k),(150*k,136*k),(60*k,150*k),(26*k,200*k),(0,200*k)]);b2=pol(q,[(410*k,0),(720*k,0),(720*k,150*k),(640*k,138*k),(410*k,145*k)]);mt=pol(q,R(0,0,720,300));mt[...,3]=np.where((b1[...,3]>0)|(b2[...,3]>0),0,mt[...,3]);bb=pol(q,R(130,450,560,618))
xa,xb,ye,xm=135*k,565*k,232*k,342*k;ym=520*k;GN='bulu'
def i_(a=(0,0,0),b=(0,0,0),m=None,bibir=None):return K(q).tp(gs(b1,*a),gs(b2,*b),*([m] if m is not None else []),*([bibir] if bibir is not None else []))
def lentik(s):   # bulu mata di ujung luar
    for sg,x in((-1,xa),(1,xb)):
        for j in range(3):s.garis([(x+sg*(178-22*j),ye-40-30*j),(x+sg*(225-20*j),ye-52-36*j),(x+sg*(238-22*j),ye-92-34*j)],13)
    return s
K(q).tp(q).simpan('ibu_lirik')
lentik(i_((0,-40,0),(0,-40,0),None,gs(bb,0,-10,0,1.05)).mata(xa,ye,185,115,10,0,66,kantung=0).mata(xb,ye,185,115,-10,0,66,kantung=0)).simpan('ibu_ramah')
lentik(i_((0,-20,-10),(0,-90,6),None,gs(bb,60,0,-12,.72)).mata(xa,ye+10,185,95,84,-30,54,lid=.2,kantung=0).mata(xb,ye-8,185,125,84,-58,54,kantung=0)).simpan('ibu_mikir')
i_((0,-30,0),(0,-30,0)).merem(xa,ye+14,185,1,36).merem(xb,ye+14,185,1,36).mangap(xm,ym-60,270,280).simpan('ibu_girang')
lentik(i_((40,30,30),(-40,30,-30)).mata(xa,ye+20,185,125,40,0,34,lid=.20,mr=36,kantung=0).mata(xb,ye+20,185,125,-40,0,34,lid=.20,mr=-36,kantung=0)).mangap(xm,ym-90,280,330,1,1,-.35).urat(1290,-60,58).simpan('ibu_marah')
lentik(i_((0,-70,-8),(0,-70,8)).mata(xa,ye,185,135,0,0,36,kantung=0).mata(xb,ye,185,135,0,0,36,kantung=0)).meringis(xm,ym-60,270,150,50).tetes(1330,60,44).simpan('ibu_maksa')
# ---------- TEMEN ASLI ----------
q=buka('m3.png');a1=pol(q,kt(630,0,1055,225),[(640,220),(760,215),(700,290),(640,290)]);a1=pol(q,[(630,0),(1055,0),(1055,190),(900,175),(760,222),(700,285),(630,285)]);a2=pol(q,[(0,40),(560,40),(560,235),(420,215),(200,262),(80,375),(0,375)]);hd=pol(q,kt(490,740,850,890))
def t_(a=(0,0,0),b=(0,0,0)):return K(q).tp(gs(a2,*a),gs(a1,*b),hd)
xa,xb,ye,xm=300,860,335,690
K(q).tp(q).simpan('temen_datar')
t_((0,-90,-4),(0,-60,4)).merem(xa,ye,185,1,38).merem(xb,ye,165,1,38).mangap(xm-20,985,300,330).simpan('temen_girang')
t_((0,-90,-14),(0,-60,12)).mata(xa,ye,180,130,30,0,28).mata(xb,ye,165,130,-10,0,28).bulat(xm,1090,80,95).simpan('temen_bingung')
t_((0,-60,-20),(0,-40,20)).mata(xa,ye+20,175,100,0,10,44,lid=.46).mata(xb,ye+20,160,100,0,10,44,lid=.46).garis([(520,1120),(690,1080),(860,1120)],38).tetes(200,620,40).simpan('temen_lesu')
# ---------- ORANG PENUTUP ----------
q=buka('m5.png');q=cv2.copyMakeBorder(q,0,180,0,0,cv2.BORDER_CONSTANT,value=(0,0,0,0));K(q).tp(q).simpan('tutup_senyum')
a1=pol(q,kt(680,0,1110,122));a2=pol(q,[(0,30),(440,30),(440,150),(230,155),(60,232),(0,232)])
K(q).tp(gs(a2,0,-50,-4),gs(a1,0,-60,4)).merem(200,245,180,1,34).merem(905,215,180,1,34).mangap(560,630,300,320).simpan('tutup_girang')
# ---------- PENJUAL ----------
q=buka('m2.png');K(q).tp(q).simpan('jual_kaget')
W=300;L=[]
for n,q in HS:
    q=q.astype(float);al=q[...,3:]/255;q=q[...,:3]*al+np.array([110,150,200])*(1-al);z=W/max(q.shape[:2]);q=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);c=np.full((W+24,W+6,3),(110,150,200),np.uint8);c[24:24+q.shape[0],:q.shape[1]]=q.astype(np.uint8);cv2.putText(c,n,(4,18),0,.6,(0,0,120),2);L.append(c)
while len(L)%7:L.append(np.full_like(L[0],255))
cv2.imwrite('/tmp/claude-0/s/737789518144/scratchpad/muka.png',np.vstack([np.hstack(L[i:i+7]) for i in range(0,len(L),7)]).astype(np.uint8))
