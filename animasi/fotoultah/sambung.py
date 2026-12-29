"""python3 sambung.py : versi lengkap + Part 1 (gantung, layar gelap BERSAMBUNG) + Part 2"""
import sys,subprocess,os;sys.argv=['gabung.py','jadi','x'];exec(compile(open('gabung.py').read().replace('__file__',"'/home/user/animasi/fotoultah/gabung.py'"),'g','exec'))
HS=HERE+'hasil/';os.makedirs(HS,exist_ok=True);R_=[s[0] for s in SH];hil=[s for s in R_ if not os.path.exists(HERE+f'ruas/{s}.mp4')];assert not hil,hil
LB_=4.2
def bersambung():
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-g','60',HERE+'ruas/_bersambung.mp4'],stdin=subprocess.PIPE)
    for n in range(int(LB_*60)):
        t=n/60;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);a=ease((t-.7)/.7);kd=1 if int(t*29)%23 else .5;tulis(c,'BERSAMBUNG',540,880,132,0xFFFFFFFF,.5,0,a*kd);b=ease((t-1.6)/.4);tulis(c,'Menurut lu, KAMU siapa?',540,1010,66,AKSEN,.5,0,b);tulis(c,'Tulis di komen. Lanjut Part 2.',540,1095,48,0xFFB9C2CC,.5,0,ease((t-2.1)/.4));ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close();ff.wait()
bersambung();x,_=sf.read(HERE+'jadi/mix.wav');aw=lambda q:max(0,math.ceil(q*FPS-.5-1e-9))/FPS;p=aw(X_('X1'));d1=aw(X_('D1'))
ek=np.zeros((int(LB_*SR),2));q=x[int(p*SR):int(d1*SR)];ek[:len(q)]=q*np.linspace(1,.0,len(q))[:,None]**.5;k=ambil('ketuk_268500.mp3',None);[ek.__setitem__((slice(i,i+min(len(k),len(ek)-i)),slice(None)),ek[i:i+len(k)]+(k[:len(ek)-i]*g)[:,None]) for i,g in((int(2.5*SR),.30),)]
def jadi_(nm,daf,au):
    sf.write(HS+'_a.wav',au,SR);f=lambda a:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',a,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);g=-13.7-f(HS+'_a.wav');open(HS+'_d.txt','w').write(''.join(f"file '{HERE}ruas/{s}.mp4'\n" for s in daf))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',HS+'_d.txt','-i',HS+'_a.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={g}dB,alimiter=limit=0.79:attack=3:release=60:level=0','-ar','48000','-c:a','aac','-b:a','320k','-movflags','+faststart',HS+nm],check=True)
    b=subprocess.run(['ffmpeg','-hide_banner','-i',HS+nm,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;v=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate,duration','-of','csv=p=0',HS+nm],capture_output=True,text=True).stdout.split();print(nm,v,'LUFS',re.findall(r'I:\s+(-?[\d.]+) LUFS',b)[-1],'puncak',re.findall(r'Peak:\s+(-?[\d.]+)',b)[-1],os.path.getsize(HS+nm)//1000000,'MB',flush=True)
i=R_.index('X1');jadi_('FOTO ULANG TAHUN - LENGKAP.mp4',R_,x);jadi_('FOTO ULANG TAHUN - PART 1.mp4',R_[:i]+['_bersambung'],np.concatenate([x[:int(p*SR)],ek]));jadi_('FOTO ULANG TAHUN - PART 2.mp4',R_[i+1:],x[int(d1*SR):])
for q in('_a.wav','_d.txt'):os.remove(HS+q)
