"""python3 garap.py FOLDER SHOT... : render akhir; 4 proses, tiap potong ~24 gambar"""
import sys,os,re,json,subprocess,time
from multiprocessing.pool import ThreadPool
O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));C=eval('dict('+re.search(r'CEPAT\.update\((.*?)\)\n',open('adegan.py').read()).group(1)+')')
J=[]
for s in sys.argv[2:]:
    n=N[s];m=[f for f in range(n) if (f%2==0 or f==n-1 or any(a<=f<b for a,b in C.get(s,[]))) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    k=max(1,round(len(m)/32));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
if 'n' in os.environ.get('CEK',''):sys.exit()
def mutu(O,s):   # adegan yang gambarnya sudah ada ikut ukuran itu, sisanya 50% 2 sampel (cepat)
    import glob,struct
    p=sorted(glob.glob(f'{O}/{s}_*.png'));w=struct.unpack('>I',open(p[0],'rb').read(20)[16:20])[0] if p else 540
    return {'PC':str(round(w/10.8)),'SPP':'2'}
MU={s:mutu(O,s) for s in sys.argv[2:]}
def r(q):
    s,f=q;c=subprocess.run(['python3','set.py',s,'0','0',O],env={**os.environ,'O':O,'FULL':'1',**MU[s],'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))},capture_output=True,text=True);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(4).map(r,sorted(J,key=lambda q:-len(q[1])),chunksize=1);print('SELESAI',flush=True)
