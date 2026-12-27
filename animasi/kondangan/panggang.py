import subprocess
from multiprocessing.pool import ThreadPool
r=lambda n:print(n,[l for l in subprocess.run(['python3','set.py','PG_'+n,'0','0','/tmp'],env={**__import__('os').environ,'FR':'0','PC':'5','SPP':'1','OMP_NUM_THREADS':'1'},capture_output=True,text=True).stdout.splitlines() if 'LOG' in l],flush=True)
import sys;ThreadPool(4).map(r,sys.argv[1:] or ['tw0','tw1','tw2','tw3','tw4','tm0','tm2','tm3','lat0','lat1','lat2'],chunksize=1)
