import numpy as np,cv2
r=np.random.default_rng(3);S=1024;im=np.full((S,S,3),(60,30,140),np.uint8)   # BGR magenta tua, bercak emas
P=[(x*128+r.uniform(-34,34)+(64 if y%2 else 0),y*128+r.uniform(-34,34)) for x in range(8) for y in range(8)]
for x,y in P:
    a=r.uniform(26,42);b=r.uniform(20,34);t=r.uniform(0,180)
    for dx in(-S,0,S):
        for dy in(-S,0,S):c=(int(x+dx),int(y+dy));cv2.ellipse(im,c,(int(a),int(b)),t,0,360,(70,170,235),-1,cv2.LINE_AA);cv2.ellipse(im,c,(int(a*.55),int(b*.55)),t,0,360,(45,25,105),-1,cv2.LINE_AA)
cv2.imwrite('macan.png',im)
