"""python3 garap.py FOLDER SHOT... : render akhir; 4 proses, tiap potong ~24 gambar"""
import sys,os,re,json,subprocess,time
from multiprocessing.pool import ThreadPool
O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));WK=json.load(open('waktu.json'));C=eval(re.search(r'CEPAT\.update\((\{.*?\})\)\n',open('adegan.py').read()).group(1));J=[]
for s in sys.argv[2:]:
    n=N[s];m=[f for f in range(n) if (f%2==0 or f==n-1 or any(a<=f<b for a,b in C.get(s,[]))) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    k=max(1,round(len(m)/24));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []

for s in sys.argv[2:]:   # latar kosong: murah + mahal
    if not os.path.exists(f'{O}/{s}_bh.png'):J.insert(0,(s,'LB'))
print('tugas',len(J),'gambar',sum(len(m) for _,m in J if m!='LB'),flush=True);t0=time.time()
if 'n' in os.environ.get('CEK',''):sys.exit()
def r(q):
    s,f=q;e={**os.environ,'O':O,'PC':os.environ.get('PC','75'),'SPP':os.environ.get('SPP','4'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'};e.update({'LB':os.environ.get('LBS','24')} if f=='LB' else {'FR':','.join(map(str,f))})
    c=subprocess.run(['python3','set.py',s,'0','0',O],env=e,capture_output=True,text=True);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(4).map(r,sorted(J,key=lambda q:-99 if q[1]=='LB' else -len(q[1])),chunksize=1);print('SELESAI',flush=True)
