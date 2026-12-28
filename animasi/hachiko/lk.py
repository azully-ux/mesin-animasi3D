import sys
_a=sys.argv[1:];sys.argv=['x','A0','0','0','/tmp'];exec(open('/home/user/animasi/hachiko/dasar.py').read());import time as T_;t0=T_.time()
for _f in('anjing','orang','dunia2'):exec(compile(open(HK+_f+'.py').read(),_f,'exec'))
z=_a[0];sal=z in('salju',);w=dict(sore='sore',salju='mlmsalju',siang='cerah',kota='sore',hujan='hujan')[z];AZ[0]=-.35 if z!='kota' else pi+.3
langit(w);lantai('salju' if sal else 'basah' if z=='hujan' else 'biasa');h=anjing('tua' if sal else 'dewasa');P=duduk_a(h,rz=pi if z!='kota' else 0);h.pose(P)
if sal:salju(h)
if z!='kota':
    e,b=stasiun({'siang':0}.get(z,1.6),sal);lampugas(-2.9,3.2,z!='siang');lampugas(2.9,3.2,z!='siang');pohonm(-3.6,4.6,'gundul' if sal else 'sakura' if z=='siang' else 'merah',.9);Rame([('kimono',0,-1.2,4.5,0,1,0),('putri',1,1.3,5.2,pi,1,.3),('jas',1,.6,6.8,0,1,.5)])(0)
    cam((.25,-2.7,.85),(0,3,1.35),30,2.7,2.0)
else:
    kota(1.4);lampugas(-2.6,-3.4);lampugas(2.6,-6);Rame([('kimono',0,-1.3,-3.5,0,1,0),('putri',1,1.4,-4.2,pi,1,.3),('jas',1,.2,-7.8,0,1,.5)])(0);cam((.3,2.1,.62),(0,-3,1.05),32,2.1,2.0)
if z in('salju','siang','hujan'):Tabur({'salju':'salju','siang':'sakura','hujan':'hujan'}[z],{'salju':900,'siang':260,'hujan':1200}[z])(1.)
print('bangun',round(T_.time()-t0,1))
R=S.render;R.engine='CYCLES';C=S.cycles;C.samples=6;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='ACCURATE';C.use_light_tree=False;R.resolution_x,R.resolution_y=540,960;C.max_bounces=4;C.transparent_max_bounces=14;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;R.filepath=_a[1];R.threads_mode='FIXED';R.threads=1;t0=T_.time();bpy.ops.render.render(write_still=True);print('render',round(T_.time()-t0,1))
