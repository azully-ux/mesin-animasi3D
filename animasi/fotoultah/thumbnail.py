import sys,cv2,numpy as np;sys.path.insert(0,'/home/user/animasi/tidur')
from thumbteks import buat
a=cv2.imread('fmentah/F7_0000.png')[:,:,:3].astype(np.float32);b=cv2.imread('fmentah/F7n_0000.png')[:,:,:3].astype(np.float32);b=cv2.resize(b,a.shape[1::-1])
m=np.clip((np.abs(a-b).max(2)-6)/22,0,1);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));S_=a.shape[1]/480;m[int(440*S_):,int(276*S_):]=0;m[:,int(a.shape[1]*330/480):]*=0;m=cv2.GaussianBlur(m,(0,0),3)[...,None]
L=a.mean(2,keepdims=True);h_=np.clip((L-55)*1.15+62,0,255)*np.float32([1.12,1.0,.90]);a=a*(1-m)+h_*m   # hantu: abu-abu pucat dingin
f=b*np.float32([.80,.68,.62])*(1-m)+(b*.12+a*.88)*m;Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]/(a.shape[1]/480);g=np.exp(-(((X-325)/85)**2+((Y-440)/170)**2))[...,None];f=f*(1-g*(1-m))+b*g*(1-m)
q=f.shape[1]/480;x,y,w,h=[int(v*q) for v in(128,22,336,597)]
f=cv2.resize(f[y:y+h,x:x+w].astype(np.float32),(1080,1920),interpolation=cv2.INTER_LANCZOS4);f=255*np.clip(f/255,0,1)**.95
Y,X=np.mgrid[0:1920,0:1080];g=np.exp(-(((X-500)/520)**2+((Y-1050)/760)**2));f*=(.45+.65*g)[...,None]
cv2.imwrite('uji/dasar.png',np.clip(f,0,255).astype(np.uint8))
buat('uji/dasar.png','../../teks-unggah/thumbnail/35-foto-ulang-tahun.png','SIAPA YANG','DI BELAKANGKU?',z=1.)
