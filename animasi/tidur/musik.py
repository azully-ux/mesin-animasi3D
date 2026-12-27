"""Musik akustik pendek (gitar nilon, bas, pizzicato, klarinet, sikat drum) dimainkan FluidSynth dari sampel instrumen asli FluidR3 (lisensi MIT)."""
import mido,subprocess,random,os,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000
GT,BS,PZ,KL,DR=0,1,2,3,9
class Lagu:
    def __init__(s,bpm,seed):s.b=60/bpm;s.n=[];s.r=random.Random(seed)
    def not_(s,ch,bt,p,d,v,geser=0):   # ketukan ayun + sedikit tidak pas, seperti dimainkan orang
        f=bt%1;bt=bt+(.13 if abs(f-.5)<.01 else 0);t=max(0,bt*s.b+geser+s.r.gauss(0,.007));s.n.append((t,ch,p,d*s.b,max(1,min(127,int(v+s.r.gauss(0,5))))))
    def genjreng(s,bt,c,v,d=.45,naik=0):
        for i,p in enumerate(reversed(c) if naik else c):s.not_(GT,bt,p,d,v-3*i,i*.011)
    def tulis(s,wav,panjang,akhir=.5):
        m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));e=[]
        for ch,pr,pan,vol in((GT,24,52,100),(BS,32,64,104),(PZ,45,80,92),(KL,71,46,74)):e+=[(0,0,mido.Message('program_change',channel=ch,program=pr)),(0,1,mido.Message('control_change',channel=ch,control=10,value=pan)),(0,1,mido.Message('control_change',channel=ch,control=7,value=vol)),(0,1,mido.Message('control_change',channel=ch,control=91,value=34))]
        e+=[(0,0,mido.Message('program_change',channel=9,program=40)),(0,1,mido.Message('control_change',channel=9,control=7,value=70))]
        for a,ch,p,d,v in s.n:
            if a<panjang:e+=[(a,3,mido.Message('note_on',channel=ch,note=p,velocity=v)),(min(a+d,panjang),2,mido.Message('note_off',channel=ch,note=p))]
        e.sort(key=lambda x:(x[0],x[1]));w=0
        for a,_,g in e:k=int(round(a*1920));g.time=k-w;w=k;t.append(g)
        t.append(mido.MetaMessage('end_of_track',time=1920));m.save(wav+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-R','1','-C','0','-F',wav,SF,wav+'.mid'],check=True,capture_output=True)
        x,_=sf.read(wav);n=int((panjang+akhir)*SR);x=x[:n];k=int(akhir*SR);i=int(panjang*SR);x[i:i+k]*=(np.linspace(1,0,k)**1.5)[:len(x[i:i+k]),None];return x
AK=[((55,59,62,67),43,38),((56,59,62,64),40,47),((57,60,64,67),45,40),((54,60,62,66),38,45)]   # G  E7  Am7  D7
# melodi jarang-jarang; tiap frasa beda
M1={2:[(0,71),(.5,74),(1,71),(2.5,67)],3:[(1,68),(1.5,71),(2,74)],4:[(.5,72),(1,76),(2,72),(2.5,69)],6:[(0,74),(1,71),(1.5,67),(2,69),(2.5,71)]}
M2={0:[(0,67,.9),(1,71,.45),(1.5,74,1.3)],1:[(0,76,.9),(1,74,.45),(1.5,71,1.0),(3,68,.8)],2:[(.5,69,.4),(1,72,.45),(1.5,76,1.2),(3,74,.7)],3:[(0,72,.9),(1,69,.5),(1.5,66,1.2)]}
def siang(wav,d):
    L=Lagu(101,3)
    for br in range(int(d/L.b/4)+1):
        c,a,b=AK[br%4];o=br*4;L.not_(BS,o,a,.8,78);L.not_(BS,o+2,b,.8,70)
        if br%4==3:L.not_(BS,o+3,b+2,.5,60)
        L.genjreng(o+1,c[1:],50,.30);L.genjreng(o+3,c[1:],46,.28)
        if br%2:L.genjreng(o+3.5,c[1:3],34,.2,1)
        for bt,p in M1.get(br,[]):L.not_(PZ,o+bt,p,.35,74)
    return L.tulis(wav,d,.45)
def heboh(wav,d,pelan):
    L=Lagu(112,5)
    for br in range(int(d/L.b/4)+1):
        c,a,b=AK[br%4];o=br*4;k=.62 if o*L.b>pelan-.2 else 1
        for bt,p in((0,a),(1,a+7 if a<43 else a-5),(2,b),(3,b+(2 if br%2 else -2))):L.not_(BS,o+bt,p,.7,84*k)
        for bt in(.5,1.5,2.5,3.5):L.genjreng(o+bt,c[1:],52*k,.25,int(bt)%2)
        if k==1:
            for bt in(0,1,2,3):L.not_(DR,o+bt,38 if bt%2 else 36,.2,44 if bt%2 else 50)
            for bt in(.5,1.5,2.5,3.5):L.not_(DR,o+bt,42,.1,30)
            for bt,p,q in M2.get(br%4,[]):L.not_(KL,o+bt,p,q,66)
    return L.tulis(wav,d,.35)
def malam(wav,d):   # petikan pelan, ditutup akor menggantung
    L=Lagu(76,8);P_=[(43,59,62,67,71,67,62),(40,59,64,67,71,67,64),(45,60,64,69,72,69,64),(38,57,60,66,69,66,60)];br=0
    while br*3*L.b<d-1.2:
        for i,p in enumerate(P_[br%4]):L.not_(GT,br*3+(0 if i==0 else (i-1)*.5),p,2.2 if i==0 else 1.3,54 if i==0 else 40+4*(i==4))
        br+=1
    return L.tulis(wav,d,.9)
if __name__=='__main__':
    for f,a in((siang,(16.6,)),(heboh,(9.3,6.5)),(malam,(7.8,))):x=f('/home/user/animasi/alat/'+f.__name__+'.wav',*a);print(f.__name__,len(x)/SR,abs(x).max(),np.sqrt((x**2).mean()))
