"""python3 isi.py FOLDER : isi frame kosong di antara dua frame dengan interpolasi gerak (optical flow)"""
import sys,os,re,glob,numpy as np,cv2
cv2.setNumThreads(1);d=sys.argv[1];only=sys.argv[2:]
def antara(a,b,s):
    g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b)];F=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);f=F.calc(g[0],g[1],None);r=F.calc(g[1],g[0],None);h,w=g[0].shape;Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    A=cv2.remap(a,X-s*f[...,0],Y-s*f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);B=cv2.remap(b,X-(1-s)*r[...,0],Y-(1-s)*r[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return np.clip(A*(1-s)+B.astype(np.float32)*s,0,255).astype(np.uint8)
if __name__=='__main__':
    S={}
    for p in glob.glob(d+'/*_[0-9][0-9][0-9][0-9].png'):k,n=re.match(r'(.+)_(\d+)\.png',os.path.basename(p)).groups();S.setdefault(k,[]).append(int(n))
    for k,v in S.items():
        if only and k not in only:continue
        v.sort();c=0
        for a,b in zip(v,v[1:]):
            if 1<b-a<=3:
                A,B=[cv2.imread(f'{d}/{k}_{n:04d}.png')[:,:,:3] for n in(a,b)]
                for n in range(a+1,b):cv2.imwrite(f'{d}/{k}_{n:04d}.png',antara(A,B,(n-a)/(b-a)));c+=1
            elif b-a>3:print(k,'BOLONG',a,b)
        print(k,'diisi',c,flush=True)
