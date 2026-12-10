import numpy as np, subprocess as sp
from scipy.signal import butter, sosfilt
SR=48000; DUR=31.5; n=int(SR*DUR); R=np.random.default_rng(1)
def T(d): return np.arange(int(SR*d))/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def norm(x,peak=1.0): return x/(np.max(np.abs(x))+1e-9)*peak
fx=np.zeros(n); mus=np.zeros(n); amb=np.zeros(n)
def put(buf,t,x,g=1.0):
    i=int(t*SR); x=x[:max(0,n-i)]; buf[i:i+len(x)]+=x*g
def plim(f1=1568,f2=2093):
    t=T(0.5); a=np.sin(2*np.pi*f1*t)*np.exp(-t*14)*(t<0.09); b=np.sin(2*np.pi*f2*t)*np.exp(-(t-0.08).clip(0)*7)*(t>=0.08)
    return norm(a+b+0.3*np.sin(2*np.pi*2*f2*t)*np.exp(-t*20)*(t>=0.08),0.8)
def whoosh(d=0.5,lo=300,hi=3000,peak=0.8):
    t=T(d); x=R.standard_normal(len(t)); env=np.sin(np.pi*t/d)**2
    h=len(x)//2; return norm(np.concatenate([bp(x[:h],lo,hi*0.5),bp(x[h:],lo*1.5,hi)])*env,peak)
def click(d=0.05,f=2500,peak=0.9):
    t=T(d); return norm(hp(R.standard_normal(len(t)),f)*np.exp(-t*90),peak)
def thump(f=60,d=0.5,peak=1.0):
    t=T(d); ph=2*np.pi*np.cumsum(f*(1+2*np.exp(-t*30)))/SR; return norm(np.sin(ph)*np.exp(-t*7),peak)
def bell(fs=(880,1320,2640),d=1.0,peak=0.7):
    t=T(d); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*(4+i*2)) for i,f in enumerate(fs)),peak)
def room(d,g):
    t=T(d); fan=lp(R.standard_normal(len(t)),220)+0.15*np.sin(2*np.pi*55*t)
    cr=np.sin(2*np.pi*4700*t)*((np.sin(2*np.pi*22*t)>0.3)*(np.sin(2*np.pi*0.9*t)>0.2))
    return (norm(fan,0.25)+cr*0.035)*g
r=room(9.78,1.0); r[-1440:]*=np.linspace(1,0,1440); put(amb,0,r)
put(amb,27.0,room(3.0,0.8))
put(fx,0.30,plim(),0.9)
t=T(0.45); put(fx,3.70,norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(260+60*np.sin(2*np.pi*7*t)+R.standard_normal(len(t))*30)/SR)),300,2500)*np.sin(np.pi*t/0.45),0.45))
put(fx,4.45,whoosh(0.55))
put(fx,7.45,click(0.06,1800,0.7)); put(fx,7.62,click(0.06,1800,0.7))
put(fx,9.78,click(0.05,1500,1.0)); put(fx,9.78,thump(120,0.15,0.6))
t=T(0.55); put(fx,10.35,norm(hp(R.standard_normal(len(t)),2000)*(R.random(len(t))>0.6)*np.linspace(0.2,1,len(t)),0.35))
t=T(0.7); tear=bp(R.standard_normal(len(t)),900,5000)*(0.4+0.6*(lp(R.random(len(t)),40)>0.5)); put(fx,10.9,norm(tear*np.exp(-t*2.2),0.9))
put(fx,10.9,thump(45,0.8,0.7))
put(fx,12.45,norm(lp(R.standard_normal(int(0.12*SR)),900)*np.exp(-T(0.12)*40),0.7))
put(fx,14.55,whoosh(0.6,120,2500,1.0)); put(fx,14.6,thump(40,0.9,0.9))
bpm=128; beat=60/bpm; t0=15.0; notes=[55,55,65.4,49,55,55,73.4,65.4]
for k in range(200):
    tt=t0+k*beat/2
    if tt>=21.0: break
    if k%2==0: put(mus,tt,thump(55,0.35,1.0))
    if k%4==2: put(mus,tt,norm(bp(R.standard_normal(int(0.2*SR)),1200,6000)*np.exp(-T(0.2)*18),0.7))
    put(mus,tt,norm(hp(R.standard_normal(int(0.05*SR)),7000)*np.exp(-T(0.05)*60),0.25))
    f=notes[(k//2)%8]; tb=T(beat/2*0.95); saw=2*((tb*f*2)%1)-1; put(mus,tt,lp(saw,900)*np.exp(-tb*4)*0.6)
    if k%8==0: tb=T(beat*2); put(mus,tt,lp(sum(np.sign(np.sin(2*np.pi*f*m*4*tb)) for m in (1,1.26,1.5)),2500)*np.exp(-tb*1.5)*0.12)
mus[int(21.0*SR):]=0
for tk in (15.45,16.05,16.65): put(fx,tk,click(0.08,3000,1.0)); put(fx,tk,thump(90,0.18,0.5))
t=T(0.3); put(fx,17.25,norm(np.sin(2*np.pi*np.cumsum(np.linspace(400,1800,len(t)))/SR)*np.exp(-t*8)+0.4*hp(R.standard_normal(len(t)),4000)*np.exp(-t*20),0.8))
t=T(3.0); put(fx,18.0,norm(bp(R.standard_normal(len(t)),200,1200)*(0.6+0.4*np.sin(2*np.pi*0.5*t)),0.25))
put(fx,18.8,bell((660,990,1980),0.9,0.7)); put(fx,18.8,thump(70,0.3,0.5))
put(fx,20.0,bell((880,1320,2640),0.9,0.7)); put(fx,20.0,thump(70,0.3,0.5))
t=T(2.9); put(fx,21.0,norm((np.sin(2*np.pi*48*t)+0.5*np.sin(2*np.pi*96*t))*(0.6+0.4*np.sin(2*np.pi*6*t))*np.minimum(1,t*4)*np.minimum(1,(2.9-t)*3),0.7))
put(fx,22.2,whoosh(0.45,500,4000,0.6)); put(fx,22.8,whoosh(0.6,150,1500,0.9))
put(fx,24.2,thump(55,0.6,1.0)); put(fx,25.6,bell((1760,2637,3520),0.8,0.55))
for tk in (27.2,27.5,27.8,28.1): put(fx,tk,plim(),0.7)
put(fx,30.1,plim(),0.9); put(fx,30.1,thump(50,1.2,0.7))
v=np.load('voz.npy')[:n].astype(np.float64)
def rms(x): y=x[np.abs(x)>1e-4]; return np.sqrt(np.mean(y**2))
fxn,musn,ambn=norm(fx),norm(mus),norm(amb)
mix=v + fxn*rms(v)/rms(fxn)*10**(-6/20) + musn*rms(v)/rms(musn)*10**(-11/20) + ambn*rms(v)/rms(ambn)*10**(-18/20)
sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
print('ok')
