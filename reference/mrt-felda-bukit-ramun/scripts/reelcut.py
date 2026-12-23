import cv2,numpy as np,subprocess,sys
from playwright.sync_api import sync_playwright
from grade import grade
T=[(0,2.7,'<small>Next station:</small>Felda Bukit Ramun'),(4.0,6.3,'Bumbung macam pelepah.'),(6.3,8.4,'Keliling dia? Sawit.'),(8.4,10.1,'Ada lori sawit. Ada lembu.'),(10.1,12.1,'Stesen je tak wujud. Lagi.')]
css="""*{margin:0}body{width:1080px;height:360px;background:transparent;text-align:center}div{display:inline-block;background:#0b3f33;color:#fff3d6;font-family:'Archivo Black'}
.t{font-size:32px;line-height:62px;border-radius:31px;padding:0 26px}.h{font-size:58px;line-height:1.15;border-radius:26px;padding:24px 34px;letter-spacing:-.01em}small{display:block;font:700 38px/1.3 Inter;color:#ffb469;letter-spacing:0}"""
L=[]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':360})
    for h in ['<div class=t>CONCEPT • tak wujud (lagi)</div>']+[f'<div class=h>{x[2]}</div>' for x in T]:
        g.set_content(f'<meta charset=utf8><style>{css}</style><body>{h}'); g.wait_for_timeout(200); d=g.screenshot(omit_background=True); L.append(cv2.imdecode(np.frombuffer(d,'u1'),-1))
def put(im,l,y,a=1):
    A=l[...,3:].astype('f4')/255*a; R=im[y:y+360]; R[:]=(R*(1-A)+l[...,:3]*A).astype('u1')
def frame(i):
    im=grade(cv2.imread(f'reel/f/{i:04d}.jpg')); t=i/30; put(im,L[0],262)
    for k,(a,b,_) in enumerate(T):
        if a<=t<b: q=1 if k==0 else min(1,(t-a)/.2); q=min(q,max(0,(b-t)/.15)) if k<4 else q; put(im,L[k+1],350+int(24*(1-q)),q)
    return im
if len(sys.argv)>1:
    cv2.imwrite('sheet.png',np.hstack([cv2.resize(frame(i),(405,720),interpolation=3) for i in eval(sys.argv[1])])); sys.exit()
import os; os.makedirs('final',exist_ok=True)
f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','final/reel1_station_spin.mp4'],stdin=subprocess.PIPE)
for i in range(360): f.stdin.write(frame(i).tobytes())
f.stdin.close(); f.wait()
