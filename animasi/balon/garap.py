"""python3 garap.py FOLDER [SHOT...] : semua gambar dirender asli 1080x1920 24 fps, 4 proses; aman diulang kalau mati di tengah"""
import sys,os,json,subprocess,time
from multiprocessing.pool import ThreadPool
O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));J=[]
ada=lambda p:os.path.exists(p) and os.path.getsize(p)>1000
for s in sys.argv[2:] or [s for s in N if s[0]!='X']:
    m=[f for f in range(N[s]) if not ada(f'{O}/{s}_{f:04d}.png')];k=max(1,round(len(m)/30));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
tot=sum(len(m) for _,m in J);print('tugas',len(J),'gambar',tot,flush=True);t0=time.time();jd=[0]
def r(q):
    s,f=q;e={**os.environ,'PC':os.environ.get('PC','100'),'SPP':os.environ.get('SPP','1'),'TH':os.environ.get('TH','1'),'OMP_NUM_THREADS':os.environ.get('TH','1'),'OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))}
    c=subprocess.run(['nice','-n','5','python3','set.py',s,'0','0',O],env=e,capture_output=True,text=True);jd[0]+=len(f);d=time.time()-t0;print(s,len(f),c.returncode,f'{jd[0]}/{tot}',round(d/60),'mnt, sisa',round(d/jd[0]*(tot-jd[0])/60),'mnt','' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(int(os.environ.get('NP','4'))).map(r,J,chunksize=1);print('GAGAL' if any(not ada(f'{O}/{s}_{f:04d}.png') for s,m in J for f in m) else 'SELESAI',flush=True)
