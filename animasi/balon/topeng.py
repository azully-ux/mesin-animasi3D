"""Gambar topeng badut: keramik tua, senyum tipis miring, retak halus. Bidang -1..1 (x) & -1..1 (z) dipetakan ke 2048x2048."""
import skia,numpy as np,cv2,math
N=2048;r=np.random.default_rng(5)
def ns(s,o=5,sd=1):
    q=np.random.default_rng(sd);a=sum(cv2.resize(q.random((max(2,int(s*2**i)),)*2).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)/2**i for i in range(o));return (a-a.min())/(a.max()-a.min())
b=np.ones((N,N,3),np.float32)*np.array([214,204,184],np.float32);n=ns(4,6,2)[...,None];b*=1-.16*n;g=np.clip((ns(7,7,3)-.55)/.35,0,1)[...,None];b=b*(1-g*.38)+np.array([112,98,74])*g*.38
im=skia.Image.fromarray(np.dstack([np.clip(b,0,255).astype(np.uint8),np.full((N,N),255,np.uint8)]).copy());s=skia.Surface(N,N);c=s.getCanvas();c.drawImage(im,0,0)
X=lambda u:N/2+u*N/2;Y=lambda v:N/2-v*N/2
P=lambda col,w=0,bl=0,al=255:skia.Paint(AntiAlias=True,Color=skia.Color(*col,al),Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w or 1,StrokeCap=skia.Paint.kRound_Cap,**({'MaskFilter':skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)} if bl else {}))
# lingkar mata: noda gelap merembes
for q,vz,k in((-.40,.155,1.),(.40,.185,1.12)):
    c.drawOval(skia.Rect.MakeXYWH(X(q)-190*k,Y(vz)-150*k,380*k,320*k),P((62,40,66),0,60,150));c.drawOval(skia.Rect.MakeXYWH(X(q)-125*k,Y(vz)-95*k,250*k,195*k),P((30,18,30),0,26,190))
    c.drawOval(skia.Rect.MakeXYWH(X(q)-108*k,Y(vz)-92*k,216*k,184*k),P((2,2,3),0,3))
# alis tipis tinggi, tidak sama
for pts in(((-.60,.47),(-.44,.63),(-.20,.52)),((.18,.56),(.42,.74),(.62,.50))):
    p=skia.Path();p.moveTo(X(pts[0][0]),Y(pts[0][1]));p.quadTo(X(pts[1][0]),Y(pts[1][1]),X(pts[2][0]),Y(pts[2][1]));c.drawPath(p,P((70,50,70),9,5,90))
# pipi kuning pudar
for q in(-.60,.60):c.drawCircle(X(q),Y(-.23),128,P((150,112,60),0,34,105))
# senyum: kecil, tertutup, miring naik ke kanan
A,B,Cc=(-.30,-.575),(.10,-.660),(.47,-.375);p=skia.Path();p.moveTo(X(A[0]),Y(A[1]));p.quadTo(X(B[0]),Y(B[1]),X(Cc[0]),Y(Cc[1]));c.drawPath(p,P((60,24,36),40,18,130))
p=skia.Path();m=24
top=[(A[0]+(Cc[0]-A[0])*i/m,) for i in range(m+1)]
qz=lambda t:((1-t)**2*A[0]+2*t*(1-t)*B[0]+t*t*Cc[0],(1-t)**2*A[1]+2*t*(1-t)*B[1]+t*t*Cc[1])
for i in range(m+1):t=i/m;x,z=qz(t);w=.017*math.sin(math.pi*t)**.7;(p.moveTo if i==0 else p.lineTo)(X(x),Y(z+w*.7*(1-.5*math.exp(-((t-.5)/.09)**2))))
for i in range(m,-1,-1):t=i/m;x,z=qz(t);w=.017*math.sin(math.pi*t)**.7;p.lineTo(X(x),Y(z-w))
p.close();c.drawPath(p,P((58,14,24),0,1.5));p=skia.Path();p.moveTo(X(A[0]),Y(A[1]));p.quadTo(X(B[0]),Y(B[1]),X(Cc[0]),Y(Cc[1]));c.drawPath(p,P((14,4,8),9,1))
for x,z,d in((*A,-1),(*Cc,1)):p=skia.Path();p.moveTo(X(x-.012*d),Y(z-.035));p.quadTo(X(x+.035*d),Y(z+.005),X(x+.018*d),Y(z+.050));c.drawPath(p,P((70,16,30),9,1.5))
# retak
def retak(x,z,a,l,w):
    p=skia.Path();p.moveTo(X(x),Y(z))
    for i in range(int(l/.03)):
        a+=r.normal()*.38;x+=.03*math.cos(a);z+=.03*math.sin(a);p.lineTo(X(x),Y(z))
        if r.random()<.13 and w>2:retak(x,z,a+r.choice([-1,1])*.9,l*.4,w*.6)
    c.drawPath(p,P((40,30,26),w,.7,220))
retak(.44,.92,-1.75,.62,5);retak(-.62,-.05,-1.2,.5,3.5);retak(.16,-.72,-1.3,.25,3)
a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32);d=np.clip((ns(120,3,9)-.62)/.2,0,1)[...,None];a=a*(1-.18*d);cv2.imwrite('/home/user/animasi/balon/tekstur/topeng.png',a[...,::-1].clip(0,255).astype(np.uint8))
