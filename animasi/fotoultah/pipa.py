"""satukan & encode tiap shot begitu gambarnya lengkap (jalan barengan garap.py)"""
import os,json,subprocess,time
from multiprocessing.pool import ThreadPool
N=json.load(open('jumlah.json'));S_=list(json.load(open('waktu.json'))['_d']);os.makedirs('ruas',exist_ok=True);t0=time.time()
lama=lambda p:os.path.exists(p) and os.path.getmtime(p)<time.time()-3
def siap(s):
    if s[0] in 'XT':return True
    if s not in N:return lama(f'diam/{"A2" if s=="A2b" else s}_0000.png')
    return lama(f'akhir/{s}_bh.png') and all(lama(f'akhir/{s}_{f:04d}.png') for f in range(N[s]))
def kerja(s):
    e={**os.environ,'P':'1','OMP_NUM_THREADS':'1'};r=[]
    if s in N:r.append(subprocess.run(['nice','-n','4','python3','satu.py','jadi',f'akhir:{s}'],env=e,capture_output=True,text=True))
    r.append(subprocess.run(['nice','-n','4','python3','ruas.py','jadi',s,f'ruas/{s}.mp4'],env=e,capture_output=True,text=True));print(s,[x.returncode for x in r],[x.stdout.split('\n')[-2:-1] for x in r],''.join(x.stderr[-300:] for x in r if x.returncode),round(time.time()-t0),flush=True)
sisa=[s for s in S_ if not os.path.exists(f'ruas/{s}.mp4')];P=ThreadPool(2);J=[]
while sisa:
    for s in list(sisa):
        if siap(s):sisa.remove(s);J.append(P.apply_async(kerja,(s,)))
    time.sleep(2)
[j.get() for j in J];print('PIPA SELESAI',flush=True)
