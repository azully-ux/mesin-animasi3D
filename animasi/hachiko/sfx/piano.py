"""piano pelan buatan sendiri (untuk versi tanpa lagu)"""
import struct,subprocess,random
H='/home/user/animasi/hachiko/sfx/';B=.8327;import sys;sys.path.insert(0,H+'..')
exec(open(H+'../urutan.py').read().split("if __name__")[0]);E=[];TK=960
def nt(ch,t,p,v,d):E.append((t,0x90|ch,p,v));E.append((t+d,0x80|ch,p,0))
R=random.Random(4);AK=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))];ML=[76,None,74,72,None,71,72,None,69,None,72,74,76,None,79,76,74,None,72,71,69,None,67,69,72,None,None,71,69,None,None,None]
def bag(t0,t1,kuat,rapat):
    t=t0;i=0
    while t<t1-.4:
        b,k=AK[(i//4)%4]
        if i%4==0:nt(0,t,b,34+int(22*kuat),B*3.8);kuat>.55 and [nt(1,t,q,int(46*kuat),B*4) for q in(b,*k)]
        o=(k[0],k[1],k[2],k[1]);nt(0,t+R.uniform(0,.012),o[i%4],30+int(22*kuat),B*1.6)
        if rapat:nt(0,t+B/2,o[(i+2)%4]+12,26+int(18*kuat),B)
        m=ML[i%32]
        if m:nt(0,t+.01,m,44+int(34*kuat),B*1.9)
        t+=B;i+=1
sy=WK['sunyi'];bag(sy-.4-B*int((sy-.4)/B),sy-.5,.25,0);bag(TB,TB+B*11,1.,1);bag(TB+B*11,WK['T_H1'],.75,1);t=TB+B*11;n=int((WK['T_H1']-t)/B)+1;bag(t+n*B,TOT-2.2,.45,1);nt(0,TOT-2.1,45,50,3);[nt(0,TOT-2.1,q,44,3) for q in(57,60,64,69)]
def vl(n):o=[n&127];n>>=7
E.sort(key=lambda e:e[0]);o=bytearray([0,0xC0,0,0,0xC1,48,0,0xB1,7,70]);l=0
for t,s,p,v in E:
    k=int(max(0,t)*TK);d=k-l;l=k;q=[d&127];d>>=7
    while d:q.append(128|(d&127));d>>=7
    o+=bytes(reversed(q))+bytes([s,p,v])
o+=bytes([0,0xFF,0x2F,0]);open(H+'piano.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TK)+b'MTrk'+struct.pack('>I',len(o)+7)+bytes([0,0xFF,0x51,3,0x0F,0x42,0x40])+o)
subprocess.run(['fluidsynth','-ni','-g','.7','-r','48000','-F',H+'piano.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',H+'piano.mid'],capture_output=True)
