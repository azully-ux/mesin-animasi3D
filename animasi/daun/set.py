"""Kota di Atas Daun. python3 set.py SHOT awal akhir folder"""
import os,sys
_t=open('/home/user/animasi/tidur/set.py').read();exec(compile(_t.split("exec(compile(open(TD+'bantu.py')")[0],'tset','exec'))
RD='/home/user/animasi/daun/';import json;_b=open(TD+'bantu.py').read().replace("TD+'suara.json'","RD+'suara_pakai.json'");exec(compile(_b,'bantu','exec'))
_T=[0];CEPAT={};WK=json.load(open(RD+'waktu.json')) if os.path.exists(RD+'waktu.json') else {}
exec(compile(open('/home/user/animasi/herlambang/tokoh.py').read().split('def kacamata')[0],'orangH','exec'));_h=open('/home/user/animasi/herlambang/tokoh.py').read();exec(compile('def kulit_tua'+_h.split('def kulit_tua')[1].split('\ndef ')[0],'tua','exec'))
for f in('tokoh.py','daun.py','lalat.py','dunia.py','adegan.py'):exec(compile(open(RD+f).read(),f,'exec')) if os.path.exists(RD+f) else None
_upd=upd
def upd(t):_T[0]=t;_upd(t)
def LANG(a,b):
    n=json.load(open(RD+'jumlah.json')).get(shot,1);return [f for f in range(a,b) if f%2==0 or f==n-1 or any(x<=f<y for x,y in CEPAT.get(shot,[]))]
_tail=open('/home/user/animasi/parkir/set.py').read().split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=14").replace("P=[h.o.matrix_world","P_b=[h.o.matrix_world").replace("P+=[c.matrix","P_b+=[c.matrix").replace("for p in P:","for p in P_b:").replace("else range(a,b)","else LANG(a,b)").replace("AgX - Medium High Contrast","None").replace("view_transform='AgX'","view_transform='Khronos PBR Neutral'").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False")
if not S.camera:upd(0)
_atur=globals().get('kabut_akhir');_atur and _atur()
os.environ.setdefault('EV','0.0')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'),dict(globals()))
