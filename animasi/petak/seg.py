"""seg.py: gabung per adegan begitu gambarnya lengkap (NP proses)"""
import os,sys,json,subprocess,time
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/petak');F=sys.argv[1]
exec(compile(open('urutan.py').read().split("if __name__")[0],'urutan','exec'))
def siap(i):
    for j in(i,i-1):
        if j<0:continue
        k,ts,d,z,g,src,ml=SH[j]
        if src=='-':continue
        a,b=int(ml*12),min(N[src]-1,int((ml+d)*12+1e-4));a=min(a,N[src]-1)
        if any(not os.path.exists(f'{F}/{src}_{f:04d}.png') for f in range(a,b+1)):return False
    return True
import threading;LK=threading.Lock();SDH=set(k[0] for k in SH if os.path.exists(f'{F}/seg/{k[0]}.mp4'));t0=time.time()
def kerja(_):
    while 1:
        with LK:
            q=[i for i,s in enumerate(SH) if s[0] not in SDH];p=[i for i in q if siap(i)]
            if not q:return
            if p:SDH.add(SH[p[0]][0])
        if not p:time.sleep(3);continue
        k=SH[p[0]][0];t=time.time();c=subprocess.run(['python3','gabung.py',F,'seg:'+k],capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'});print(k,c.returncode,round(time.time()-t,1),round(SH[p[0]][2]*60),'' if c.returncode==0 else c.stderr[-300:],flush=True)
ThreadPool(int(sys.argv[2])).map(kerja,range(int(sys.argv[2])));print('SEG SELESAI',flush=True)
