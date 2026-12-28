"""muka.py: ekspresi tambahan buat Bu Guru (muka penutup). Muka lain disalin dari salahtepuk/salahmah. Tiap tokoh punya banyak ekspresi. Bagian asli (alis, hidung, mulut) digeser/diputar, mata & mulut konyol digambar. -> muka/<tokoh>_<ekspresi>.png"""
import cv2,numpy as np,skia,math
A='/home/user/animasi/salahojol/muka/';M='/home/user/animasi/salahkelas/muka/';PD=260
HT=0xFF0A0808;PT=0xFFFFFFFF;MR=0xFF7A1418;LD=0xFFE0656A
def buka(n):q=cv2.imread(A+n,-1);return cv2.copyMakeBorder(q,PD,PD,PD,PD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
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
q=buka('m5.png');q=cv2.copyMakeBorder(q,0,180,0,0,cv2.BORDER_CONSTANT,value=(0,0,0,0))
a1=pol(q,kt(680,0,1110,122));a2=pol(q,[(0,30),(440,30),(440,150),(230,155),(60,232),(0,232)]);bb=pol(q,kt(180,560,1000,1010));g_=lambda a=(0,0,0),b=(0,0,0),*m:K(q).tp(gs(a2,*a),gs(a1,*b),*m);xa,xb,ye,xm=200,905,250,560
g_((0,-90,-10),(0,-90,10)).mata(xa,ye,175,130,0,0,34).mata(xb,ye-20,175,130,0,0,34).meringis(xm,640,270,150,40).tetes(1130,40,44).simpan('tutup_maksa')
g_((0,-20,12),(0,-110,-6),gs(bb,50,0,-10,.72)).mata(xa,ye+10,175,95,80,-28,46,lid=.25).mata(xb,ye-25,175,125,80,-56,46).simpan('tutup_mikir')
g_((0,-70,0),(0,-70,0),gs(bb,0,0,0,.85)).mata(xa,ye,175,110,-105,0,48).mata(xb,ye-20,175,110,-105,0,48).simpan('tutup_lirik')
g_((0,-60,0),(0,-60,0)).mata(xa,ye,175,115,0,20,52,lid=.12).mata(xb,ye-20,175,115,0,20,52,lid=.12).mangap(xm,640,210,210).simpan('tutup_ngomong')
o=[]
for n,z in HS:
    z=z.astype(float);al=z[...,3:]/255;z=z[...,:3]*al+np.array([110,150,200])*(1-al);z=cv2.resize(z,(300,300*z.shape[0]//z.shape[1]));o.append(z)
cv2.imwrite('/tmp/claude-0/s/983136108321/scratchpad/muka.png',np.hstack(o))
