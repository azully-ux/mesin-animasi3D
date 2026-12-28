# render: tiap gambar + dua latar kosong (murah & mahal) memakai benih acak yang sama; penyatuan di satu.py
r=S.render;r.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(os.environ.get('SPP','5'));C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False;C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False;C.seed=3
C.max_bounces=5;C.diffuse_bounces=1;C.glossy_bounces=2;C.transmission_bounces=1;C.transparent_max_bounces=20;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=4
r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','1'));r.resolution_x,r.resolution_y=(1040,744) if shot=='XFT' else (1080,1920);r.resolution_percentage=int(os.environ.get('PC','100'));S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EV',EVS));r.image_settings.file_format='PNG'
import time
if 'LB' in os.environ:
    upd(0);sm=[]
    for q in [h.o for h in HM]+MV:
        for o in [q]+list(q.children_recursive):o.hide_render=True
    for nm,sp in(('_bl',C.samples),('_bh',int(os.environ['LB']))):
        C.samples=sp
        if nm=='_bh':r.resolution_percentage=100;C.denoising_prefilter='ACCURATE';C.denoising_quality='HIGH';C.diffuse_bounces=1
        r.filepath=f'{out}/{shot}{nm}.png';t0=time.time();bpy.ops.render.render(write_still=True);print(shot,nm,round(time.time()-t0,1),'dtk',flush=True)
else:
    for f in [int(x) for x in os.environ['FR'].split(',')]:
        t0=time.time();upd(f/24);t1=time.time();r.filepath=f'{out}/{shot}_{f:04d}.png';bpy.ops.render.render(write_still=True);print(shot,f,round(t1-t0,1),round(time.time()-t1,1),'dtk',flush=True)
