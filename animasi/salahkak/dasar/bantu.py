def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def ngunyah(h,p,t,k=1.):p['head']=(p['head'][0]+.05*k*sn(t*13),p['head'][1]+.03*k*sn(t*6.5),p['head'][2]);return p
def kemulut(h,p,k,q='.R'):   # bakwan ke mulut
    e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;s=-1 if q=='.R' else 1;p['hand'+q]=lp(p['hand'+q],((s*.105,e.y-.115,e.z-.175),(s*1,.3,-.8),(-s*.55,.12,.75),(-s*.35,.9,-.2)),k);p['curl'+q]=lp(p['curl'+q],.62,k);return p
def garuk(h,p,t,k,q='.R'):
    s=-1 if q=='.R' else 1;w=.022*sn(t*17);z=h.top;p['hand'+q]=lp(p['hand'+q],((s*(.185+w),-.02,z+.015+w*.6),(s*1,.25,.1),(-s*.85,-.10,.30),(-s*.35,0,-1)),k);p['curl'+q]=lp(p['curl'+q],.55,k);return p
def salam(a,pa,b,pb,G,k=1.,kb=None):   # a di kiri layar, b di kanan
    d=(V((b.uv[0],b.uv[1],0))-V((a.uv[0],a.uv[1],0))).normalized();n=V((-d.y,d.x,0));raih(a,pa,'.R',G,d+V((0,0,.05)),n,k,.38,.075);raih(b,pb,'.R',G,-d+V((0,0,.05)),-n,k if kb is None else kb,.38,.075)
