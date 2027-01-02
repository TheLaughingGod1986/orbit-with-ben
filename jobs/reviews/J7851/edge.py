exec(open("pcm.py").read().split("SR=48000")[0])
SR=48000
def rms(x): x=x.astype(float)/32768; return round(20*np.log10(np.sqrt(np.mean(x**2))+1e-12),1)
for name,x in (("v01",a),("v02",b)):
    print(name,[ (round(t,2),rms(x[int(t*SR):int(t*SR)+480])) for t in np.arange(433.55,433.95,0.01)])
print("v02 tail side",[ (round(t,2),rms(b[int(t*SR):int(t*SR)+480])) for t in np.arange(442.3,442.7,0.01)])
print("v01 tail side",[ (round(t,2),rms(a[int(t*SR):int(t*SR)+480])) for t in np.arange(440.5,440.9,0.01)])
s0=int(round(433.772*SR))
print("v01 samples around s0",a[s0-5:s0+5,0].tolist())
print("v02 samples around s0",b[s0-5:s0+5,0].tolist())
