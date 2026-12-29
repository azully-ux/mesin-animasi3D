"""python3 panggang.py : panggang orang & gang ke .blend (sekali saja)"""
import subprocess,os,sys
from multiprocessing.pool import ThreadPool
r=lambda n:(n,subprocess.run(['python3','set.py','PG_'+n,'0','0','uji'],env={**os.environ,'FR':'','OMP_NUM_THREADS':'1'},stderr=subprocess.STDOUT,stdout=subprocess.PIPE,text=True).stdout[-300:]) #_output=True,text=True).stdout[-300:])
for n,o in ThreadPool(4).imap(r,sys.argv[1:] or ('tm0','tm1','tm2','tm3','tw0','tw1','tw2','tw3','tw4','bocah','bocahk','bocahp','gang')):print(n,o.strip()[-150:],os.path.exists(f'orang_{n}.blend'),flush=True)
