"""muka.py: potong gambar muka kiriman jadi stiker RGBA (muka/m1.png .. m5.png). 1 bapak, 2 bapak kaget, 3 bapak galon, 4 kamu, 5 istri"""
import cv2,numpy as np
A='/home/user/animasi/salahojol/muka/'
def garis(n,f,kotak,thr):   # gambar hitam-putih: batas halus walau gambar asalnya kecil
    g=cv2.imread(A+'asal/'+f,0);h,w=g.shape;x0,y0,x1,y1=[int(q/500*s) for q,s in zip(kotak,(w,h,w,h))];g=g[y0:y1,x0:x1];k=1400/max(g.shape);G=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype(np.float32);G=cv2.GaussianBlur(G,(0,0),max(1.2,k*.42))
    a=np.clip((thr-G)/14+.5,0,1);n_,L,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8))
    for i in range(1,n_):
        if st[i,4]<260:a[L==i]=0
    ys,xs=np.where(a>.5);p=12;y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p;a=a[y0:y1,x0:x1];a[[0,-1]]=0;a[:,[0,-1]]=0
    o=np.zeros((*a.shape,4),np.uint8);o[...,:3]=(10,8,8);o[...,3]=a*255;cv2.imwrite(A+n,o);print(n,o.shape)
def warna(n,f,kotak):   # gambar berwarna: kulit dibuang, mata-alis-bibir dipertahankan
    g=cv2.imread(A+'asal/'+f);h,w=g.shape[:2];x0,y0,x1,y1=[int(q/500*s) for q,s in zip(kotak,(w,h,w,h))];g=g[y0:y1,x0:x1];k=4;G=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB).astype(np.float32)
    H,W=L.shape[:2];Y,X=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None];m=np.ones((H,W),bool);Q=np.stack([np.ones_like(X),X,Y,X*X,Y*Y,X*Y],-1)
    for _ in range(12):c=np.linalg.lstsq(Q[m][::23],L[m][::23],rcond=None)[0];d=np.sqrt((((L-Q@c)*(1,1.6,1.6))**2).sum(-1));m=d<max(6,np.percentile(d[m],80))
    a=np.clip((cv2.GaussianBlur(d.astype(np.float32),(0,0),1.5)-13)/10,0,1);b=(a>.4).astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((9,9)));C,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);f_=np.zeros_like(b)
    for q in C:
        if cv2.contourArea(q)>900:cv2.drawContours(f_,[q],-1,1,-1)
    a[(L[...,2]<122)&(L[...,0]>120)]=0;f_[(cv2.dilate(((L[...,2]<122)&(L[...,0]>150)).astype(np.uint8),np.ones((15,15)))>0)&(Y>.6)]=0
    a=np.maximum(a*f_,cv2.GaussianBlur(cv2.erode(f_,np.ones((3,3))).astype(np.float32),(0,0),1.6));a[(Y>.55)&((X<.18)|(X>.86))]=0;o=np.dstack([G,(a*255).astype(np.uint8)]);cv2.imwrite(A+n,o);print(n,o.shape)
garis('m1.png','1.jpg',(28,14,484,486),92);garis('m2.png','2.jpg',(188,160,312,336),118);garis('m3.png','3.jpg',(188,150,312,300),110);garis('m4.png','4.jpg',(150,158,362,376),110);warna('m5.png','5.webp',(78,168,396,428))
S=[]
for i in range(1,6):
    q=cv2.imread(A+f'm{i}.png',-1).astype(float);al=q[...,3:]/255;q=q[...,:3]*al+np.array([110,150,200])*(1-al);k=min(420/q.shape[0],420/q.shape[1]);q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);c=np.full((440,440,3),(110,150,200.));c[10:10+q.shape[0],10:10+q.shape[1]]=q;S.append(c)
cv2.imwrite('/tmp/claude-0/s/896508973557/scratchpad/stiker.png',np.hstack(S))
