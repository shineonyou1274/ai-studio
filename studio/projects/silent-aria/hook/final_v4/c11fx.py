import subprocess,numpy as np
from PIL import Image,ImageFilter
H='/home/user/silent-aria/hook/v21/'
def rd(f,ss=0):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-vf','fps=24,scale=480:854','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,854,480,3).astype(np.float32)/255
A=rd(H+'c11_draft.mp4');B=rd(H+'c10_draft.mp4',2.3)
print(A.shape,B.shape)
yy=np.linspace(0,1,854)[:,None]
out=[]
for k,f in enumerate(A):
    R,G,Bc=f[...,0],f[...,1],f[...,2]
    lum=0.3*R+0.59*G+0.11*Bc
    red=np.clip((R-G-0.22)/0.2,0,1)*np.clip((0.55-G)/0.2,0,1)*np.clip((yy-0.40)/0.08,0,1)
    red=np.asarray(Image.fromarray((red*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)),np.float32)/255
    skin=np.stack([lum*1.10,lum*0.98,lum*1.0],-1)*0.9+0.06
    g=f*(1-0.85*red[...,None])+skin*(0.85*red[...,None])
    p=B[k%len(B)]*np.array([0.55,0.45,0.75])*0.9
    w=np.clip((0.10-lum)/0.10,0,1)
    w=np.asarray(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)),np.float32)/255
    g=g+p*w[...,None]*0.8
    out.append((np.clip(g,0,1)*255).astype(np.uint8))
out=np.array(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','480x854','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','c11_fx.mp4'],input=out.tobytes(),check=True)
idx=[0,12,30,48,60,80,95]
Image.fromarray(np.hstack([np.vstack([(A[i]*255).astype(np.uint8),out[i]]) for i in idx if i<len(A)])).resize((7*240,854)).save('c11cmp.jpg',quality=85)
