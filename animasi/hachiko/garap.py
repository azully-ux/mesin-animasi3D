"""python3 garap.py FOLDER [SHOT...]: render semua gambar 24 fps (tanpa isi gerak, supaya latar tidak berdistorsi); 4 proses; yang sudah jadi dilewati"""
import sys,os,json,subprocess,time
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/hachiko');O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));J=[]
for s in sys.argv[2:] or list(N):
    m=[f for f in range(N[s]) if not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    k=max(1,round(len(m)/40));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
def r(q):
    s,f=q;c=subprocess.run(['python3','set.py',s,'0','0',O],env={**os.environ,'O':O,'FULL':'1','PC':os.environ.get('PC','60'),'SPP':os.environ.get('SPP','3'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))},capture_output=True,text=True);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(4).map(r,J,chunksize=1);print('SELESAI',flush=True)
