"""python3 garap.py FOLDER [SHOT...]: render 12 gambar per detik, 4 proses, yang sudah jadi dilewati. LEBIH=1.2 menambah cadangan panjang"""
import sys,os,json,subprocess,time,re
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/petak');O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));J=[];LB=float(os.environ.get('LEBIH','1'))
A_=open('adegan.py').read();PN={k for k in N if re.search(r"PENUH=True|lautan\(|genteng_\(|diperahu\(|_naik\(",A_.split(f"@shotnya('{k}')",1)[1].split('@shotnya',1)[0])}
for s in sys.argv[2:] or list(N):
    m=[f for f in range(int(N[s]*LB)) if not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    k=max(1,round(len(m)/22)) if s in PN else 1;J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
def r(q):
    s,f=q;e={**os.environ,'PC':os.environ.get('PC','60'),'SPP':os.environ.get('SPP','3'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))};c=subprocess.run(['python3','set.py',s,'0','0',O],env=e,capture_output=True,text=True);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(int(os.environ.get('NP','4'))).map(r,J,chunksize=1);print('SELESAI',flush=True)
