"""Musik dingin buatan sendiri: dengung senar rendah + bas berdenyut + petikan jarang (D minor)."""
import mido,subprocess,random,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000
def dingin(wav,d,keras=1):   # keras=1: ada denyut drum; 0: cuma dengung & petikan
    r=random.Random(4);b=60/84;m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));e=[]
    for ch,pr,pan,vol in((0,48,64,58),(1,38,64,92),(2,28,40,84),(3,42,80,66)):e+=[(0,0,mido.Message('program_change',channel=ch,program=pr)),(0,1,mido.Message('control_change',channel=ch,control=10,value=pan)),(0,1,mido.Message('control_change',channel=ch,control=7,value=vol)),(0,1,mido.Message('control_change',channel=ch,control=91,value=60))]
    def n(ch,bt,p,q,v):
        a=max(0,bt*b+r.gauss(0,.005));z=min(d,a+q*b)
        if a<d-.05:e.extend([(a,3,mido.Message('note_on',channel=ch,note=p,velocity=int(max(1,min(127,v+r.gauss(0,4)))))),(z,2,mido.Message('note_off',channel=ch,note=p))])
    A=[38,38,34,33];M=[[(0,62),(1.5,65),(2.5,64)],[(.5,62),(2,57)],[(0,62),(1.5,65),(2.5,69)],[(0,68),(1.5,64)]]
    for br in range(int(d/b/4)+1):
        o=br*4;a=A[br%4];n(0,o,a+12,4,52);n(0,o,a+19,4,44);n(3,o,a,3.9,56)
        for i in range(8 if keras else 0):n(1,o+i*.5,a if i!=5 else a+7,.32,72 if i%4==0 else 52)
        for q,p in M[br%4]:n(2,o+q,p,1.2,66)
        if keras:
            for q in(0,2.5):n(9,o+q,36,.2,82)
            for q in(1,3):n(9,o+q,37,.2,52)
            for i in range(8):n(9,o+i*.5,42,.1,24+10*(i%2))
    e.sort(key=lambda x:(x[0],x[1]));w=0
    for a,_,g in e:k=int(round(a*1920));g.time=k-w;w=k;t.append(g)
    t.append(mido.MetaMessage('end_of_track',time=1920));m.save(wav+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-R','1','-C','0','-F',wav,SF,wav+'.mid'],check=True,capture_output=True)
    x,_=sf.read(wav);k=int(.5*SR);i=int(d*SR);x=x[:i+k];x[i:]*=(np.linspace(1,0,k)**1.5)[:len(x)-i,None];return x
