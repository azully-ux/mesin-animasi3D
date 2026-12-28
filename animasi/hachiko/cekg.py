"""python3 cekg.py FOLDER keluar.png t1,t2 [lebar]"""
import sys
w=int(sys.argv.pop()) if len(sys.argv)>4 else 480;T=sys.argv.pop();exec(open('gabung.py').read().split("if __name__=='__main__'")[0])
import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((w,w*16//9)) for q in T.split(',')];o=I.new('RGB',(w*len(L),w*16//9));[o.paste(m,(w*i,0)) for i,m in enumerate(L)];o.save(OUT)
