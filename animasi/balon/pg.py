def jalan2(h,f,D=.55,ay=.15,**k):   # f = hitungan langkah; badan maju D tiap langkah tanpa kaki selip
    a=f%1;L=int(f)%2;fz=h.H['foot.L'].z;sw=lambda on,s:((s*.075,-(D*(.5-(1-a)) if on else D*(.5-a)),fz+(.075*sn(pi*a) if on else 0)),(s*.10,-1,0));y=ay*cs(pi*f)
    b=dict(root=((0,0,-.03+.022*abs(cs(pi*f))),(0,0,0)),spine=(.03,0,.03*cs(pi*f)));b['foot.L']=sw(L==1,1);b['foot.R']=sw(L==0,-1);b['hand.L']=((.20,-.02+y,.80),(.4,1,-.1),(-.02,-.10-.4*max(0,-y),-1),(-1,0,0));b['hand.R']=((-.20,-.02-y,.80),(-.4,1,-.1),(.02,-.10-.4*max(0,y),-1),(1,0,0));b['curl.L']=b['curl.R']=.45;b.update(k);return b
if nama[:3]=='PG_':
    n=nama[3:]
    if n=='gang':simpanan('gang',_gangA)
    elif n=='pasar':simpanan('pasar',_pasarA)
    else:   # satu orang: berdiri, ngobrol, dadah, dan 8 fase jalan kaki
        _wr={'bocah':(.62,.07,.05),'bocahk':(.72,.50,.06),'bocahp':(.62,.20,.36)}.get(n);
        if _wr:WARNA_MC=lambda:_wr
        _w=globals()['bocah' if n=='bocahk' else 'anak' if n=='bocahp' else n]();zz=_w.H['upperleg01.L'].z;nk=_w.H['neck01'].z;st={'hand.L':((.24,-.10,zz+.02),(.5,1,0)),'hand.R':((-.24,-.10,zz+.02),(-.5,1,0)),'senyum':1.6,'jaw':.05};sk=nk/1.38;ms=[]
        def cap(nm):me=satu([_w.o],f'{n}_{nm}',1);ms.append(me)
        diri(_w,**{**st,'head':(.0,.08,0)});cap('diri')
        diri(_w,**{**st,'head':(.03,0,.12),'jaw':.22,'hand.R':((-.20,-.30*sk,zz+.24*sk),(-1,.3,-.6),(.2,-.9,.3),(.3,0,1)),'curl.R':.25});cap('ngobrol')
        diri(_w,**{**st,'head':(-.18,.05,0),'jaw':.20,'hand.R':((-.26*sk,-.22*sk,nk+.12*sk),(-1,.3,-.6),(-.1,-.3,1),(0,-1,.1)),'curl.R':.1});cap('dadah')
        if n not in('tw0','tw1'):
            for i in range(8):
                p=jalan2(_w,i/4,D=.50*sk,ay=.13);p['hand.L']=((.23*sk,)+p['hand.L'][0][1:2]+(zz+.02,),)+p['hand.L'][1:];p['hand.R']=((-.23*sk,)+p['hand.R'][0][1:2]+(zz+.02,),)+p['hand.R'][1:];p['foot.L']=p['foot.L'];diri(_w,senyum=1.4,**p);cap(f'j{i}')
        bpy.data.libraries.write(RD+f'orang_{n}.blend',set(ms),fake_user=True,compress=False)
    sys.exit()
