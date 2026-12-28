"""satukan & encode tiap shot begitu gambarnya lengkap"""
import os,glob,json,re,subprocess,time,sys
from multiprocessing.pool import ThreadPool
N=json.load(open('jumlah.json'));DR='A2 A4 A5 B1 B2 B3 D0 D1 D2 D6 E1 E3 E4 G1'.split();C=eval(re.search(r'CEPAT\.update\((\{.*?\})\)\n',open('adegan.py').read(),re.S).group(1),{'WK':json.load(open('waktu.json'))})
os.makedirs('ruas',exist_ok=True);t0=time.time()
def siap(s):
    d='awal' if s in DR else 'akhir'
    if not os.path.exists(f'{d}/{s}_bh.png') or time.time()-os.path.getmtime(f'{d}/{s}_bh.png')<3:return False
    if d=='awal':return True
    n=N[s];P=[f'{d}/{s}_{f:04d}.png' for f in range(n) if f%2==0 or f==n-1 or any(a<=f<b for a,b in C.get(s,[]))];return all(os.path.exists(p) for p in P) and max(os.path.getmtime(p) for p in P)<time.time()-2
def kerja(s):
    d='awal' if s in DR else 'akhir';e={**os.environ,'P':'1','OMP_NUM_THREADS':'1'}
    a=subprocess.run(['nice','-n','4','python3','satu.py','jadi',f'{d}:{s}'],env=e,capture_output=True,text=True);b=subprocess.run(['nice','-n','4','python3','ruas.py','jadi',s,f'ruas/{s}.mp4'],env=e,capture_output=True,text=True);print(s,a.returncode,b.returncode,[l for l in a.stdout.split('\n') if 'BOLONG' in l or 'BELUM' in l],b.stdout.split('\n')[-2:-1],(a.stderr+b.stderr)[-300:] if a.returncode or b.returncode else '',round(time.time()-t0),flush=True)
sisa=list(N);P=ThreadPool(4);J=[]
while sisa:
    for s in list(sisa):
        if siap(s):sisa.remove(s);J.append(P.apply_async(kerja,(s,)))
    time.sleep(1)
[j.get() for j in J];print('PIPA SELESAI',flush=True)
