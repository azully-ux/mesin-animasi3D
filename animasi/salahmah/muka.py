"""muka.py: muka kasir (dari gambar kiriman) + ekspresinya -> muka/kasir_*.png. Muka tokoh lain disalin dari salahtepuk."""
import cv2,numpy as np,skia,math,sys
M='/home/user/animasi/salahmah/muka/';PD=260
HT=0xFF0A0808;PT=0xFFFFFFFF;MR=0xFF7A1418;LD=0xFFE0656A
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
Z=4;g=cv2.imread(M+'asal/kasir.png',-1)[...,:3];G=cv2.resize(g,None,fx=Z,fy=Z,interpolation=cv2.INTER_LANCZOS4)
def potong_(x0,y0,x1,y1,thr,isi=1,lr=9,luas=1500):   # kulit dibuang: beda dari bidang warna kulit setempat
    x0,y0,x1,y1=[int(v*Z) for v in(x0,y0,x1,y1)];q=G[y0:y1,x0:x1];L=cv2.cvtColor(q,cv2.COLOR_BGR2LAB).astype(np.float32);H,W=L.shape[:2];Y,X=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None];Q=np.stack([np.ones_like(X),X,Y,X*Y],-1);m=np.zeros((H,W),bool);e=10;m[:e]=m[-e:]=1;m[:,:e]=m[:,-e:]=1
    c=np.linalg.lstsq(Q[m],L[m],rcond=None)[0];d=np.sqrt((((L-Q@c)*(1,1.5,1.5))**2).sum(-1));a=np.clip((cv2.GaussianBlur(d.astype(np.float32),(0,0),1.6)-thr)/lr,0,1)
    b=(a>.5).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(b)
    for i in range(1,n):
        if st[i,4]<luas:a[cv2.dilate((l==i).astype(np.uint8),np.ones((7,7)))>0]=0
    if isi:
        b=cv2.morphologyEx((a>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((isi,isi)));C,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);f=np.zeros_like(b);[cv2.drawContours(f,[k],-1,1,-1) for k in C if cv2.contourArea(k)>luas];a=np.maximum(a,cv2.GaussianBlur(cv2.erode(f,np.ones((5,5))).astype(np.float32),(0,0),1.5))
    o=np.zeros((*G.shape[:2],4),np.uint8);o[y0:y1,x0:x1,:3]=q;o[y0:y1,x0:x1,3]=a*255;return cv2.copyMakeBorder(o,PD,PD,PD,PD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def mata_asli(P,x0,x1):   # bola mata utuh; bulu mata jadi helai hitam tembus pandang
    m=np.zeros(G.shape[:2],np.uint8);k=np.array(P,float)*Z;from scipy.interpolate import splev,splprep
    B=[]
    for a in(k[:4],k[3:]):t,_=splprep(a.T,s=0,k=min(3,len(a)-1));B.append(np.array(splev(np.linspace(0,1,60),t)).T)
    cv2.fillPoly(m,[np.int32(np.vstack(B))],1);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)
    L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB)[...,0].astype(np.float32);bg=cv2.GaussianBlur(cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((61,61))),(0,0),22);d=np.clip((bg-L-22)/62,0,1);Y,X=np.mgrid[0:G.shape[0],0:G.shape[1]]/Z
    d*=(X>x0)&(X<x1)&(Y>181)&(Y<243);d*=np.clip((Y-181)/3,0,1);a=np.maximum(m,d);o=np.zeros((*G.shape[:2],4),np.uint8);o[...,:3]=np.clip(G*m[...,None]+np.array([14,18,26])*(1-m[...,None]),0,255);o[...,3]=a*255
    return cv2.copyMakeBorder(o,PD,PD,PD,PD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
al1=potong_(56,134,182,184,20,luas=9000);al2=potong_(238,134,364,184,20,luas=9000);bb=potong_(146,292,274,372,16,15)
al1[PD+184*Z-12:]=0;al2[PD+184*Z-12:]=0
_kl=[(69,209),(92,197),(130,195),(175,226),(150,229.5),(120,229.5),(95,223),(69,209)];mt1=mata_asli(_kl,50,180);mt2=mata_asli([(420-x,y) for x,y in _kl],240,370)
def gab(*L):
    o=np.zeros_like(L[0],np.float32)
    for q in L:p=q.astype(np.float32);k=p[...,3:]/255;o[...,:3]=o[...,:3]*(1-k)+p[...,:3]*k;o[...,3:]=o[...,3:]*(1-k)+p[...,3:]
    k=np.clip(o[...,3:]/255,1/255,1);o[...,:3]/=k;return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__' and 'cek' in sys.argv:
    o=gab(mt1,mt2,al1,al2,bb).astype(float);k=o[...,3:]/255;cv2.imwrite(sys.argv[2],cv2.resize(o[...,:3]*k+np.array([140,185,225])*(1-k),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA));sys.exit()
q=al1;k=Z;xa,xb,ye,xm,ym=117*k,303*k,212*k,210*k,330*k;IR=0xFF6E7F62
def pipi(s,al=70):
    for x in(82,338):s.c.drawOval(skia.Rect.MakeXYWH((x-34)*k,(256-24)*k,68*k,48*k),skia.Paint(AntiAlias=True,Color=skia.Color(235,80,70,al),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,46)))
    return s
def c_(a=(0,0,0),b=(0,0,0),*L,al=70):s=K(q).tp();pipi(s,al);return s.tp(gs(al1,*a),gs(al2,*b),*L)
def bmata(s,x,y,rx,ry,px=0,py=0,pr=50,**w):   # mata bulat besar + iris hijau + bulu mata panjang
    s.mata(x,y,rx,ry,px,py,pr,w=15,kantung=0,**w);c=s.c;lid=w.get('lid',0);sg=-1 if x<xm else 1
    if y+py-pr*.5>y-ry+2*ry*lid:c.save();o=skia.Path();o.addOval(skia.Rect.MakeLTRB(x-rx+8,y-ry+8+2*ry*lid,x+rx-8,y+ry-8));c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawCircle(x+px,y+py,pr,s.P(IR));c.drawCircle(x+px,y+py,pr,s.P(HT,7));c.drawCircle(x+px,y+py,pr*.5,s.P());c.drawCircle(x+px-pr*.3,y+py-pr*.35,pr*.24,s.P(PT));c.restore()
    yl=y-ry+2*ry*lid
    for j in range(7):
        u=(-.55+.25*j)*sg;z=y-ry*math.sqrt(max(0,1-min(1,u*u)));z=max(z,yl);x0=x+u*rx;l=34+9*j;s.garis([(x0,z),(x0+sg*l*.35,z-l*.7),(x0+sg*l*(.25+.13*j),z-l)],11)
    return s
def bibir(s,B):return s.tp(B)
c_((0,0,0),(0,0,0),mt1,mt2,bb).simpan('kasir_datar')
bmata(bmata(c_((0,-110,-6),(0,-110,6),gs(bb,0,20,0,.62,sy=.95)),xa,ye,235,170,0,0,46),xb,ye,235,170,0,0,46).simpan('kasir_kaget')
s=bmata(bmata(c_((0,-120,-8),(0,-120,8)),xa,ye,240,185,0,0,34),xb,ye,240,185,0,0,34);s.mangap(xm,ym-60,230,330,1,1,-.25);s.tetes(1560,470,48).tetes(130,560,42).simpan('kasir_panik')
bmata(bmata(c_((0,-15,10),(0,-110,8),gs(bb,60,0,-14,.72)),xa,ye+10,225,125,90,-30,58,lid=.22),xb,ye-10,225,165,90,-70,58).simpan('kasir_mikir')
s=c_((0,-60,-8),(0,-60,8),al=110);s.merem(xa,ye+20,220,1,34).merem(xb,ye+20,220,1,34).mangap(xm,ym-50,250,250).simpan('kasir_girang')
s=bmata(bmata(c_((0,-90,-20),(0,-90,20)),xa,ye,225,150,30,0,42),xb,ye,225,150,-30,0,42);s.meringis(xm,ym-60,290,160,52,n=7).tetes(1540,430,46).simpan('kasir_maksa')
bmata(bmata(c_((40,30,24),(-40,30,-24),gs(bb,0,10,0,.80)),xa,ye+16,225,130,30,0,54,lid=.24,mr=30),xb,ye+16,225,130,-30,0,54,lid=.24,mr=-30).urat(1500,330,60).simpan('kasir_galak')
s=bmata(bmata(c_((0,-60,-24),(0,-60,24),al=110),xa,ye,225,150,0,34,84),xb,ye,225,150,0,34,84);s.tp(gs(bb,0,10,0,.8)).simpan('kasir_luluh')
bmata(bmata(c_((0,-70,0),(0,-70,0),gs(bb,0,10,0,.62)),xa,ye,225,140,-140,-6,58),xb,ye,225,140,-140,-6,58).tetes(1540,470,44).simpan('kasir_lirik')
W=300;L=[]
for n,o in HS:
    o=o.astype(float);al=o[...,3:]/255;o=o[...,:3]*al+np.array([140,185,225])*(1-al);z=W/max(o.shape[:2]);o=cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);c=o.astype(np.uint8);cv2.putText(c,n,(4,18),0,.6,(0,0,120),2);L.append(c)
while len(L)%5:L.append(np.full_like(L[0],255))
len(sys.argv)>1 and cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+5]) for i in range(0,len(L),5)]))
