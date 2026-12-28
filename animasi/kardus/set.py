"""Anak di Dalam Kardus. FR=0,5 python3 set.py SHOT 0 0 folder  (12 gambar per detik; kamera diam, gerak kamera di tampil.py; cuma kotak di sekitar tokoh yang dirender ulang)"""
exec(open('/home/user/animasi/terakhir/mesin.py').read())
for _f in('kepala','bocil'):exec(compile(open(RT+_f+'.py').read(),_f,'exec'))
KD='/home/user/animasi/kardus/';exec(compile(open(KD+'tokoh.py').read(),'tokoh','exec'))
for _f in('dunia','gerak'):exec(compile(open(RT+_f+'.py').read(),_f,'exec'))
WKT=json.load(open(KD+'waktu.json')) if os.path.exists(KD+'waktu.json') else {};_VO=json.load(open(KD+'suara_pakai.json')) if os.path.exists(KD+'suara_pakai.json') else {}
for _f in('dunia','adegan'):exec(compile(open(KD+_f+'.py').read(),'kardus_'+_f,'exec'))
PENUH=False
upd=LAPS[sys.argv[1]]()
upd(0);bpy.context.scene.render.use_simplify=True;bpy.context.scene.render.simplify_subdivision_render=int(os.environ.get('HALUS','0'))
_a=AKHIR.split("BG='BG' in os.environ")[0].split('\n',1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=8").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='"+os.environ.get('DNP','FAST')+"';C.denoising_quality='"+os.environ.get('DNQ','FAST')+"';C.use_light_tree=False").replace('AgX - Medium High Contrast','AgX - Punchy')
os.environ.setdefault('EV','.55')
exec(compile(_a,'akhir','exec'))
import PIL.Image as _I
_sh=sys.argv[1];_o=sys.argv[4];_F=[int(x) for x in os.environ['FR'].split(',')];_n=int(json.load(open(KD+'jumlah.json')).get(_sh,1)*float(os.environ.get('LEBIH','1'))) if os.path.exists(KD+'jumlah.json') else 1;_sp=C.samples
if not os.environ.get('LENGKAP') and _sh in('C2','F3','G1','I2','I3','I4','I5','J1','E1','F1','F2','F4','F5','D3','D5','H1','H2','H3','J3','J4','J5','K1','K2','K3','K5','K6') and not os.environ.get('KASAR'):_F=[f for f in _F if f%4==0]
def _rd(p):r.filepath=p;bpy.ops.render.render(write_still=True)
if os.environ.get('KASAR'):
    for f in _F:t0=time.time();upd(f/12);_rd(f'{_o}/{_sh}_{f:04d}.png');print(_sh,f,round(time.time()-t0,1),flush=True)
else:
    def _bb():
        B=[9,9,-9,-9]
        for f in sorted({*range(0,_n,max(3,_n//7)),_n-1}):
            upd(f/12);up();P_=[h.o.matrix_world@m_.translation for h in HM if not h.o.hide_render for m_ in h.pm.values()]+[h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@V((c0,c1,c2)) for h in HM if hasattr(h,'K') and not h.o.hide_render for c0 in(h.K.c[0]-h.K.R*1.5,h.K.c[0]+h.K.R*1.5) for c1 in(h.K.c[1],) for c2 in(h.K.c[2]-h.K.R*1.3,h.K.c[2]+h.K.R*1.6)]
            for q0 in MV:
                for c in [q0]+list(q0.children_recursive):
                    if c.type in('MESH','FONT'):P_+=[c.matrix_world@V(q) for q in c.bound_box]
            for p in P_:
                q=w2c(S,S.camera,p)
                if q.z>0:B=[min(B[0],q.x),min(B[1],q.y),max(B[2],q.x),max(B[3],q.y)]
        return [max(0,B[0]-.07),max(0,B[1]-.05),min(1,B[2]+.07),min(1,B[3]+.045)]
    _B=_bb();_L={'A1':(0,0,1,None),'B1':(None,0,None,None),'C1':(0,None,1,1),'J2':(None,0,1,None),'K8':(0,0,1,None),'K7':(None,0,None,None)}.get(_sh,(None,)*4);_B=[b if l is None else l for b,l in zip(_B,_L)]   # kotak dilebarkan kalau bayangannya jatuh jauh
    _ds=f'{_o}/_dasar_{_sh}.png'
    if not os.path.exists(_ds):upd(0);C.samples=5;_rd(_ds[:-4]+f'.{os.getpid()}.png');os.replace(_ds[:-4]+f'.{os.getpid()}.png',_ds)
    C.samples=_sp;D_=np.asarray(_I.open(_ds).convert('RGB')).astype(np.float32);_H,_W=D_.shape[:2];x0,x1,y0,y1=int(_B[0]*_W),int(math.ceil(_B[2]*_W)),int((1-_B[3])*_H),int(math.ceil((1-_B[1])*_H));print(_sh,'kotak',[round(q,2) for q in _B],flush=True)
    r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/_W,x1/_W,1-y1/_H,1-y0/_H
    for f in _F:
        t0=time.time();upd(f/12);t1=time.time();_t=f'{_o}/_k_{_sh}.{os.getpid()}.png';_rd(_t);k=np.asarray(_I.open(_t).convert('RGB')).astype(np.float32);h_,w_=k.shape[:2];e=max(4,int(.028*_W));ax=np.minimum((np.arange(w_)+1)/e if x0>0 else np.ones(w_),(w_-np.arange(w_))/e if x1<_W else 1.);ay=np.minimum((np.arange(h_)+1)/e if y0>0 else np.ones(h_),(h_-np.arange(h_))/e if y1<_H else 1.);al=np.clip(np.minimum(ax[None,:],ay[:,None]),0,1)[...,None];al=al*al*(3-2*al);G=D_.copy();G[y0:y0+h_,x0:x0+w_]=k*al+G[y0:y0+h_,x0:x0+w_]*(1-al)
        p=f'{_o}/{_sh}_{f:04d}.png';_I.fromarray(G.clip(0,255).astype(np.uint8)).save(p+'.t','PNG',compress_level=1);os.replace(p+'.t',p);print(_sh,f,'gerak',round(t1-t0,2),'render',round(time.time()-t1,2),flush=True)
