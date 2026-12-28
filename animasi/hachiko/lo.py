import sys
_a=sys.argv[1:];sys.argv=['x','A0','0','0','/tmp'];exec(open('/home/user/animasi/hachiko/dasar.py').read());exec(compile(open(HK+'anjing.py').read(),'anjing','exec'));exec(compile(open(HK+'orang.py').read(),'orang','exec'));import time as T_;t0=T_.time()
z=_a[0]
if z in('muka','badan','samping'):h=profesor(topi='topi' in _a);tegak(h,**(dict(senyum=.9,lid=.15,jaw=.35) if 'senyum' in _a else dict(cemas=1,lid=.2) if 'cemas' in _a else dict(senyum=.2)));up();e=h.eyeC[0]
else:
    L=[('kimono',0),('putri',1),('jas',2),('murid',3),('kimono',5),('putri',5),('jas',1)] if z=='warga' else [('kini',0),('kinic',1),('kini',2),('kinic',4),('kini',1),('kinic',2)]
    for i,(j,n) in enumerate(L):h=warga(n if z=='warga' else n+20,j);langkah(h,i*.17,((i-3)*.75,0,0),0)
print('bangun',round(T_.time()-t0,1))
dunia((.55,.60,.70),.8);light('AREA',(-2,-3,3),(0,0,1.3),160,1.5,(1,.86,.68));light('AREA',(2.4,1.8,2.6),(0,0,1.4),160,1.,(1,.72,.45));box('l',(0,0,-.05),(12,8,.1),mat('l',(.35,.32,.30),.8),0)
if z=='muka':cam((.28 if 'miring' not in _a else .85,-1.0 if 'miring' not in _a else -.55,e.z+.02),(0,-.05,e.z-.02),62,None,8)
elif z=='badan':cam((.9,-3.6,1.2),(0,0,.95),50,None,8)
elif z=='samping':cam((3.4,-1.2,1.2),(0,0,.95),50,None,8)
else:cam((0,-7.2,1.3),(0,0,.95),50,None,8)
R=S.render;R.engine='CYCLES';C=S.cycles;C.samples=16;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';R.resolution_x,R.resolution_y=(1100,640) if z in('warga','kini') else (520,640);C.max_bounces=4;C.transparent_max_bounces=14;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.3;R.filepath=_a[1];R.threads_mode='FIXED';R.threads=1;bpy.ops.render.render(write_still=True)
