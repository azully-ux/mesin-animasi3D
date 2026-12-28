"""uji model: python3 lb.py UMUR pose keluaran"""
import sys
_a=sys.argv[1:];sys.argv=['x','A0','0','0','/tmp'];exec(open('/home/user/animasi/hachiko/dasar.py').read());exec(compile(open(HK+'anjing.py').read(),'anjing','exec'))
u,ps,out,az=_a[0],_a[1],_a[2],float(_a[3]);zoom=len(_a)>4
h=anjing(u);P=dict(diri=lambda:berdiri(h),duduk=lambda:duduk_a(h,ek=(.0,.3)),rebah=lambda:rebah(h),lari=lambda:jalan_a(h,.3,lari=1,rh=.6,ldh=1),jalan=lambda:jalan_a(h,.2),sedih=lambda:duduk_a(h,ku=.6,sedih=1,lid=.3,lpR=.8))[ps]();h.pose(P)
dunia((.55,.60,.70),.8);light('AREA',(-2,-2.4,2.6),(0,0,.4),120,1.5,(1,.86,.68));light('AREA',(2.4,1.8,2.2),(0,0,.5),160,1.,(1,.72,.45));box('l',(0,0,-.05),(8,8,.1),mat('l',(.35,.32,.30),.8),0)
s=h.sk;c=V(h.W('kepala')) if zoom else V((0,-.05*s,.42*s*(h.q['k']*.6+.4)));d=(.62 if zoom else 2.5)*s**.8*(1.1 if zoom else 1);cam(c+V((d*sn(az),-d*cs(az),.12*d)),c,50 if not zoom else 60,None,8)
R=S.render;R.engine='CYCLES';C=S.cycles;C.samples=16;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';R.resolution_x=R.resolution_y=560;C.max_bounces=4;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.3;R.filepath=out;R.threads_mode='FIXED';R.threads=1;import time as T_;t=T_.time();bpy.ops.render.render(write_still=True);print('render',round(T_.time()-t,1))
