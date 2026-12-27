"""POV Remote Waktu. python3 set.py SHOT awal akhir folder"""
import os,sys
_t=open('/home/user/animasi/tidur/set.py').read();exec(compile(_t.split("exec(compile(open(TD+'bantu.py')")[0],'tset','exec'))
RD='/home/user/animasi/remote/';_b=open(TD+'bantu.py').read().replace("TD+'suara.json'","RD+'suara_pakai.json'");exec(compile(_b,'bantu','exec'))
from mathutils import Matrix as MX


for f in('benda.py','rumah.py','pegang.py','jepit.py','kuku.py','pasar.py','tokoh2.py'):exec(compile(open(RD+f).read(),f,'exec'))
_T=[0]
TK3,TK4,TK5,TK1,TK2=[float(x) for x in open(RD+'waktu.txt').read().split()]
exec(compile(open(RD+'adegan.py').read(),'adegan','exec'))
_upd=upd
def upd(t):_T[0]=t;_upd(t)
CEPAT={'F2':[(24,46),(200,262)],'F4':[(66,100),(212,262)],'H3':[(44,58)],'F3':[(0,84)],'E1':[(68,97)],'D2':[(0,54)],'A1':[(0,22)],'A2':[(0,30),(64,108)],'A4':[(12,40),(int(TK4*24)-2,int(TK4*24)+22)],'A5':[(int(TK5*24)-2,999)],'C1':[(0,16),(int(TK1*24)+20,int(TK1*24)+38)],'C3':[(0,60)]}
def LANG(a,b):   # gerak pelan: selang satu; gerak cepat: semua gambar
    import json as j_;n=j_.load(open(RD+'jumlah.json'))[shot];lk=3 if shot=='H4' or (shot=='F3' and a>=130) else 2;return [f for f in range(a,b) if f%lk==0 or f==n-1 or any(x<=f<y for x,y in CEPAT.get(shot,[]))]
_tail=open('/home/user/animasi/parkir/set.py').read().split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=20").replace("P=[h.o.matrix_world","P_b=[h.o.matrix_world").replace("P+=[c.matrix","P_b+=[c.matrix").replace("for p in P:","for p in P_b:").replace("else range(a,b)","else LANG(a,b)").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False")
if not S.camera:upd(0)
os.environ.setdefault('EV','0.18')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'))
