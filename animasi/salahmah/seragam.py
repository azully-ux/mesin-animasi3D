"""Tekstur seragam kasir: biru, pita merah-kuning, celana hitam -> seragam.png"""
import numpy as np,cv2
a=cv2.imread('/home/user/animasi/aset/mh/clothes/female_casualsuit01/female_casualsuit01_diffuse.png').astype(np.float32)/255
H=a.shape[0];k=H/1000;Y,X=np.mgrid[0:H,0:H]/k;g=a.mean(2);b=a.copy();lgo=(X>705)&(X<875)&(Y>145)&(Y<312)
bg=(a.max(2)-a.min(2)<.03)&(a.mean(2)>.78)&~lgo;sh=((Y<432)|((X>722)&(Y>566)&(Y<855)&((X>757)|(Y>620))))&~bg
org=(a[...,2]>.8)&(a[...,0]<.35)&sh&~lgo;col=(a[...,2]<.10)&(a[...,0]<.60)&(a[...,0]>.35)&sh&(Y<432)&(((X>425)&(X<500))|(X>885))&(Y>140)&(Y<315)
t=np.clip(np.where(lgo,.37,cv2.GaussianBlur(g,(0,0),1.2))/.37,.75,1.2)[...,None];B=lambda r,g,b:np.array([b,g,r],np.float32);c=B(.04,.24,.62)*t
for x0 in(527,28):
    for p,q,w in((232,262,B(.86,.07,.06)),(262,282,B(1.,.80,.05))):m=(X>x0+p)&(X<x0+q)&(Y<432);c[m]=(w*t)[m]
c[org]=B(1.,.80,.05);c[cv2.morphologyEx(col.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)))>0]=B(.86,.07,.06);b[sh]=c[sh]
cel=(Y>=432)&~sh&~bg;b[cel]=(B(.075,.08,.11)*np.clip(g/.42,.75,1.35)[...,None])[cel];cv2.imwrite('seragam.png',(cv2.resize(b,(1024,1024),interpolation=cv2.INTER_AREA)*255).clip(0,255).astype(np.uint8))
