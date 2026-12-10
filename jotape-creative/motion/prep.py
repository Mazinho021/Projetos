import subprocess as sp, numpy as np, json, wave
A='/home/user/Projetos/jotape-creative/audio/'
SR=48000; DUR=31.5
def load(f):
    r=sp.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.float32)
v=np.zeros(int(SR*DUR),np.float32)
g1=load(A+'voz-g1-15s.wav'); g3=load(A+'voz-g3-6s.wav')
v[:len(g1)]+=g1; s=int(24*SR); v[s:s+len(g3)]+=g3[:len(v)-s]
np.save('voz.npy',v)
fr=SR//30; env=[float(np.sqrt(np.mean(v[i:i+fr]**2))) for i in range(0,int(DUR*30)*fr,fr)]
m=np.percentile([e for e in env if e>1e-4],95); env=[round(min(1,e/m),3) for e in env]
w=wave.open('voz16.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
x=sp.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','16000','-f','s16le','-'],input=v.tobytes(),capture_output=True).stdout
w.writeframes(x); w.close()
from faster_whisper import WhisperModel
a=np.frombuffer(x,np.int16).astype(np.float32)/32768
segs,_=WhisperModel('medium',compute_type='int8').transcribe(a,language='pt',word_timestamps=True,condition_on_previous_text=False)
lines=[]
for sg in segs:
    print(f'{sg.start:.2f}-{sg.end:.2f}',sg.text)
    for wd in sg.words: print('   ',wd.word,round(wd.start,2),round(wd.end,2))
json.dump({'env':env},open('env.json','w'))
