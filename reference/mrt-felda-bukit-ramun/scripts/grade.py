import cv2,numpy as np
x=np.arange(256)/255.; k=x+.17*np.sin(2*np.pi*(x-.5))*.9*0; c=np.clip(x-.055*np.sin(2*np.pi*x),0,1); LUT=(np.clip((c-.03)/.93,0,1)*255).round().astype('u1')
def grade(im,sat=1.28):
    im=cv2.LUT(im,LUT); g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return cv2.addWeighted(im,sat,g,1-sat,0)
