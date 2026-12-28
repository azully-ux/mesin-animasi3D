"""Main Terakhir - dasar mesin: alat gambar dari proyek lama + badan MakeHuman yang bisa dilentur (kepala & mata besar)."""
import os,sys,json,types
TR='/home/user/animasi/terowongan';RT='/home/user/animasi/terakhir/'
_m=open(TR+'/manusia.py').read()
_m=_m.replace("s.name=name;s.v=v;","s.name=name;s.v0=v.copy();v=s.lentur(v);s.v=v;").replace("W=W or s.W;used=sorted({i for f in F for i,_ in f});","W=W or s.W;used=sorted({i for f in F for i,_ in f});s.__dict__.setdefault('US',{})[n]=used;")
_m=_m.replace("    def mesh(s,n,P,F,m,W=None","    def lentur(s,v):return v\n    def mesh(s,n,P,F,m,W=None",1).replace("P=P+nr*(off+extra(P))[:,None]","s.nrB=nr;P=P+nr*(off+extra(P))[:,None]")
mm=types.ModuleType('manusia');mm.__file__=TR+'/manusia.py';sys.modules['manusia']=mm;exec(compile(_m,'manusia.py','exec'),mm.__dict__)
sys.path.insert(0,TR);__file__=TR+'/adegan.py'
exec(compile(open(TR+'/adegan.py').read().split("shot=sys.argv[1]")[0],'adegan0','exec'))
_p=open('/home/user/animasi/parkir/set.py').read();_q="from mathutils import noise as nz"+_p.split("from mathutils import noise as nz",1)[1].split("\nif shot=='A0':")[0]
exec(compile(_q,'parkir0','exec'))
AKHIR=_p.split("if not S.camera",1)[1]
_k=open('/home/user/animasi/kurir/set.py').read();exec(compile("def jl("+_k.split("def jl(",1)[1].split("\ndef ",1)[0],'jl','exec'))
_t=open('/home/user/animasi/ayah/tokoh.py').read();exec(compile("def lari2("+_t.split("def lari2(",1)[1].split("\ndef ",1)[0],'lari2','exec'))
def up():bpy.context.view_layer.update()
li=lambda h,p:h.o.matrix_world.inverted()@V(p);ld=lambda h,d:h.o.matrix_world.inverted().to_3x3()@V(d)
lp3=lambda p,q,u:tuple(V(p).lerp(V(q),u));sm=lambda a,b,x:ez((x-a)/(b-a))
NS=lambda n,c,e:(lambda m:(setattr(m.cycles,'emission_sampling','NONE'),m)[1])(mat(n,c,1,emit=e))
def lampu(loc,tgt,e,size,col=(1,.93,.70),sy=None):return light('AREA',loc,tgt,e,size,col,sy)
def geser(p0,p1,q0,q1,u,lens,dof,f,t=0,g=.004):   # kamera Tangan Ayah: gerak halus + napas tangan
    n=V((nz.noise(V((t*.8,1,0))),nz.noise(V((t*.8,5,0))),nz.noise(V((t*.8,9,0)))))*g;p=V(p0).lerp(V(p1),u)+n;q=V(q0).lerp(V(q1),u)-n*.6;cam(p,q,lens,(V(dof)-p).length if not isinstance(dof,(int,float)) else dof,f)
class Simpul:   # penyusun node ringkas
    def __init__(s,m):s.m=m;s.N=m.node_tree.nodes;s.L=m.node_tree.links
    def __call__(s,ty,ins={},out=0,**kw):
        n=s.N.new(ty)
        for k,v in kw.items():setattr(n,k,v)
        for k,v in ins.items():s.hub(v,n.inputs[k])
        return n.outputs[out]
    def hub(s,v,i):
        if hasattr(v,'links'):s.L.new(v,i)
        else:i.default_value=v
    def mt(s,op,*a,c=False):
        n=s.N.new('ShaderNodeMath');n.operation=op;n.use_clamp=c
        for i,v in enumerate(a):s.hub(v,n.inputs[i])
        return n.outputs[0]
    def ramp(s,f,el,mode='LINEAR'):
        n=s.N.new('ShaderNodeValToRGB');s.L.new(f,n.inputs[0]);e=n.color_ramp.elements;n.color_ramp.interpolation=mode
        while len(e)<len(el):e.new(.5)
        for q,(p,c) in zip(e,el):q.position=p;q.color=(*c,1)
        return n.outputs[0]
    def campur(s,f,a,b,mode='MIX'):
        n=s.N.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type=mode;s.hub(f,n.inputs[0])
        for k,v in((6,a),(7,b)):s.hub((*v,1) if isinstance(v,tuple) and len(v)==3 else v,n.inputs[k])
        return n.outputs[2]
    def warna(s,c):s.hub((*c,1) if isinstance(c,tuple) else c,bsdf(s.m).inputs['Base Color'])
