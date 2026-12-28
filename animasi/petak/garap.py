"""python3 garap.py FOLDER [SHOT...]: render 12 gambar per detik, 4 proses, yang sudah jadi dilewati. LEBIH=1.2 menambah cadangan panjang"""
import sys,os,json,subprocess,time,re
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/petak');O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));J=[];LB=float(os.environ.get('LEBIH','1'))
A_=open('adegan.py').read();PN={k for k in N if re.search(r"PENUH=True|lautan\(|genteng_\(|diperahu\(|_naik\(",A_.split(f"@shotnya('{k}')",1)[1].split('@shotnya',1)[0])}
SLG=set((os.environ.get('SELANG') or 'G2 H1 H3 I1 I4 J2 J5 K1 K2 K4 K5 K9').split())   # gerakan pelan: selang satu gambar, sisanya diisi
sys.path.insert(0,'/home/user/animasi/tidur');import cv2;from isi import antara
def isikan(s):
    v=[f for f in range(N[s]) if os.path.exists(f'{O}/{s}_{f:04d}.png')]
    for a,b in zip(v,v[1:]):
        if b-a==2:p=f'{O}/{s}_{a+1:04d}.png';A,B=[cv2.imread(f'{O}/{s}_{q:04d}.png') for q in(a,b)];t_=f'{O}/_i_{s}_{os.getpid()}_{a}.png';cv2.imwrite(t_,antara(A,B,.5) if A.shape==B.shape else A);os.replace(t_,p)
for s in sys.argv[2:] or list(N):
    m=[f for f in range(int(N[s]*LB)) if (s not in SLG or f%2==0 or f==N[s]-1) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    k=max(1,round(len(m)/45)) if s in PN else 1;J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
def r(q):
    s,f=q;e={**os.environ,'PC':os.environ.get('PC','60'),'SPP':os.environ.get('SPP','3'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))};c=subprocess.run(['python3','set.py',s,'0','0',O],env=e,capture_output=True,text=True);s in SLG and isikan(s);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
J.sort(key=lambda q:0 if any(os.path.exists(f'{O}/_dasar_{q[0]}.png') for _ in (0,)) else 1);ThreadPool(int(os.environ.get('NP','4'))).map(r,J,chunksize=1);[isikan(s) for s in SLG];print('SELESAI',flush=True)
