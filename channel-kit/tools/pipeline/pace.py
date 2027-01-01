import sys,subprocess,numpy as np,wave
src,out=sys.argv[1],sys.argv[2]
SR=24000
pcm=subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(pcm,np.int16).astype(np.float32)
fr=int(SR*0.01); n=len(x)//fr
rms=np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1)+1e-9)
thr=max(np.percentile(rms,95)*0.04,80)
quiet=rms<thr
# find quiet runs
runs=[];i=0
while i<n:
    if quiet[i]:
        j=i
        while j<n and quiet[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
outp=[];pos=0
for a,b in runs:
    L=b-a
    if a==0 or b==n: continue
    if L>=18: add=55-L if L<55 else 0      # sentence gap -> ~380 ms total, +tempo => ~400ms
    elif L>=7: add=12                       # comma-ish -> +80 ms
    else: continue
    if add<=0: continue
    mid=(a+L//2)*fr
    outp.append(x[pos:mid]); outp.append(np.zeros(add*fr,np.float32)); pos=mid
outp.append(x[pos:])
y=np.concatenate(outp)
tmp=out+'.tmp.wav'
with wave.open(tmp,'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.clip(y,-32768,32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af','atempo=0.93,apad=pad_dur=0.5,loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000',out],check=True)
import os;os.remove(tmp)
