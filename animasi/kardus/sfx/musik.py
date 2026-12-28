"""Musik asli Anak di Dalam Kardus (gubahan sendiri): python3 sfx/musik.py -> sfx/musik.wav. Semua ketukan sejajar dengan TB (beat puncak), satu tarikan tanpa putus."""
import struct,subprocess,random
H='/home/user/animasi/kardus/';exec(open(H+'urutan.py').read().split("if __name__")[0]);B=BB;TK=960;E=[];R=random.Random(7)
T={s[0]:s[1] for s in SH};nb=lambda t:round((t-TB)/B);bt=lambda n:TB+n*B   # nomor ketukan <-> detik
PNO,STR,CEL,BOX,PIZ,PAD,TIM,GLK,HRN=0,1,2,3,4,5,6,7,8
PROG={PNO:0,STR:48,CEL:42,BOX:10,PIZ:45,PAD:52,TIM:47,GLK:9,HRN:60}
def nt(ch,t,p,v,d):t=max(0,t);E.append((t,0x90|ch,p,max(1,min(120,int(v)))));E.append((t+max(.05,d),0x80|ch,p,0))
def cc(ch,t,c,v):E.append((max(0,t),0xB0|ch,c,int(max(0,min(127,v)))))
def lerek(ch,t0,t1,a,b,n=0):   # ekspresi naik/turun halus
    k=max(2,int((t1-t0)/.08));[cc(ch,t0+(t1-t0)*i/k,11,a+(b-a)*(i/k)) for i in range(k+1)]
# tema: F G Em Am F G C C (8 bar)
AK=[(41,(57,60,65)),(43,(55,59,62)),(40,(55,59,64)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(48,(55,60,64)),(48,(55,60,64))]
ML=[[(0,69,1.5),(1.5,72,.5),(2,76,2)],[(0,74,1.5),(1.5,72,.5),(2,71,1),(3,74,1)],[(0,79,2),(2,76,1),(3,71,1)],[(0,72,3),(3,76,1)],[(0,81,1.5),(1.5,79,.5),(2,77,1),(3,76,1)],[(0,74,1),(1,76,1),(2,77,1),(3,79,1)],[(0,76,3),(3,74,.5),(3.5,72,.5)],[(0,72,4)]]
MN=[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))]   # sedih: Am F Dm E
def piano(n0,n1,kuat,ak=AK,rapat=0,mel=None,okt=0,geser=0):
    for n in range(n0,n1):
        q=n-n0+geser*4;b,k=ak[(q//4)%len(ak)];i=q%4;t=bt(n);h=lambda:R.uniform(0,.014)
        if i==0:nt(PNO,t,b,30+34*kuat,B*3.9);kuat>.6 and nt(PNO,t,b-12,26+30*kuat,B*3.9)
        o=(k[0],k[1],k[2],k[1]);nt(PNO,t+h(),o[i],24+30*kuat,B*1.7)
        if rapat:nt(PNO,t+B/2+h(),o[(i+2)%4]+(12 if rapat>1 else 0),20+26*kuat,B*1.2)
    if mel is not None:melodi(PNO,n0,n1,mel,okt,geser)
def melodi(ch,n0,n1,v,okt=0,geser=0,m=ML,lg=.96):
    for n in range(n0,n1,4):
        for a,p,d in m[((n-n0)//4+geser)%len(m)]:
            if n+a<n1:nt(ch,bt(n+a)+(R.uniform(0,.012) if ch!=STR else -.03),p+okt,v*(1+.10*(p-74)/10),min(d,n1-n-a)*B*lg)
def gesek(ch,n0,n1,v,ak=AK,okt=0,geser=0,bas=1):   # akor panjang
    for n in range(n0,n1,4):
        b,k=ak[((n-n0)//4+geser)%len(ak)];d=min(4,n1-n)*B*1.02
        for p in k:nt(ch,bt(n)-.04,p+okt,v,d)
        bas and nt(CEL if ch==STR else ch,bt(n)-.04,b,v,d)
lm=lambda a:nb(T[a])
for c in PROG:cc(c,0,7,100);cc(c,0,11,100);cc(c,0,91,62)
cc(STR,0,7,92);cc(PAD,0,7,74);cc(BOX,0,7,92);cc(PIZ,0,7,84);cc(TIM,0,7,96)
# ---------- PART 1
a,b=nb(0),lm('B1')   # kardus jalan: celesta kecil + pizzicato penasaran
for i,n in enumerate(range(a,b)):
    nt(PIZ,bt(n),(45,57,52,57)[i%4],46,.4);i%2==1 and nt(BOX,bt(n)+B/2,(76,72,71,69)[(i//2)%4],44,1.4)
piano(b,lm('C1'),.30,MN,0);melodi(BOX,lm('B3'),lm('C1'),40,0,0,[[(0,76,1),(1,74,1),(2,72,2)],[(0,72,1),(1,71,1),(2,69,2)]]);cc(CEL,T['B2'],11,0);gesek(CEL,lm('B2'),lm('C1'),44,MN,0,1,0);lerek(CEL,T['B2'],T['B3'],10,86);lerek(CEL,T['C1']-1.6,T['C1'],86,0)
c0,c1=lm('C1'),lm('D3')   # napi: jenaka, ringan
for i,n in enumerate(range(c0,c1)):
    k=AK[(6,3,4,5)[(i//4)%4]];nt(PIZ,bt(n),(k[0]+12 if i%2==0 else k[1][1]),58,.3);nt(PIZ,bt(n)+B/2,k[1][2] if i%2 else k[1][0],40,.25)
    if i%8 in(0,3,4,6):nt(BOX,bt(n),k[1][(i//2)%3]+12,46,.9)
t=T['D3'];[nt(CEL,t,p,40,T['D5']-t+.6) for p in(33,40)];cc(CEL,t-.05,11,8);lerek(CEL,t,t+1.2,8,64);lerek(CEL,T['D4'],T['D4']+1.2,64,0)
e0,e1=lm('E1'),lm('F1')   # belajar baca: hangat, kotak musik mainin tema
cc(CEL,T['E1']-.1,11,80);piano(e0,e1,.34,AK,1);melodi(BOX,e0,e1,50,0);cc(STR,T['E1'],11,0);gesek(STR,e0,e1,50,AK,0,0,0);lerek(STR,T['E2'],T['E3']+1.5,0,82);lerek(STR,T['F1']-1.,T['F1']+.4,82,0)
f0=T['F1'];[nt(PNO,bt(lm('F1')+i*2),p,34-2*i,3.) for i,p in enumerate((69,68,64))];g0=T['F2'];[nt(CEL,g0,p,46,T['F4']-g0) for p in(33,45)];cc(CEL,g0-.05,11,0);lerek(CEL,g0,T['F3'],0,88);lerek(CEL,T['F3'],T['F3']+.9,88,0)
n5=lm('F4');[nt(PNO,bt(n5+i*3),p,30+2*i,B*3.4) for i,p in enumerate((57,64,60,65,64,68)) if bt(n5+i*3)<T['X1']-.4]
[nt(TIM,T['X1']+.02,p,84,2.6) for p in(33,45)];[nt(PNO,T['X1']+.02,p,50,3.0) for p in(33,45)]
# ---------- PART 2
g1=lm('G1');cc(CEL,T['G1']-.1,11,20);melodi(CEL,g1,lm('G2'),62,-12,0,[[(0,69,2),(2,68,2)],[(0,64,3),(3,65,1)],[(0,64,4)]]);lerek(CEL,T['G1'],T['G1']+1.5,20,95);nt(PNO,T['G1']+.1,33,40,4);nt(CEL,T['G2']+.35,33,60,T['H1']-T['G2']-.4);nt(CEL,T['G2']+.35,34,46,T['H1']-T['G2']-.4)
h0,h1=lm('H1'),lm('I1');piano(h0,h1,.36,AK,0,54,0,2);cc(STR,T['H1'],11,0);gesek(STR,h0,h1,56,AK,0,2);lerek(STR,T['H1'],T['H3'],0,70);lerek(STR,T['H3'],T['H4']+1.8,70,108);lerek(STR,T['H4']+1.8,T['I1']+.3,108,0)
i0,i1=lm('I1'),lm('J1');piano(i0,i1,.34,AK,1);melodi(BOX,i0,i1,46,0);cc(PAD,T['I1'],11,0);gesek(PAD,i0,i1,44,AK,0,0,0);lerek(PAD,T['I2'],T['I5'],0,84);cc(STR,T['I2'],11,0);gesek(STR,lm('I3'),i1,56,AK,12,(lm('I3')-i0)//4,0);lerek(STR,T['I3'],T['J1']-.2,0,84);lerek(STR,T['J1'],T['J1']+.8,84,0);lerek(PAD,T['J1'],T['J1']+.9,84,0)
j0,j1=lm('J1'),lm('K1')   # sidang: tegang tapi berwibawa
cc(CEL,T['J1'],11,50);gesek(CEL,j0,j1,50,MN,0,0,0);[nt(TIM,bt(n),33,30 if n%2 else 40,.6) for n in range(lm('J2'),lm('J5'))];[nt(PNO,bt(n),MN[((n-j0)//4)%4][1][(n-j0)%3]+(12 if (n-j0)%4==3 else 0),36,B*1.6) for n in range(j0,j1)]
lerek(CEL,T['J2'],T['J4']+2,50,92);lerek(CEL,T['J5'],T['K1'],92,30)
# tanjakan halus menuju beat
k0=lm('K1');nk=-k0;piano(k0,0,.30,AK,0,None,0,(8-(nk+3)//4%8)%8);cc(STR,T['K1'],11,0);[nt(STR,bt(n),p,60,B*4.05 if n+4<=0 else -n*B) for n in range(k0,0,4) for p in (AK[(4,5,4,5)[((n-k0)//4)%4]][1])];lerek(STR,T['K1'],TB-.05,4,104);cc(PAD,T['K1'],11,0);[nt(PAD,bt(n),p,50,min(4,-n)*B) for n in range(k0,0,4) for p in(67,74)];lerek(PAD,T['K2'],TB-.05,0,92)
[nt(PNO,bt(-4+i)+B/2*j,p,34+5*(2*i+j),B) for i in range(4) for j,p in enumerate(((55,62),(67,71),(74,79),(83,86))[i])];[nt(TIM,TB-B*2+i*B/6,43,18+5.5*i,.3) for i in range(12)]
# ---------- puncak: tema penuh, 8 bar
e_=nb(T['K7']);cc(STR,TB-.02,11,112);cc(PAD,TB-.02,11,92);cc(CEL,TB-.02,11,112);L_=max(e_,24)
piano(0,e_,1.,AK,2);melodi(PNO,0,e_,84,0);melodi(PNO,0,e_,64,12);melodi(STR,0,e_,92,0);melodi(STR,0,e_,78,12);gesek(STR,0,e_,64,AK,0);gesek(PAD,0,e_,58,AK,12,0,0);melodi(HRN,0,e_,52,-12);cc(HRN,TB,11,84)
for n in range(0,e_):
    n%4==0 and nt(TIM,bt(n),AK[(n//4)%8][0]-(12 if AK[(n//4)%8][0]>45 else 0),92 if n%16==0 else 70,1.6);n%4==2 and nt(TIM,bt(n),AK[(n//4)%8][0],44,.8);n%4==0 and nt(GLK,bt(n),AK[(n//4)%8][1][2]+24,40,1.5)
# pulang: reda, kotak musik nutup lagu
z=nb(TOT);k8=nb(T['K8']);r0=(4-e_%4)%4;piano(e_,z-5,.42,AK,1,None,0,(e_//4)%8);gs=(e_//4)%8;gesek(STR,e_,z-5,54,AK,0,gs);lerek(STR,T['K7'],T['K7']+1.5,112,74);lerek(STR,TOT-5,TOT-1,74,0);melodi(PNO,e_,z-5,54,0,gs);melodi(BOX,k8,z-5,48,0,(k8//4)%8)
[nt(PNO,TOT-3.1+.10*i,p,46-2*i,3.4) for i,p in enumerate((36,48,55,60,64,72))];nt(BOX,TOT-2.1,76,44,2);nt(BOX,TOT-1.5,79,38,2)
def vl(n):
    q=[n&127];n>>=7
    while n:q.append(128|(n&127));n>>=7
    return bytes(reversed(q))
E.sort(key=lambda e:(e[0],e[1]&0xF0!=0x80));o=bytearray();[o.extend(bytes([0,0xC0|c,p])) for c,p in PROG.items()];l=0
for t,s,p,v in E:k=int(t*TK);o+=vl(k-l)+bytes([s,p,v]);l=k
o+=bytes([0,0xFF,0x2F,0]);open(H+'sfx/musik.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TK)+b'MTrk'+struct.pack('>I',len(o)+7)+bytes([0,0xFF,0x51,3,0x0F,0x42,0x40])+o)
r=subprocess.run(['fluidsynth','-ni','-g','.6','-r','48000','-o','synth.reverb.room-size=0.75','-o','synth.reverb.level=0.55','-o','synth.reverb.width=0.8','-o','synth.chorus.active=0','-F',H+'sfx/musik.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',H+'sfx/musik.mid'],capture_output=True,text=True);print(r.stderr[-300:],len(E),'nada; TB',round(TB,2),'TOT',round(TOT,2))
