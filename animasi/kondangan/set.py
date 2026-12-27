"""Numpang Makan (kondangan). python3 set.py SHOT awal akhir folder"""
import os,sys
_t=open('/home/user/animasi/tidur/set.py').read();exec(compile(_t.split("exec(compile(open(TD+'bantu.py')")[0],'tset','exec'))
RD='/home/user/animasi/kondangan/';import json;_b=open(TD+'bantu.py').read().replace("TD+'suara.json'","RD+'suara_pakai.json'");exec(compile(_b,'bantu','exec'))
from mathutils import Matrix as MX
for f in('benda.py','rumah.py','pegang.py','jepit.py','kuku.py','tokoh2.py'):exec(compile(open('/home/user/animasi/remote/'+f).read(),f,'exec'))
_T=[0];CEPAT={};WK=json.load(open(RD+'waktu.json'))
exec(compile(open('/home/user/animasi/herlambang/tokoh.py').read().split('def kacamata')[0],'orangH','exec'))

for f in('orang.py','dunia.py'):exec(compile(open(RD+f).read(),f,'exec'))
_krg=keringat
def keringat(h,n=9):f_=_krg(h,n);bsdf(bpy.data.materials['air']).inputs['Specular IOR Level'].default_value=.5;return lambda t,k:f_(t,k*.62)
exec(compile(open(RD+'adegan.py').read(),'adegan','exec'))
_upd=upd
def upd(t):_T[0]=t;_upd(t)
def LANG(a,b):
    n=json.load(open(RD+'jumlah.json')).get(shot,1);return [f for f in range(a,b) if f%2==0 or f==n-1 or any(x<=f<y for x,y in CEPAT.get(shot,[]))]
def kilau():   # kain jangan luntur di pinggir
    for m_ in bpy.data.materials:
        if m_.use_nodes:
            for q_ in m_.node_tree.nodes:
                if q_.type=='BSDF_PRINCIPLED':q_.inputs['Sheen Weight'].default_value*=.15
_tail=open('/home/user/animasi/parkir/set.py').read().split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=20").replace("P=[h.o.matrix_world","P_b=[h.o.matrix_world").replace("P+=[c.matrix","P_b+=[c.matrix").replace("for p in P:","for p in P_b:").replace("else range(a,b)","else LANG(a,b)").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False;C.use_fast_gi=True;C.fast_gi_method='REPLACE';C.ao_bounces_render=1;S.world.light_settings.distance=2.;kilau()")
if not S.camera:upd(0)
os.environ.setdefault('EV','0.18')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'))
