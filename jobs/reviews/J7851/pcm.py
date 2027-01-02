import os,sys,subprocess,numpy as np
V=os.path.expanduser("~/YouTube/ww2/02_Video-Projects/039_U-505-Boarding-Party/02_Voiceover/")
def pcm(f):
    r=subprocess.run(["ffmpeg","-v","error","-i",V+f,"-f","s16le","-acodec","pcm_s16le","-"],capture_output=True)
    assert r.returncode==0 and not r.stderr, r.stderr
    return np.frombuffer(r.stdout,dtype=np.int16).reshape(-1,2)
a=pcm("u505_vo_v01.wav"); b=pcm("u505_vo_v02.wav"); p=pcm("u505_pickup_v02.wav")
SR=48000
print("len v01",len(a)/SR,"v02",len(b)/SR,"delta samples",len(b)-len(a),(len(b)-len(a))/SR)
n=min(len(a),len(b))
d=np.nonzero(np.any(a[:n]!=b[:n],axis=1))[0]; first=d[0]
print("first diff sample",first,first/SR)
# suffix: compare from end
k=1
ra=a[::-1];rb=b[::-1]
dd=np.nonzero(np.any(ra[:n]!=rb[:n],axis=1))[0][0]
print("identical tail samples",dd,"=> v01 suffix starts",(len(a)-dd)/SR,"v02 suffix starts",(len(b)-dd)/SR)
s0=int(round(433.772*SR)); s1=int(round(440.752*SR))
print("prefix identical to 433.772:",np.array_equal(a[:s0],b[:s0]))
L=len(b)-len(a)+ (s1-s0)
print("suffix identical:",np.array_equal(a[s1:],b[s0+L:]), "inserted len s",L/SR)
ins=b[s0:s0+L]
t0=int(round(0.1*SR)); t1=int(round(8.88*SR))
seg=p[t0:t1]
print("pickup trim len",len(seg)/SR)
m=slice(int(0.02*SR),len(seg)-int(0.02*SR))
print("inserted == pickup trim (ex 20ms fade edges):",np.array_equal(ins[m],seg[m]))
def rms(x): x=x.astype(float)/32768; return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
# gaps: silence runs around splice in v02
def silent_runs(x,st,thr=-45,win=0.01):
    w=int(win*SR); out=[];cur=None
    for i in range(0,len(x)-w,w):
        s=rms(x[i:i+w])<thr
        if s and cur is None: cur=i
        if not s and cur is not None:
            if (i-cur)/SR>0.3: out.append(((st+cur)/SR,(st+i)/SR,round((i-cur)/SR,3)))
            cur=None
    return out
lo=int(430*SR); hi=int(446*SR)
print("v02 silences 430-446:",silent_runs(b[lo:hi],lo))
print("v01 silences 430-444:",silent_runs(a[lo:int(444*SR)],lo))
print("edge levels ins first/last 10ms dB",rms(ins[:480]),rms(ins[-480:]),"max abs",np.abs(ins[:480]).max(),np.abs(ins[-480:]).max())
print("max abs at boundary samples",b[s0-2:s0+2].tolist(),b[s0+L-2:s0+L+2].tolist())
