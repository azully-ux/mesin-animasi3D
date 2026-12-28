# ---------- efek layar & suara, waktu = detik di rekaman asli ----------
at=lambda q:A_t(q)
REDAM=[(46.0,57.1),(74.45,86.35)];HENTI=[(43.95,44.95),(72.30,73.38),(100.40,103.15),(121.85,122.55)]
EV=[('lari',.05,.9,1.0),('sorak',.0,.35,1.1),('wus',1.05,1),('wus',3.2,.9),('air',5.65,1.1,4.6),('bum',5.7,.6),('derit',8.0,.8),('wus',10.2,.8)]+[('pop',10.32+.16*i,.75) for i in range(8)]+[('sorak',11.2,.4,.9),('tetes',12.3,1),('tetes',13.1,1),('tetes',13.9,1),('teguk',14.35,.8,.35),('ting',14.72,1),('teguk',15.7,.7,.9),('pop',16.45,.9),('uang',17.95,1),('ting',18.0,.7),
 ('bum',18.85,.8),('boing',20.95,.6),('boing',22.55,1),('salah',22.75,.6),('boing',24.62,1.1),('salah',24.85,1),('tik',25.2,1,1.0),('gebrak',26.75,1),('bum',26.75,1),('plak',30.95,.5),('salah',31.35,1),('gebrak',31.42,.6),('plak',33.98,1),('bum',33.98,.7),('tetes',36.65,1),('desis',36.75,1,.9),('gempa',36.7,.6,.9),('naik',38.2,.5,1.4),('ting',39.75,.7),('didih',39.8,1.2,1.1),
 ('sepak',41.25,.5),('sepak',41.87,.5),('sepak',42.49,.5),('sepak',43.18,.8),('sepak',43.54,1.1),('boing',43.58,1.2),('sirine',44.75,1,2.95),('tik',47.7,.6,1.5),('air',47.75,.7,2.9),('tetes',50.0,.8),('tetes',50.3,.8),('tik',50.7,.7,6.3),('naik',56.2,.6,.9),('lari',57.12,1.2,.85),('wus',58.0,1.1),('boing',58.1,.8),('desis',59.0,.5,.45),('ting',59.5,1),('sorak',60.55,.9,.9),
 ('bum',61.35,.7),('gempa',61.5,.7,1.4),('dengung',63.0,.55,2.05),('dengung',65.0,1.15,4.6),('bum',65.05,.7),('panik',65.3,.9,3.6),('gebrak',66.95,.7),('wus',67.1,1),('wus',67.5,1),('wus',68.0,1.1),('bum',69.35,1.2),('boing',70.02,1.2),('salah',70.25,.9),('panik',70.45,.6,.6),('gempa',73.3,1,1.0),('gebrak',74.12,1.1),('bum',74.12,1.3)]+[('pop',74.55+.10*i,.45) for i in range(5)]+[('gebrak',75.10,.5),('gebrak',75.42,.5),('gebrak',75.74,.5),
 ('dengung',76.3,.22,3.4),('ting',78.75,.7),('dengung',79.95,.22,1.7),('teguk',83.62,1.3,.85),('teguk',84.4,.6,.5),('derit',85.0,.7),('bum',86.0,.35),('sorak',88.0,.6,.6),('lari',88.5,.6,2.1),('sorak',90.7,.3,2.2),('panik',93.0,.6,1.6),('lari',93.0,.8,1.6),('plak',95.38,1),('derit',95.5,1.1),('boing',96.35,1),('derit',96.9,.9),('derit',97.8,.8),('desis',97.75,.4,.5),('wus',98.75,.7),
 ('naik',100.45,.7,1.2),('didih',101.7,1.6,1.5),('byur',103.35,1.3),('desis',103.7,1.2,1.4),('gempa',104.0,1,1.0),('bum',105.0,1.1),('wus',105.0,1.1),('sorak',105.1,.8,3.4),('dengung',105.4,.5,3.1),('dengung',108.4,.22,7.6),('wus',112.65,.7),('sorak',114.2,.4,1.8),('ayam',116.15,1),('ayam',116.75,.8),('sorak',117.15,.8,1.5),('desis',119.1,1,.95),('tawa',119.4,.8),('dengung',122.55,.9,1.35),('wus',122.6,1),('gebrak',124.12,.9),('bum',124.12,1.2),('plak',124.3,.8),('dengung',124.9,.25,2.0),('salah',125.05,.0)]
PZ=[(at(q),a) for q,a in((14.72,.10),(22.55,.05),(24.62,.07),(31.35,.10),(33.98,.12),(39.75,.08),(43.54,.09),(44.0,.10),(50.9,.0),(59.45,.09),(72.6,.10),(78.8,.06),(87.4,.07),(87.8,.07),(91.6,.06),(102.0,.06),(103.35,.09),(120.4,.05))]
GC=[(at(q),a,d) for q,a,d in((5.7,8,.3),(26.75,34,.22),(33.98,16,.2),(36.7,9,.3),(65.1,12,.6),(67.0,16,.3),(69.37,30,.25),(70.02,18,.25),(74.12,40,.25),(75.1,16,.12),(75.42,16,.12),(75.74,16,.12),(103.4,20,.25),(104.1,14,.4),(105.0,34,.35),(124.12,34,.25))]
CB=[(S0[k],s) for k,s in(('S02',1),('S04',-1),('S06',1),('S09',-1),('S10',1),('S16',1),('S19',-1),('S25',1),('S35',1),('S43',1),('S57',1),('S58',-1),('S59',1),('S60',-1),('S72',1),('S75',-1),('S76',1))]
def _mat(r,g,b,sat,con,br):   # warna lebih hidup
    M_=[]
    for i,k in enumerate((r,g,b)):
        w=[.2126*(1-sat),.7152*(1-sat),.0722*(1-sat)];w[i]+=sat;M_+=[q*con*k for q in w]+[0,(1-con)*.5+br]
    return M_+[0,0,0,1,0]
WRN=skia.ColorFilters.Matrix(_mat(1.0,1.0,1.0,1.10,1.06,.004))
def cap(c,s,x,y,sz,col,v,rot=0,bg=None,garis=0xFF15110F):   # tulisan membal
    if v<=0:return
    k=spring(v)*(1+.0*v);f=skia.Font(TF,sz);w=f.measureText(s);c.save();c.translate(x,y);c.rotate(rot);k=max(.01,.4+.6*k);c.scale(k,k);c.saveLayerAlpha(None,int(255*ease(v/.08)))
    if bg:r=skia.Rect.MakeXYWH(-w/2-34,-sz*.72,w+68,sz*1.40);c.drawRoundRect(r,26,26,skia.Paint(AntiAlias=True,Color=0x66000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)));c.drawRoundRect(r,26,26,skia.Paint(AntiAlias=True,Color=bg));c.drawRoundRect(r.makeInset(9,9),18,18,skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    else:c.drawString(s,-w/2,sz*.35,f,skia.Paint(AntiAlias=True,Color=garis,Style=skia.Paint.kStroke_Style,StrokeWidth=sz*.16,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,-w/2,sz*.35,f,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
def silang(c,x,y,r,v,ok):
    if v<=0:return
    k=max(.01,spring(v));c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));c.drawCircle(0,0,r-9,skia.Paint(AntiAlias=True,Color=0xFF23B45A if ok else 0xFFE4322B));p=skia.Path();q=r*.42
    if ok:p.moveTo(-q,0);p.lineTo(-q*.2,q*.75);p.lineTo(q*1.05,-q*.75)
    else:p.moveTo(-q,-q);p.lineTo(q,q);p.moveTo(q,-q);p.lineTo(-q,q)
    c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=r*.24,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join));c.restore()
def bawah(c,sh,t,u):
    v=lambda q:t-A_t(q)
    if sh=='S13':cap(c,'1x',400,330,170,0xFFFFFFFF,v(22.58));silang(c,640,330,92,v(22.95),1)
    if sh=='S14':
        cap(c,'2x',400,330,170,0xFFFFCE2E,v(24.65));silang(c,640,330,92,v(24.88),0);w=v(24.95)
        if w>0:
            k=min(1,w/1.2);c.drawArc(skia.Rect.MakeXYWH(440,480,200,200),-90,360*(1-k),True,skia.Paint(AntiAlias=True,Color=0xFFE4322B));c.drawCircle(540,580,72,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));cap(c,str(max(1,round(20*(1-k)))),540,580,84,0xFFE4322B,1,garis=0xFFFFFFFF)
    if sh=='S18':cap(c,'REMEDIAL!',540,420,150,0xFFE4322B,v(31.40),-9,0xFFFFF6E0)
    if sh=='S20':cap(c,'TERLARANG',540,330,128,0xFFFFFFFF,v(34.12),-5,0xFFD9201A)
    if sh in('S27',):q=.5+.5*math.sin(t*16);c.drawPaint(skia.Paint(Color=int(60*q)<<24|0xFF0000))
    if sh=='S28':q=max(0,1-u/.30);c.drawPaint(skia.Paint(Color=int(200*q)<<24|0xFFFFFF));cap(c,'FREEZE!',540,330,150,0xFFFFFFFF,v(46.1),4)
    if sh=='S37':cap(c,'DAPET!',540,400,170,0xFFFFCE2E,v(59.50),-6)
    if sh in('S24','S65'):
        w=v(40.0) if sh=='S24' else v(102.0);x0=250
        if w>0:
            n_=10 if sh=='S65' else 0
            if n_:
                cap(c,'LEVEL PEDAS',540,240,74,0xFFFFFFFF,w)
                for i in range(10):
                    if w>.05*i:
                        c.save();c.translate(135+90*i,360);k=max(.01,spring(w-.05*i));c.scale(k,k);c.rotate(18);p=skia.Path();p.moveTo(-6,-46);p.cubicTo(34,-40,34,30,-22,56);p.cubicTo(-4,20,-20,-10,-24,-34);p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeJoin=skia.Paint.kRound_Join));c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFF0261C));c.drawLine(-14,-40,-6,-62,skia.Paint(AntiAlias=True,Color=0xFF2BB24C,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap));c.restore()
    if sh=='S36':
        for i in range(16):a=i*.3927+.1*math.sin(t*30+i);r0=900+70*math.sin(t*40+i*2);c.drawLine(540+r0*math.cos(a),960+r0*1.2*math.sin(a),540+1500*math.cos(a),960+1700*math.sin(a),skia.Paint(AntiAlias=True,Color=0x99FFFFFF,StrokeWidth=9))
    if sh=='S61':cap(c,'GAGAL',540,400,150,0xFFFFFFFF,v(96.0),-7,0xFFD9201A)
    if sh=='S62':cap(c,'GAGAL LAGI',540,400,132,0xFFFFFFFF,v(97.85),6,0xFFD9201A)
    if sh=='S47' and v(74.12)>0:c.drawPaint(skia.Paint(Color=int(255*ease(v(74.12)/.10))<<24))
    if sh=='S48':c.drawPaint(skia.Paint(Color=int(255*(1-ease((u-.12)/.10)))<<24))
    if sh=='S68':q=math.exp(-((u-.45)/.28)**2);c.drawPaint(skia.Paint(Color=int(120*q)<<24|0xFFF6D8))
    if sh=='S79' and t>TOT-.30:c.drawPaint(skia.Paint(Color=int(255*ease((t-TOT+.30)/.22))<<24))
