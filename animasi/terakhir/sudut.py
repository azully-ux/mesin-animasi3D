"""Catat empat sudut layar HP di layar video untuk tiap gambar H1 -> sudut.json"""
import sys;sys.argv=['x','H1','0','1','/tmp'];exec(open('/home/user/animasi/terakhir/set.py').read().split('def LANG')[0]);O_=[];S.render.resolution_x,S.render.resolution_y=1080,1920
X0=[(-.036,-.0056,.078),(.036,-.0056,.078),(.036,-.0056,-.078),(-.036,-.0056,-.078)]
for i in range(int(W('L_H1')*24)+3):upd(i/24);up();mw=hp_.matrix_world if 'hp_' in globals() else next(o for o in bpy.data.objects if o.name.startswith('hpl')).parent.matrix_world;O_.append([[round(q.x*1080,2),round((1-q.y)*1920,2)] for q in (w2c(S,S.camera,mw@V(v)) for v in X0)])
json.dump(O_,open(RT+'sudut.json','w'));print(O_[0],O_[-1])
