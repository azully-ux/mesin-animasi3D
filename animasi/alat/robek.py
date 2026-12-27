import sys,glob,re,os,json,cv2,numpy as np
from multiprocessing import Pool
D=sys.argv[1]
def asli(p): return b'tEXt' in open(p,'rb').read(6000)
fs=sorted(glob.glob(D+'/*_[0-9][0-9][0-9][0-9].png'))
A={p:asli(p) for p in fs}
S={}
for p in fs:
    k,n=re.match(r'(.+)_(\d+)\.png',os.path.basename(p)).groups();S.setdefault(k,{})[int(n)]=A[p]
job=[]
for k,v in S.items():
    r=[n for n in sorted(v) if v[n]]
    for a,b in zip(r,r[1:]):
        if b-a>1: job.append((k,a,b))
def f(j):
    cv2.setNumThreads(1);k,a,b=j
    x,y=[cv2.imread(f'{D}/{k}_{n:04d}.png')[:,:,:3] for n in(a,b)]
    x,y=[cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for i in(x,y)]
    g=[cv2.cvtColor(i,cv2.COLOR_BGR2GRAY) for i in(x,y)]
    F=cv2.DISOpticalFlow_create(1);u=F.calc(g[0],g[1],None);w=F.calc(g[1],g[0],None);h,W=g[0].shape;Y,X=np.mgrid[0:h,0:W].astype(np.float32)
    A_=cv2.remap(x,X-.5*u[...,0],Y-.5*u[...,1],1,borderMode=1);B_=cv2.remap(y,X-.5*w[...,0],Y-.5*w[...,1],1,borderMode=1)
    e=cv2.blur(np.abs(A_.astype(np.float32)-B_).max(2),(9,9));lum=max(g[0].mean(),30)
    return k,a,b,int((e/lum*110>30).sum())
with Pool(4) as p: R=p.map(f,job)
json.dump(R,open(os.path.dirname(D)+'/robek.json','w'))
print({k:(len(v),sum(v.values())) for k,v in S.items()})
from collections import defaultdict
d=defaultdict(list)
for k,a,b,s in R:d[k].append((a,b,s))
for k,v in d.items():print(k,[x for x in v if x[2]>80])
