import numpy as np, wave, sys
sr=44100; D=float(sys.argv[1]); n=int(sr*D); t=np.arange(n)/sr
out=np.zeros(n); f=lambda m: 440*2**((m-69)/12)
prog=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
for k in range(int(D/4)+1):
    ch=prog[k%4]; s0=int(k*4*sr); s1=min(n,s0+int(4.6*sr))
    if s0>=n: break
    tt=np.arange(s1-s0)/sr; env=np.minimum(1,tt/1.2)*np.minimum(1,(4.6-tt)/1.0)
    for m in ch:
        for det in (-0.08,0.08): out[s0:s1]+=0.05*env*np.sin(2*np.pi*f(m+det)*tt)*(1+0.3*np.sin(2*np.pi*0.2*tt))
    out[s0:s1]+=0.035*env*np.sin(2*np.pi*f(ch[0]-12)*tt)
step=60/90/2
for j in range(int(D/step)):
    ch=prog[int(j*step/4)%4]; m=(ch+[ch[0]+12])[[0,1,2,3,2,1][j%6]]+12
    s0=int(j*step*sr); s1=min(n,s0+int(1.6*sr)); tt=np.arange(s1-s0)/sr
    out[s0:s1]+=0.03*np.exp(-tt*3.2)*np.minimum(1,tt/0.005)*(np.sin(2*np.pi*f(m)*tt)+0.25*np.sin(2*np.pi*2*f(m)*tt))
for d,g in ((0.11,0.3),(0.23,0.22),(0.37,0.15),(0.53,0.1)):
    k=int(d*sr); out[k:]+=g*out[:-k]
out*=np.minimum(1,t/1.5)*np.minimum(1,(D-t)/2.0); out/=np.abs(out).max()*1.05
st=np.stack([out,np.roll(out,int(0.012*sr))],1)
with wave.open(sys.argv[2],'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes())
