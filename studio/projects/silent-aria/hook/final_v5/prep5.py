import subprocess,numpy as np
from PIL import Image,ImageFilter
H='/home/user/silent-aria/';S='/tmp/claude-0/-home-user/c27354b7-6bb1-5b24-9e42-1df9ddf96cb2/scratchpad/fin/'
subprocess.run(['ffmpeg','-v','error','-y','-ss','1.0','-i',H+'hook/v11/w02_draft.mp4','-frames:v','1',S+'aud.png'],check=True)
aud=Image.open(S+'aud.png').convert('RGB').crop((60,150,330,630)).resize((1080,1920)).transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(38))
A=np.asarray(aud,np.float32)/255
def theatre(im,out,gain=None,amt=0.9):
    im=im.convert('RGB').resize((1080,1920),Image.LANCZOS);f=np.asarray(im,np.float32)/255
    if gain is not None:f=np.clip(f*np.array(gain),0,1)
    lum=f@np.array([.3,.59,.11])
    w=np.clip((0.22-lum)/0.22,0,1);w=np.asarray(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)),np.float32)/255
    g=1-(1-f)*(1-A*amt*w[...,None])                 # 어두운 배경에만 극장 불빛을 스크린 합성
    g=g*np.array([1.05,1.0,0.90])                    # 극장의 따뜻한 조명
    g=g+A.mean((0,1))*0.05
    Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).save(S+out)
p=Image.open(H+'serena_owner/3_옆얼굴.webp');x0=474-317+170
theatre(p.crop((x0,0,x0+635,1129)),'ser_profile_th.png',gain=[1.103,1.15,1.196])
theatre(Image.open(H+'hook/v17/hs_owner_tone70.png'),'ser_smile_th.png')
a=Image.open(S+'ser_profile_th.png').resize((405,720));b=Image.open(S+'ser_smile_th.png').resize((405,720));c=Image.new('RGB',(810,720));c.paste(a,(0,0));c.paste(b,(405,0));c.save(S+'ser_th.jpg')
