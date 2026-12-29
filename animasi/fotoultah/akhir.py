# render: tiap gambar + dua latar kosong (murah & mahal) memakai benih acak yang sama; penyatuan di satu.py
r=S.render;r.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(os.environ.get('SPP','5'));C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False;C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False;C.seed=3
C.max_bounces=5;C.diffuse_bounces=1;C.glossy_bounces=2;C.transmission_bounces=1;C.transparent_max_bounces=20;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=4
r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','1'));r.resolution_x,r.resolution_y=(1200,1600) if shot[0]=='F' else (1080,1920);r.resolution_percentage=int(os.environ.get('PC','100'));S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EV',EVS));r.image_settings.file_format='PNG'
import time
from bpy_extras.object_utils import world_to_camera_view as _wcv
def batas():   # render cuma kotak di sekitar tokoh & benda bergerak
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();X=[];Y=[]
    for q in [h.o for h in HM]+MV:
        for o in [q]+list(q.children_recursive):
            if o.type not in('MESH','FONT','CURVE') or o.hide_render:continue
            e=o.evaluated_get(dg);mw=e.matrix_world
            if o.type=='MESH' and len(e.data.vertices)>40:n=len(e.data.vertices);st=max(1,n//150);P=[mw@e.data.vertices[i].co for i in range(0,n,st)]
            else:P=[mw@V(c) for c in e.bound_box]
            for p in P:
                c=_wcv(S,S.camera,p)
                if c.z>.05:X.append(c.x);Y.append(c.y)
    k=lambda v:min(1,max(0,v));r.use_border=not any(getattr(h,'hilang',0) and 0 for h in HM);r.use_crop_to_border=False;r.border_min_x=k(min(X)-.07);r.border_max_x=k(max(X)+.07);r.border_min_y=k(min(Y)-.05);r.border_max_y=k(max(Y)+.035)
    return (r.border_max_x-r.border_min_x)*(r.border_max_y-r.border_min_y)
if 'LB' in os.environ:
    upd(0);sm=[]
    for q in [h.o for h in HM]+MV:
        for o in [q]+list(q.children_recursive):o.hide_render=True
    for nm,sp in(('_bl',C.samples),('_bh',int(os.environ['LB']))):
        C.samples=sp
        if nm=='_bh':r.resolution_percentage=int(os.environ.get('PCB','75'));C.denoising_prefilter='ACCURATE';C.denoising_quality='HIGH';C.diffuse_bounces=1
        r.filepath=f'{out}/{shot}{nm}.png';t0=time.time();bpy.ops.render.render(write_still=True);print(shot,nm,round(time.time()-t0,1),'dtk',flush=True)
else:
    for f in [int(x) for x in os.environ['FR'].split(',')]:
        t0=time.time();upd(f/24);ls_=batas() if os.environ.get('BTS','1')=='1' else 1;t1=time.time();r.filepath=f'{out}/{shot}_{f:04d}.png';bpy.ops.render.render(write_still=True);print(shot,f,round(ls_,2),round(t1-t0,1),round(time.time()-t1,1),'dtk',flush=True)
