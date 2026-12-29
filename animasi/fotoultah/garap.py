"""python3 garap.py FOLDER SHOT... : semua gambar dirender asli (24 fps), 4 proses; latar kosong sekali per shot; album = satu gambar halus"""
import sys,os,json,subprocess,time
from multiprocessing.pool import ThreadPool
O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);os.makedirs('diam',exist_ok=True);N=json.load(open('jumlah.json'));J=[]
ada=lambda p:os.path.exists(p) and os.path.getsize(p)>1000
for s in sys.argv[2:]:
    if s not in N:
        if not ada(f'diam/{s}_0000.png'):J.append((s,'DIAM'))
        continue
    if not ada(f'{O}/{s}_bh.png'):J.append((s,'LB'))
    m=[f for f in range(N[s]) if not ada(f'{O}/{s}_{f:04d}.png')];k=max(1,round(len(m)/26));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J if isinstance(m,list)),flush=True);t0=time.time()
def r(q):
    s,f=q;e={**os.environ,'O':O,'PC':os.environ.get('PC','75'),'SPP':os.environ.get('SPP','4'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}
    e.update({'LB':os.environ.get('LBS','24')} if f=='LB' else {'FR':'0','PC':'100','SPP':'24','BTS':'0','O':os.path.abspath('diam')} if f=='DIAM' else {'FR':','.join(map(str,f))})
    c=subprocess.run(['python3','set.py',s,'0','0',e['O']],env=e,capture_output=True,text=True);print(s,f if isinstance(f,str) else len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(4).map(r,sorted(J,key=lambda q:-99 if q[1]=='LB' else -50 if q[1]=='DIAM' else 0),chunksize=1);print('SELESAI',flush=True)
