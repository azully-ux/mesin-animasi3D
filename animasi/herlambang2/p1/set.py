"""Kebelet di Rumah Temen. python3 set.py SHOT awal akhir folder"""
import os,sys
_t=open('/home/user/animasi/tidur/set.py').read();exec(compile(_t.split("exec(compile(open(TD+'bantu.py')")[0],'tset','exec'))
RD='/home/user/animasi/herlambang/';import json;_b=open(TD+'bantu.py').read().replace("TD+'suara.json'","RD+'suara_pakai.json'");exec(compile(_b,'bantu','exec'))
from mathutils import Matrix as MX


for f in('benda.py','rumah.py','kuku.py','tokoh2.py'):exec(compile(open('/home/user/animasi/remote/'+f).read(),f,'exec'))
_T=[0]
exec(compile(open('/home/user/animasi/kebelet/ruang.py').read(),'ruang','exec'))
adg_src=open(RD+'adegan.py').read();adg_lok="exec(compile(open(RD+'lokasi.py').read(),'lokasi','exec'))";assert adg_src.count(adg_lok)==1
KT2_='/home/user/animasi/herlambang2/'
adg_src=adg_src.replace(adg_lok,adg_lok+";exec(compile(open(KT2_+'kota.py').read(),'kota','exec'));exec(compile(open(KT2_+'p1/kota1.py').read(),'kota1','exec'))")
exec(compile(adg_src,'adegan','exec'))
_t0=sum(map(ord,shot))*1.37%23
_upd=upd
def upd(t):_T[0]=t;_upd(t);[f(t+_t0) for f in HIDUP]
def LANG(a,b):   # gerak pelan: selang satu; gerak cepat: semua gambar
    n=json.load(open(RD+'jumlah.json'))[shot];return [f for f in range(a,b) if f%2==0 or f==n-1 or any(x<=f<y for x,y in CEPAT.get(shot,[]))]
_tail=open('/home/user/animasi/parkir/set.py').read().split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=20").replace("P=[h.o.matrix_world","P_b=[h.o.matrix_world").replace("P+=[c.matrix","P_b+=[c.matrix").replace("for p in P:","for p in P_b:").replace("else range(a,b)","else LANG(a,b)").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False")
if not S.camera:upd(0)
os.environ.setdefault('EV','0.18')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'))
