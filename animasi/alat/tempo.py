import sys,glob,os,numpy as np,cv2
sys.path.insert(0,'/home/user/animasi/tidur');sys.argv=['x','x']
from isi import antara
from multiprocessing import Pool
L='/home/user/animasi/remote2/lama_b3/B3_%04d.png';O='/home/user/animasi/remote2/simpan/B3_%04d.png'
w=.15;o=[0]+[w+x for x in(0,.38,.645,.88,1.105,1.455,1.77,2.235,2.52)]+[73/24];n=[0]+[w+x for x in(0,.34,.59,1.055,1.445,1.845,2.195,2.65,3.30)]+[92/24]
R=lambda i:cv2.imread(L%i)[:,:,:3]
def f(i):
    u=np.interp(i/24,n,o)*24;a=min(int(u+1e-6),73);s=float(u-a)
    cv2.imwrite(O%i,R(a) if s<.12 or a==73 else R(a+1) if s>.88 else antara(R(a),R(a+1),s))
if __name__=='__main__':
    for p in glob.glob(O.replace('%04d','[0-9]*')):os.remove(p)
    Pool(4).map(f,range(93));print(len(glob.glob(O.replace('%04d','[0-9]*'))))
