import sys;sys.argv=['set.py','ZZ','0','1',sys.argv[1]]+sys.argv[2:]
_s=open('set.py').read().split("exec(compile(open(AY+'tokoh.py')")[0];exec(compile(_s,'set','exec'));exec(compile(open('tokoh.py').read(),'tokoh','exec'))
siapa,ku=sys.argv[5],int(sys.argv[6]);sudut=float(sys.argv[7]);jr=sys.argv[8] if len(sys.argv)>8 else 'muka'
H=putri(4,siapa) if siapa in('gr0','gr2','gr4') else globals()[siapa](ku);dunia((.75,.80,.88),.7);S=bpy.context.scene;light('AREA',(-1.5,-2.2,2.4),(0,0,1.5),60,1.2,(1,.93,.85));light('AREA',(1.8,-1.0,1.8),(0,0,1.4),18,1.,(.85,.92,1));box('lt',(0,0,-.05),(9,9,.1),mat('ltt',(.4,.38,.35),.9),0);box('bk',(0,2.5,2),(9,.1,5),mat('bkk',(.45,.45,.43),.9),0)
diri(H,head=(.02,0,0),senyum=.25);H.o.rotation_euler=(0,0,sudut);bpy.context.view_layer.update();e=mata_(H);k=H.o.scale[0]
{'muka':lambda:cam((0,e.y-1.25,e.z+.02),(0,e.y,e.z-.03),118,1.2,8),'dada':lambda:cam((0,-1.9,e.z-.05),(0,0,e.z-.22),75,1.9,8),'badan':lambda:cam((0,-4.2,1.0),(0,0,.90*e.z/1.55),62,4.2,8)}[jr]()
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True;S.render.threads_mode='FIXED';S.render.threads=2;S.render.resolution_x=420;S.render.resolution_y=560;S.render.resolution_percentage=100;S.cycles.transparent_max_bounces=20;S.view_settings.view_transform='AgX';S.render.filepath=sys.argv[4];bpy.ops.render.render(write_still=True)
