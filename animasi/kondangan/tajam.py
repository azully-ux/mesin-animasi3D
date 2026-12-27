import subprocess,ast,os,sys
from multiprocessing.pool import ThreadPool
P='/home/user/animasi/alat/';O=os.path.abspath('simpan')
o=subprocess.run(['python3',P+'robek.py','simpan'],capture_output=True,text=True).stdout;J=[];tot=0
for l in o.splitlines():
    if ' [' not in l:continue
    k,v=l.split(' ',1);m=[a+1 for a,b,c in ast.literal_eval(v) if c>3000]
    if m:print(k,m,flush=True);tot+=len(m);J+=[(k,m[i:i+14]) for i in range(0,len(m),14)]
print('total',tot,flush=True)
if 'n' in sys.argv:sys.exit()
def mutu(O,s):   # adegan yang gambarnya sudah ada ikut ukuran itu, sisanya 50% 2 sampel (cepat)
    import glob,struct
    p=sorted(glob.glob(f'{O}/{s}_*.png'));w=struct.unpack('>I',open(p[0],'rb').read(20)[16:20])[0] if p else 540
    return {'PC':str(round(w/10.8)),'SPP':'2'}
r=lambda q:subprocess.run(['python3','set.py',q[0],'0','0',O],env={**os.environ,'O':O,'FULL':'1',**mutu(O,q[0]),'TH':'1','FR':','.join(map(str,q[1]))},capture_output=True).returncode
print(ThreadPool(4).map(r,sorted(J,key=lambda q:-len(q[1])),chunksize=1))
