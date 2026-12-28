"""Tambahan Part 3: Oyen berdiri, api, jendela, dapur tertutup, pagi, remote terbang"""
_kc=open('/home/user/animasi/remote/benda.py').read();_kc='def kucing('+_kc.split('def kucing(')[1].split('\ndef ')[0]
def _g(s,a,b):assert a in s,a;return s.replace(a,b)
_kc=_g(_kc,"def kucing(warna=0)","def oyen(angkat=0)")
_kc=_g(_kc,"for y,dz in((-.036,0),(.036,.022)):rantai([(-.125,y,.0),(-.20,y*1.05,-.028+dz),(-.285,y*1.0,-.010+dz)],.030,.0165,10);B((-.300,y,-.006+dz),.0215,(1.2,1,.8))",
 "for y in(-.036,.036):\n        if angkat and y>0:rantai([(-.125,y,.0),(-.185,y,-.040),(-.212,y,-.090)],.030,.0165,10);B((-.218,y,-.100),.0215,(1.1,1,.9))\n        else:rantai([(-.125,y,.0),(-.132,y,-.085),(-.128,y,-.165)],.032,.0165,10);B((-.140,y,-.174),.0215,(1.3,1,.75))")
_kc=_g(_kc,"for y,dz in((-.038,0),(.038,-.018)):rantai([(.12,y,-.005),(.150,y*1.1,-.060+dz),(.225,y,-.075+dz),(.300,y,-.110+dz)],.044,.0150,13);B((.318,y,-.116+dz),.0205,(1.3,1,.75))",
 "for y in(-.038,.038):rantai([(.12,y,-.005),(.112,y*1.1,-.075),(.150,y,-.120),(.138,y,-.168)],.046,.0155,13);B((.126,y,-.174),.0205,(1.3,1,.75))")
_kc=_g(_kc,"rantai([(.170,0,.020),(.235,0,.060),(.290,.012,.120),(.330,.02,.185),(.385,.02,.215)],.024,.0165,15)","rantai([(.170,0,.020),(.225,0,.060),(.250,.010,.130),(.245,.018,.200),(.285,.02,.250)],.024,.0165,15)")
_kc=_g(_kc,"if -.13<x<.13 else 0","if -.10<x<.09 and z>-.075 and abs(y)<.03 else 0")
_kc=_g(_kc,"if x<-.283 and z<.03 or x>.300 and z<-.08:pt=1","if z<-.142 or (angkat and x<-.196 and z<-.075):pt=1")
exec(_kc)
loc_=lambda h,p:h.o.matrix_basis.inverted()@V(p)
arah_=lambda h,d:h.o.matrix_basis.to_3x3().inverted()@V(d)
def tutupdapur():   # dinding belakang dapur + ambang pintu
    dd=mat('ddp',(.80,.70,.50),.9);k=WOOD()
    for a,b in((-1.5,-.62),(.42,1.5)):box('db',((a+b)/2,-2.05,1.45),(b-a,.1,2.9),dd,0)
    box('db',(-.1,-2.05,2.5),(1.1,.1,.8),dd,0);[box('kd',(x,-2.0,1.05),(.09,.14,2.12),k,.01) for x in(-.60,.40)];box('kd',(-.1,-2.0,2.13),(1.09,.14,.09),k,.01);box('dbl',(-.1,-4.2,1.4),(4,.1,2.9),mat('dbk',(.42,.56,.47),.9),0);light('AREA',(-.1,-3.2,2.5),(-.1,-4.2,1.2),20,.8,(1,.80,.52))
def lidahapi(e,p,d,w,L,sd,biru_=0):   # satu semburan api volumetrik: pangkal p, arah d, lebar w, panjang L
    o=box('apv',(0,0,0),(1,1,1),mat('apv%d'%sd,(0,0,0),1),0);o.parent=e
    for v in o.data.vertices:v.co.z+=.5
    o.location=p;o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler();o.scale=(w,w,L);m=o.data.materials[0];N_=m.node_tree.nodes;K_=m.node_tree.links;out=[q for q in N_ if q.type=='OUTPUT_MATERIAL'][0]
    for l in list(out.inputs['Surface'].links):K_.remove(l)
    def nd(t,**k):
        q=N_.new(t)
        for i,j in k.items():setattr(q,i,j)
        return q
    def mt(op,x,y=None,z=None):
        q=nd('ShaderNodeMath',operation=op)
        for i,u in enumerate((x,y,z)):
            if u is None:continue
            if isinstance(u,(int,float)):q.inputs[i].default_value=u
            else:K_.new(u,q.inputs[i])
        return q.outputs[0]
    tc=nd('ShaderNodeTexCoord');mp=nd('ShaderNodeMapping');K_.new(tc.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=(w/.11,w/.11,L/.17);mp.inputs['Location'].default_value=(sd*3.1,0,0);nz_=nd('ShaderNodeTexNoise');nz_.inputs['Scale'].default_value=1.5;nz_.inputs['Detail'].default_value=2.5;K_.new(mp.outputs[0],nz_.inputs['Vector'])
    sp=nd('ShaderNodeSeparateXYZ');K_.new(tc.outputs['Object'],sp.inputs[0]);sn_=nd('ShaderNodeSeparateColor');K_.new(nz_.outputs['Color'],sn_.inputs[0]);x,y,z=sp.outputs;am=mt('MULTIPLY_ADD',z,.95,.10)
    x=mt('ADD',x,mt('MULTIPLY',mt('SUBTRACT',sn_.outputs[0],.5),am));y=mt('ADD',y,mt('MULTIPLY',mt('SUBTRACT',sn_.outputs[1],.5),am));r_=mt('SQRT',mt('ADD',mt('MULTIPLY',x,x),mt('MULTIPLY',y,y)))
    zz=mt('ADD',z,mt('MULTIPLY',mt('SUBTRACT',sn_.outputs[2],.5),.75));R_=mt('MULTIPLY',mt('POWER',mt('MAXIMUM',mt('SUBTRACT',1,zz),0),.75),mt('MULTIPLY_ADD',mt('MINIMUM',mt('MULTIPLY',z,4),1),.20,.14))
    sh_=mt('MULTIPLY',mt('SUBTRACT',R_,r_),1/.16);sh_=mt('MINIMUM',mt('MAXIMUM',sh_,0),1);cr=nd('ShaderNodeValToRGB');K_.new(sh_,cr.inputs[0]);E_=cr.color_ramp.elements;E_[0].position=.0;E_[1].position=1.
    if biru_:E_[0].color=(.02,.08,1,1);E_[1].color=(.15,.40,1,1)
    else:E_[0].color=(1,.05,.0,1);E_[1].color=(1,.47,.035,1);q=E_.new(.45);q.color=(1,.17,.003,1)
    pv=nd('ShaderNodeVolumePrincipled');pv.inputs['Color'].default_value=(0,0,0,1);D_=mt('MULTIPLY',mt('SMOOTH_MIN',mt('MULTIPLY',sh_,2.2),1,.1),75 if not biru_ else 18);K_.new(D_,pv.inputs['Density']);K_.new(cr.outputs[0],pv.inputs['Emission Color']);K_.new(mt('MULTIPLY',D_,mt('MULTIPLY_ADD',sh_,.95,.30)),pv.inputs['Emission Strength']);K_.new(pv.outputs[0],out.inputs['Volume']);o.visible_shadow=False
    return o,mp,L,w
def api_():   # semburan utama ke arah tangan + api di keliling wajan + mahkota biru
    C_=S.cycles
    for k_,v_ in(('volume_biased',True),('volume_step_rate',1.),('volume_max_steps',96)):
        if hasattr(C_,k_):setattr(C_,k_,v_)
    e=emp((.17,1.08,.985));A_=[lidahapi(e,(-.02,-.10,-.01),(-.62,-.62,.66),.25,.46,1),lidahapi(e,(-.09,-.02,-.01),(-.35,-.10,1),.17,.36,2),lidahapi(e,(.10,-.07,-.01),(.30,-.15,1),.16,.32,3),lidahapi(e,(.0,-.12,-.01),(.05,-.45,1),.16,.26,4),lidahapi(e,(0,0,-.03),(0,0,1),.27,.07,5,1)]
    l=light('POINT',(0,-.16,.16),(0,0,0),16,.12,(1,.42,.10));l.parent=e;l.location=(-.05,-.55,.42);MV.append(e)
    def f(k,t=0,diam=1):
        for i,(o,mp,L,w) in enumerate(A_):
            q=max(.001,k*(1 if diam else 1+.10*sn(t*27+i*2)));o.scale=(w*max(.001,q)**.5,w*max(.001,q)**.5,L*q);o.hide_render=k<.01;mp.inputs['Location'].default_value=(i*3.1,0,-t*2.6)
        l.data.energy=5*k
    f(0);return f
def debu(n,a,b,sd=8,k=1.2):
    dm=NS('dbm',(1,.92,.75),k);R=random.Random(sd);[sph('db',[R.uniform(a[i],b[i]) for i in range(3)],R.uniform(.0018,.0040),dm) for _ in range(n)]
def pagi():   # ubah cahaya sore jadi pagi cerah
    B=bsdf(bpy.data.materials['langit']) if 'langit' in bpy.data.materials else None
    if B:B.inputs['Emission Color'].default_value=(.36,.62,1,1);B.inputs['Emission Strength'].default_value=1.5
    for o in S.objects:
        if o.type=='LIGHT':
            c=o.data.color
            if c[2]<.60:o.data.color=(1,.90,.74)
            if o.data.type=='SUN':o.data.energy=3.2;o.rotation_euler=V((.35,.62,-.72)).to_track_quat('-Z','Y').to_euler()
def tangga_nada(*a):pass
def tvremote(r):   # remote TV biasa menggantikan bentuk remote ajaib di genggaman yang sama
    for o in list(r.e.children_recursive):o.hide_render=True
    b=mat('tvr',(.022,.022,.026),.45,coat=.2);bmesh_rr('tvb',r.W,r.L,r.H,.008,b,r.e,-r.H/2 if 0 else 0,8,.002)
    z=r.H/2+.0012;g=mat('tvg',(.30,.31,.33),.5)
    cyl('tvp',(r.W*.28,-r.L*.40,z),.0042,.003,mat('tvm_',(.85,.03,.02),.4),par=r.e,bev=0,N=20)
    for i in range(4):
        for j in range(3):cyl('tvn',((j-1)*r.W*.27,-r.L*(.27-.105*i),z),.0038,.003,g,par=r.e,bev=0,N=16)
    for i,c in enumerate(((.8,.04,.03),(.05,.5,.10),(.9,.65,.05),(.05,.15,.75))):box('tvw',((i-1.5)*r.W*.21,r.L*.20,z),(.0065,.0045,.003),mat('tvc%d'%i,c,.4),.0006,par=r.e)
    cyl('tvd',(0,r.L*.34,z),.0095,.003,g,par=r.e,bev=0,N=24)
