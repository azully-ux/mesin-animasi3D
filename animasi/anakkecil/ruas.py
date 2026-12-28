"""python3 ruas.py MENTAH SHOT KELUAR.mp4 : satu ruas video tanpa suara (jalan paralel, lalu disambung)"""
import sys,subprocess,time,os;os.environ['CPT']='1'
FR,sh_,out=sys.argv[1:4];sys.argv=['gabung.py',FR,'x']
src=open('gabung.py').read();exec(compile(src[:src.index("if __name__=='__main__':")].replace('__file__',"'/home/user/animasi/anakkecil/gabung.py'"),'g','exec'))
T=round(TOT*FPS);j_=[x[0] for x in SH].index(sh_);aw=lambda x:max(0,math.ceil(x*FPS-.5-1e-9));a=aw(SH[j_][1]);b=aw(SH[j_+1][1]) if j_+1<len(SH) else T
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','1','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-g','60',out],stdin=subprocess.PIPE)
t0=time.time()
for k in range(a,b if not __import__('os').environ.get('TES') else a+20):ff.stdin.write(frame(k).tobytes())
ff.stdin.close();print(sh_,b-a,round(time.time()-t0,1),ff.wait(),flush=True)
