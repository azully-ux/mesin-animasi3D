"""Petak Umpet. FR=0,5 python3 set.py SHOT 0 0 folder  (12 gambar per detik; kamera diam, gerak kamera dibuat di tampil.py; hanya kotak di sekitar tokoh yang dirender ulang supaya latar tajam & tidak bergoyang)"""
exec(open('/home/user/animasi/terakhir/mesin.py').read())
for _f in('kepala','bocil'):exec(compile(open(RT+_f+'.py').read(),_f,'exec'))
PT='/home/user/animasi/petak/';exec(compile(open(PT+'tokoh.py').read(),'tokoh','exec'))
for _f in('dunia','gerak'):exec(compile(open(RT+_f+'.py').read(),_f,'exec'))
WKT=json.load(open(PT+'waktu.json'));_VO=json.load(open(PT+'suara_pakai.json')) if os.path.exists(PT+'suara_pakai.json') else {}
BEKU=sys.argv[1] in('B1','B2','B4','B6','J1','J2','J3','J4','K7','K8')
for _f in('dunia','adegan'):exec(compile(open(PT+_f+'.py').read(),'petak_'+_f,'exec'))
KAM=None;PENUH=False;SP0=1.
upd=LAPS[sys.argv[1]]()
upd(0)
_a=AKHIR.split("BG='BG' in os.environ")[0].split('\n',1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=10").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='ACCURATE';C.denoising_quality='BALANCED';C.use_light_tree=False").replace('AgX - Medium High Contrast','AgX - Punchy')
os.environ.setdefault('EV','.55')
exec(compile(_a,'akhir','exec'))
_op=os.environ.get('OPT','')
if 's' in _op:
    for m_ in bpy.data.materials:
        if m_.node_tree:
            for n_ in m_.node_tree.nodes:
                if n_.type=='BSDF_PRINCIPLED':n_.inputs['Subsurface Weight'].default_value=0
if 'b' in _op:C.max_bounces=2;C.glossy_bounces=1;C.transparent_max_bounces=5
if 'c' in _op:C.denoising_prefilter='FAST';C.denoising_quality='FAST'
import PIL.Image as _I
_sh=sys.argv[1];_o=sys.argv[4];_F=[int(x) for x in os.environ['FR'].split(',')];_n=json.load(open(PT+'jumlah.json')).get(_sh,1);_sp=C.samples
if _sh=='K9' and len(_F)>20:_F=[f for f in range(_n) if not os.path.exists(f'{_o}/{_sh}_{f:04d}.png')]
if _sh in('J1',) and len(_F)>3:_F=[f for f in _F if f%2==0 or f==_n-1]   # gerakan pelan: selang satu, diisi garap.py
def _rd(p):r.filepath=p;bpy.ops.render.render(write_still=True)
if os.environ.get('KASAR'):
    for f in _F:t0=time.time();upd(f/12);_rd(f'{_o}/{_sh}_{f:04d}.png');print(_sh,f,round(time.time()-t0,1),flush=True)
else:
    def _bb():
        B=[9,9,-9,-9]
        for f in sorted({*range(0,_n,3),_n-1}):
            upd(f/12);up();P_=[h.o.matrix_world@m_.translation for h in HM for m_ in h.pm.values()]+[h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@V((c0,c1,c2)) for h in HM if hasattr(h,'K') for c0 in(h.K.c[0]-h.K.R*1.3,h.K.c[0]+h.K.R*1.3) for c1 in(h.K.c[1],) for c2 in(h.K.c[2]-h.K.R*1.2,h.K.c[2]+h.K.R*1.45)]
            for q0 in MV:
                for c in [q0]+list(q0.children_recursive):
                    if c.type in('MESH','FONT'):P_+=[c.matrix_world@V(q) for q in c.bound_box]
            for p in P_:
                q=w2c(S,S.camera,p)
                if q.z>0:B=[min(B[0],q.x),min(B[1],q.y),max(B[2],q.x),max(B[3],q.y)]
        return [max(0,B[0]-.07),max(0,B[1]-.05),min(1,B[2]+.07),min(1,B[3]+.045)]
    _B=_bb()
    if PENUH:_B=[max(0,_B[0]-.06),max(0,_B[1]-.10),min(1,_B[2]+.06),min(1,_B[3]+.02)]
    _ds=f'{_o}/_dasar_{_sh}.png'
    if os.path.exists(_ds):r.resolution_percentage=round(_I.open(_ds).size[0]/10.8)
    _W,_H=1080*r.resolution_percentage//100,1920*r.resolution_percentage//100;upd(0);C.samples=max(4,_sp*2);_ds=f'{_o}/_dasar_{_sh}.png'
    if not os.path.exists(_ds):_dt=_ds[:-4]+f'_{os.getpid()}.png';_rd(_dt);os.replace(_dt,_ds)
    C.samples=_sp;D_=np.asarray(_I.open(_ds).convert('RGB')).astype(np.float32);_H,_W=D_.shape[:2];x0,x1,y0,y1=int(_B[0]*_W),int(math.ceil(_B[2]*_W)),int((1-_B[3])*_H),int(math.ceil((1-_B[1])*_H));print(_sh,'kotak',[round(q,2) for q in _B],flush=True)
    r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/_W,x1/_W,1-y1/_H,1-y0/_H
    for f in _F:
        t0=time.time();upd(f/12);_t=f'{_o}/_k_{_sh}_{os.getpid()}.png';_rd(_t);k=np.asarray(_I.open(_t).convert('RGB')).astype(np.float32);h_,w_=k.shape[:2];e=max(4,int((.085 if PENUH else .028)*_W));ax=np.minimum((np.arange(w_)+1)/e if x0>0 else 1.,(w_-np.arange(w_))/e if x1<_W else 1.);ay=np.minimum((np.arange(h_)+1)/e if y0>0 else 1.,(h_-np.arange(h_))/e if y1<_H else 1.);al=np.clip(np.minimum(np.broadcast_to(ax,(w_,))[None,:],np.broadcast_to(ay,(h_,))[:,None]),0,1)[...,None];al=al*al*(3-2*al);G=D_.copy();G[y0:y0+h_,x0:x0+w_]=k*al+G[y0:y0+h_,x0:x0+w_]*(1-al)
        p=f'{_o}/{_sh}_{f:04d}.png';_I.fromarray(G.clip(0,255).astype(np.uint8)).save(p+'.t','PNG',compress_level=1);os.replace(p+'.t',p);print(_sh,f,round(time.time()-t0,1),flush=True)
