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
r=lambda q:subprocess.run(['python3','set.py',q[0],'0','0',O],env={**os.environ,'O':O,'FULL':'1','PC':'60','SPP':'3','TH':'1','FR':','.join(map(str,q[1]))},capture_output=True).returncode
print(ThreadPool(4).map(r,sorted(J,key=lambda q:-len(q[1])),chunksize=1))
