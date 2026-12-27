"""python3 tambal.py FOLDER SHOT... : render ulang gambar yang hilang (aturan LANG: genap, terakhir, dan rentang CEPAT)"""
import sys,os,re,json,subprocess
from multiprocessing.pool import ThreadPool
O=os.path.abspath(sys.argv[1]);N=json.load(open('jumlah.json'));C=eval('dict('+re.search(r'CEPAT\.update\((.*?)\)\n',open('adegan.py').read()+'\n').group(1)+')')
kurang={}
for s in sys.argv[2:]:
    n=N[s];m=[f for f in range(n) if (f%2==0 or f==n-1 or any(a<=f<b for a,b in C.get(s,[]))) and not(os.path.exists(f'{O}/{s}_{f:04d}.png') and os.path.getsize(f'{O}/{s}_{f:04d}.png')>1000)]
    if m:kurang[s]=m
print('kurang',kurang,flush=True)
if '-n' in os.environ.get('CEK',''):sys.exit()
def mutu(O,s):   # adegan yang gambarnya sudah ada ikut ukuran itu, sisanya 50% 2 sampel (cepat)
    import glob,struct
    p=sorted(glob.glob(f'{O}/{s}_*.png'));w=struct.unpack('>I',open(p[0],'rb').read(20)[16:20])[0] if p else 540
    return {'PC':str(round(w/10.8)),'SPP':'2'}
def r(q):s,f=q;return subprocess.run(['python3','set.py',s,'0','0',O],env={**os.environ,'O':O,'FULL':'1',**mutu(O,s),'TH':'1','FR':','.join(map(str,f))},capture_output=True).returncode
print(ThreadPool(4).map(r,[(s,m[i:i+22]) for s,m in kurang.items() for i in range(0,len(m),22)],chunksize=1))
