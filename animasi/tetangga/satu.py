"""python3 satu.py MENTAH HASIL [SHOT..] : tokoh ditempel ke latar halus yang diam; gambar sela hanya menggeser lapisan tokoh"""
import sys,os,re,glob,json,numpy as np,cv2
from multiprocessing import Pool
cv2.setNumThreads(1);d,o=[os.path.abspath(x) for x in sys.argv[1:3]];os.makedirs(o,exist_ok=True);W,H=1080,1920;N=json.load(open('jumlah.json'))
ss=lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def garap(q):
    k,v=q;rd=lambda p:cv2.resize(cv2.imread(p)[:,:,:3],(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);BL,BH=rd(f'{d}/{k}_bl.png'),rd(f'{d}/{k}_bh.png');E=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    def lapis(n):
        f=rd(f'{d}/{k}_{n:04d}.png');D=cv2.GaussianBlur(f,(0,0),1.6)-cv2.GaussianBlur(BL,(0,0),1.6);a=np.abs(D).max(2);m=(a>17).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,E,iterations=3)
        nn,lb,st,_=cv2.connectedComponentsWithStats(m);ok=np.r_[False,st[1:,4]>260];m=ok[lb].astype(np.uint8);inv=1-m;nn,lb,st,_=cv2.connectedComponentsWithStats(inv);ok=np.r_[False,st[1:,4]<2600];m=np.maximum(m,ok[lb].astype(np.uint8));m=cv2.GaussianBlur(cv2.dilate(m,E).astype(np.float32),(0,0),2.2)[...,None]
        kc=lambda x:cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA);l_=(1-cv2.dilate((m[...,0]>.02).astype(np.uint8),E)).astype(np.float32);b_=cv2.GaussianBlur(kc((f-BL)*l_[...,None]),(0,0),3.5)/(cv2.GaussianBlur(kc(l_),(0,0),3.5)[...,None]+.02);s=cv2.resize(b_,(W,H),interpolation=cv2.INTER_LINEAR);s=np.sign(s)*np.maximum(0,np.abs(s)-1.2);return f,m,s
    jadi=lambda f,m,s:np.clip(BH*(1-m)+f*m+s*(1-m),0,255).astype(np.uint8);P=None;c=0;tl=lambda n,x:cv2.imwrite(f'{o}/{k}_{n:04d}.png',x,[cv2.IMWRITE_PNG_COMPRESSION,1])
    for n in v:
        A=lapis(n);tl(n,jadi(*A))
        if P and n-P[0]==2:
            F=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);h_=lambda L:cv2.cvtColor(np.clip(L[0]*L[1]+110*(1-L[1]),0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY);g0,g1=h_(P[1]),h_(A);f,r=F.calc(g0,g1,None),F.calc(g1,g0,None)
            wp=lambda x,q:cv2.remap(x,X-.5*q[...,0],Y-.5*q[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);t=[];ma,mb=wp(P[1][1],f)[...,None],wp(A[1],r)[...,None];w=ma+mb+1e-5;t=(wp(P[1][0],f)*ma+wp(A[0],r)*mb)/w;tl(n-1,jadi(t,(ma+mb)/2,(P[1][2]+A[2])/2));c+=1
        elif P and n-P[0]>2:print(k,'BOLONG',P[0],n)
        P=(n,A)
    return k,len(v),c
if __name__=='__main__':
    S={}
    for p in glob.glob(d+'/*_[0-9][0-9][0-9][0-9].png'):k,n=re.match(r'(.+)_(\d+)\.png',os.path.basename(p)).groups();S.setdefault(k,[]).append(int(n))
    J=[(k,sorted(v)) for k,v in S.items() if (not sys.argv[3:] or k in sys.argv[3:]) and os.path.exists(f'{d}/{k}_bh.png')]
    with Pool(3) as p:
        for r in p.imap_unordered(garap,sorted(J,key=lambda q:-len(q[1])),1):print(*r,flush=True)
