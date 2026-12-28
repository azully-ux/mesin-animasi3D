import sys,os;NM=sys.argv[1];sys.argv=['x','X','0','1','/tmp']
exec(open('/home/user/animasi/terakhir/mesin.py').read());exec(compile(open(RT+'kepala.py').read(),'kepala','exec'));exec(compile(open(RT+'bocil.py').read(),'bocil','exec'));import time
t0=time.time();h=globals()[NM]();print('buat',time.time()-t0,'tinggi',h.top,'mata',h.eyeR,h.eyeC[0])
dunia((.75,.72,.78),.7);lampu((-1.6,-2.4,2.2),(0,0,.8),75,1.2,(1,.90,.78));lampu((1.8,-1.4,1.5),(0,0,.8),30,1.2,(.7,.8,1));lampu((1,2.0,2.2),(0,0,1),80,.8,(1,.72,.45));box('lt',(0,0,-.05),(8,8,.1),mat('lt',(.45,.40,.42),.9),0)
r=S.render;r.engine='CYCLES';C=S.cycles;C.samples=12;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.transparent_max_bounces=20;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','1'));r.resolution_x=330;r.resolution_y=420;r.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
Hh=h.top*h.f;e=h.eyeC[0].z*h.f;O=os.environ['O']
M1=dict(senyum=.5,naik=.1);V_=[('a',0,0,dict(M1)),('b',1,0,dict(M1)),('c',1,.55,dict(senyum=1,buka=.9,naik=.6)),('d',1,-.1,dict(senyum=-.8,cemas=1,look=(0,-.15))),('e',1,.2,dict(senang=1,senyum=1,buka=.6,naik=.5)),('f',1,1.35,dict(o=1,buka=.4,naik=1,belo=1))]
if NM=="emaktio":V_[3]=("d",1,.1,dict(marah=1,buka=.9,senyum=-.2))
if NM=='dika':V_[3]=('d',1,0,dict(marah=.8,merem=.0,senyum=.6))
for n,dk,ry,p in V_:
    berdiri(h,**p);h.o.rotation_euler=(0,0,ry);cam((0,-3.2,Hh*.60),(0,0,Hh*.50),62) if not dk else cam((0,-1.9,e+.02),(0,0,e-.01),105);r.filepath=f'{O}/{NM}_{n}.png';bpy.ops.render.render(write_still=True)
