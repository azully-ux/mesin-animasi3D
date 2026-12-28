"""kumis.py: muka bapak ojol (asing_*) + kumis tebal -> muka/gondrong_*.png"""
import skia,glob,os
M='/home/user/animasi/salahkak/muka/';D=260
for f in sorted(glob.glob(M+'asing_*.png')):
    I=skia.Image.open(f);s=skia.Surface(I.width(),I.height());c=s.getCanvas();c.clear(0);c.drawImage(I,0,0);c.translate(D+630,D+990);p=skia.Path()
    p.moveTo(0,-48)
    for g in(1,-1):   # dua sayap melengkung, ujung runcing naik
        p.moveTo(0,-46);p.cubicTo(g*90,-88,g*190,-60,g*265,10);p.cubicTo(g*300,42,g*345,40,g*382,-8);p.cubicTo(g*378,78,g*300,116,g*225,98);p.cubicTo(g*130,80,g*70,62,0,34);p.close()
    a=skia.Paint(AntiAlias=True,Color=0xFF0A0808);c.drawPath(p,a)
    w=skia.Paint(AntiAlias=True,Color=0xFF4A3C36,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap)
    for g in(1,-1):
        for i in range(4):q=skia.Path();q.moveTo(g*(40+48*i),-38+8*i);q.quadTo(g*(80+52*i),-6+12*i,g*(120+50*i),44+8*i);c.drawPath(q,w)
    s.makeImageSnapshot().save(M+os.path.basename(f).replace('asing','gondrong'),skia.kPNG)
