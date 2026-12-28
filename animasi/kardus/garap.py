"""python3 garap.py FOLDER [SHOT...]: render 12 gambar per detik, 4 proses, yang sudah jadi dilewati. LEBIH=1.3 menambah cadangan panjang (sebelum suara asli masuk)"""
import sys,os,json,subprocess,time
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/kardus');O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));J=[];LB=float(os.environ.get('LEBIH','1'));LGK=os.environ.get('LENGKAP');TENANG='B3 C1 C2 D3 D5 E1 F1 F2 F3 F4 F5 G1 H1 H2 H3 I2 I3 I4 I5 J1 J3 J4 J5 K1 K2 K3 K5 K6'.split()   # tanpa LENGKAP=1 adegan tenang diselang satu gambar dulu
import PIL.Image as I_
pc=lambda s:str(round(I_.open(f'{O}/_dasar_{s}.png').size[0]/10.8)) if os.path.exists(f'{O}/_dasar_{s}.png') else os.environ.get('PC','50')
for s in sys.argv[2:] or list(N):
    m=[f for f in range(int(N[s]*LB)) if (LGK or f%2==0) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    J+=[(s,m)] if m else []
os.environ.get('URUT') or J.sort(key=lambda q:-len(q[1]));print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
def r(q):
    s,f=q;e={**os.environ,'PC':pc(s),'SPP':os.environ.get('SPP','1'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))};c=subprocess.run(['python3','set.py',s,'0','0',O],env=e,capture_output=True,text=True);open(f'{O}/_log_{s}.txt','w').write(c.stdout[-6000:]);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(int(os.environ.get('NP','4'))).map(r,J,chunksize=1);print('SELESAI',flush=True)
