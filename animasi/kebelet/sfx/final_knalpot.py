s=open('/home/user/animasi/kebelet/sfx/ngegas2.py').read().split('# M: sekali')[0];exec(s)
B=bagian([(0,1),(.3,1.15),(1.5,2.9),(2.3,3.2),(2.6,3.0)],[(0,1),(2.6,1)],5);B*=rms(H)/rms(B[:int(.4*S)]);x=sambung(H,B)
x/=np.percentile(abs(x),99.9);t=np.arange(len(x))/S;t0=len(H)/S
g=10**(np.interp(t,[0,t0,t0+.4,t0+1.5,t0+2.6],[-4,-4,-3,5,9])/20)      # awal santai, ujung paling keras
x=np.tanh(x*g*1.0);m=int(.07*S);x[-m:]*=np.linspace(1,0,m);x*=.89/abs(x).max()
sf.write(D+'KNALPOT_FINAL.wav',x,S);subprocess.run(['ffmpeg','-y','-v','error','-i',D+'KNALPOT_FINAL.wav','-b:a','192k',D+'KNALPOT_FINAL.mp3'])
print(round(len(x)/S,2),[int(20*np.log10(rms(x[i:i+S//4])+1e-6)) for i in range(0,len(x)-S//8,S//4)],'beda warna',round(abs(spek(x[:len(H)])-spek(x[len(H):])).mean(),1))
