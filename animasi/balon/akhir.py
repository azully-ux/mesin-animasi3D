# render: seluruh gambar, benih acak tetap (latar diam tidak berkedip)
r=S.render;r.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(os.environ.get('SPP','4'));C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False;C.denoising_prefilter='FAST';C.denoising_quality='BALANCED';C.use_light_tree=False;C.seed=3
C.max_bounces=5;C.diffuse_bounces=1;C.glossy_bounces=2;C.transmission_bounces=1;C.transparent_max_bounces=20;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=3
r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','1'));r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=int(os.environ.get('PC','100'));S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EV',EVS));r.image_settings.file_format='PNG'
import time
for f in [int(x) for x in os.environ['FR'].split(',')]:
    p=f'{out}/{shot}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>1000:continue
    t0=time.time();upd(f/24);t1=time.time();r.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.png',p);print(shot,f,round(t1-t0,1),round(time.time()-t1,1),'dtk',flush=True)
