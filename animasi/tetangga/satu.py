"""python3 satu.py HASIL MENTAH:SHOT[,SHOT..] ... : tokoh ditempel ke latar halus yang diam; gambar sela hanya menggeser lapisan tokoh"""
import sys,os,re,glob,json,numpy as np,cv2
from multiprocessing import Pool
cv2.setNumThreads(1);W,H=1080,1920
E=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5));K3=np.ones((3,3),np.uint8)
def garap(q):
    o,d,k,v,awal=q;f0=cv2.imread(f'{d}/{k}_{v[0]:04d}.png');h,w=f0.shape[:2];up=lambda x,c=cv2.INTER_CUBIC:cv2.resize(x,(W,H),interpolation=c)
    BLo=cv2.imread(f'{d}/{k}_bl.png')[:,:,:3];BL=(BLo if BLo.shape[:2]==(h,w) else cv2.resize(BLo,(w,h),interpolation=cv2.INTER_AREA)).astype(np.float32);BH=cv2.resize(cv2.imread(f'{d}/{k}_bh.png')[:,:,:3],(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);BLb=cv2.GaussianBlur(BL,(0,0),1.);Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    def lapis(n):
        f=cv2.imread(f'{d}/{k}_{n:04d}.png',-1);ad=f[...,3]>0 if f.shape[2]==4 else f.max(2)>=0;f=f[:,:,:3];ys=np.where(ad.mean(1)>.02)[0];xs=np.where(ad.mean(0)>.02)[0];y0,y1,x0,x1=ys[0]+2 if ys[0] else 0,ys[-1]-1 if ys[-1]<h-1 else h,xs[0]+2 if xs[0] else 0,xs[-1]-1 if xs[-1]<w-1 else w
        g=BL.copy();g[y0:y1,x0:x1]=f[y0:y1,x0:x1];D=cv2.GaussianBlur(g,(0,0),1.)-BLb;m=(np.abs(D).max(2)>17).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K3);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,E,iterations=3)
        nn,lb,st,_=cv2.connectedComponentsWithStats(m);m=np.r_[False,st[1:,4]>90][lb].astype(np.uint8);nn,lb,st,_=cv2.connectedComponentsWithStats(1-m);m=np.maximum(m,np.r_[False,st[1:,4]<900][lb].astype(np.uint8));m=cv2.GaussianBlur(cv2.dilate(m,E).astype(np.float32),(0,0),1.3)
        kc=lambda x:cv2.resize(x,(w//3,h//3),interpolation=cv2.INTER_AREA);l_=(1-cv2.dilate((m>.02).astype(np.uint8),E)).astype(np.float32);s=cv2.GaussianBlur(kc((g-BL)*l_[...,None]),(0,0),3.)/(cv2.GaussianBlur(kc(l_),(0,0),3.)[...,None]+.02)
        t=np.zeros((h,w),np.float32);a=int(.03*w);t[(y0+a if y0 else 0):(y1-a if y1<h else h),(x0+a if x0 else 0):(x1-a if x1<w else w)]=1;t=cv2.GaussianBlur(kc(t),(0,0),4.)[...,None];s=np.sign(s)*np.maximum(0,np.abs(s)-1.2)*t
        return g,m,s
    def jadi(g,m,s):m=np.clip(up(m,cv2.INTER_LINEAR),0,1)[...,None];s=up(s,cv2.INTER_LINEAR);return np.clip(BH*(1-m)+up(g)*m+s*(1-m),0,255).astype(np.uint8)
    P=None;tl=lambda n,x:cv2.imwrite(f'{o}/{k}_{n:04d}.png',x,[cv2.IMWRITE_PNG_COMPRESSION,1])
    for n in v:
        A=lapis(n)
        if n!=awal:tl(n,jadi(*A))
        if P and 2<=n-P[0]<=3:
            F=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);h_=lambda L:cv2.cvtColor(np.clip(L[0]*L[1][...,None]+110*(1-L[1][...,None]),0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY);g0,g1=h_(P[1]),h_(A);f,r=F.calc(g0,g1,None),F.calc(g1,g0,None)
            for j in range(P[0]+1,n):
                u=(j-P[0])/(n-P[0]);wp=lambda x,q,a:cv2.remap(x,X-a*q[...,0],Y-a*q[...,1],cv2.INTER_CUBIC if x.ndim==3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);ma,mb=wp(P[1][1],f,u)*(1-u),wp(A[1],r,1-u)*u;t=(wp(P[1][0],f,u)*ma[...,None]+wp(A[0],r,1-u)*mb[...,None])/(ma+mb+1e-5)[...,None];tl(j,jadi(t,ma+mb,P[1][2]*(1-u)+A[2]*u))
        elif P and n-P[0]>3:print(k,'BOLONG',P[0],n,flush=True)
        P=(n,A)
    return k,v[0],v[-1]
if __name__=='__main__':
    o=os.path.abspath(sys.argv[1]);os.makedirs(o,exist_ok=True);J=[]
    for a in sys.argv[2:]:
        d,ks=a.split(':')
        for k in ks.split(','):
            v=sorted(int(p[-8:-4]) for p in glob.glob(f'{d}/{k}_[0-9][0-9][0-9][0-9].png'))
            if v and os.path.exists(f'{d}/{k}_bh.png'):J+=[(o,d,k,v[max(0,i-1):i+16],v[i-1] if i else -1) for i in range(0,len(v),16)]
            else:print(k,'BELUM ADA')
    with Pool(int(os.environ.get('P','4'))) as p:
        for r in p.imap_unordered(garap,J,1):print(*r,flush=True)
