def asap(n,p0,sd,c=(.55,.62,.72),al=.16,s0=.16):
    r=np.random.default_rng(sd);m=mat('asp_',c,1);N_=m.node_tree.nodes;w=N_.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N_.new('ShaderNodeMapRange');q.inputs[1].default_value=.0;q.inputs[2].default_value=.62;q.inputs[3].default_value=al*.55;q.inputs[4].default_value=0;m.node_tree.links.new(w.outputs['Facing'],q.inputs[0]);m.node_tree.links.new(q.outputs[0],bsdf(m).inputs['Alpha']);L=[(sph('as',(0,0,-5),s0,m,noise=.08,seed=i),V((r.normal()*.8,-r.random()*.8,r.random()*.5)),r.uniform(.6,1.5)) for i in range(n)]
    def f(t):
        for o,v,s in L:
            if t<=0 or t>2.2:o.location=(0,0,-5);continue
            g=s*(.6+1.9*(1-math.exp(-2*t)))*(1-t/2.2)**.7;o.location=V(p0)+v*(1-math.exp(-2.2*t))*.9;o.scale=(g,g,g*.7)
    return f
