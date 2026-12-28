"""python3 garap.py FOLDER [SHOT...]: render; 4 proses; yang sudah jadi dilewati. PC/SPP dari lingkungan"""
import sys,os,json,subprocess,time
from multiprocessing.pool import ThreadPool
os.chdir('/home/user/animasi/terakhir');O=os.path.abspath(sys.argv[1]);os.makedirs(O,exist_ok=True);N=json.load(open('jumlah.json'));WK=json.load(open('waktu.json'));N['I1k']=N['I1'];CEPAT={'B1':[(int(WK['R1']*24)-10,999)],'B3':[(0,999)],'C1':[(0,24)],'C1b':[(0,999)],'C2':[(0,999)],'C3':[(0,999)],'C4':[(0,999)],'C5':[(12,999)],'C6':[(0,999)],'C7':[(0,999)],'C8':[(0,999)],'D3':[(int(WK['besok']*24)-4,999)],'D4':[(0,999)],'I1k':[(0,999)],'H2':[(0,999)]};J=[];KS=os.environ.get('KASAR')
for s in sys.argv[2:] or [k for k in N]:
    n=N[s];m=[f for f in range(int(WK['bocil']*24) if s=='I1k' else 0,n) if (f%2==0 or f==n-1 or (not KS and any(a<=f<b for a,b in CEPAT.get(s,[])))) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    if s=='I1' :m=[f for f in m if f<=int((WK['bocil']+1.6)*24)]
    k=max(1,round(len(m)/24));J+=[(s,m[i*len(m)//k:(i+1)*len(m)//k]) for i in range(k)] if m else []
print('tugas',len(J),'gambar',sum(len(m) for _,m in J),flush=True);t0=time.time()
if os.environ.get('CEK'):sys.exit()
def r(q):
    s,f=q;c=subprocess.run(['python3','set.py',s,'0','0',O],env={**os.environ,'O':O,'FULL':'1','PC':os.environ.get('PC','60'),'SPP':os.environ.get('SPP','3'),'TH':'1','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','FR':','.join(map(str,f))},capture_output=True,text=True);print(s,len(f),c.returncode,round(time.time()-t0),'' if c.returncode==0 else c.stderr[-400:],flush=True)
ThreadPool(4).map(r,sorted(J,key=lambda q:-len(q[1])),chunksize=1);print('SELESAI',flush=True)
