import json,wave,numpy as np
R=44100;rng=np.random.default_rng(3)
for v in 'AB':
    c=json.load(open(v+'.json'));n=int(c['dur']*R);a=np.zeros(n)
    def add(t,s):
        i=int(t*R);e=min(n,i+len(s));a[i:e]+=s[:e-i]
    for k,h in enumerate(c['hits']):
        t=np.arange(int(.5*R))/R
        add(h,.55*np.sin(2*np.pi*(55*t+38*(1-np.exp(-t*28))/28*6))*np.exp(-9*t)+.16*rng.standard_normal(len(t))*np.exp(-60*t))
    q=c['hits'][-2]
    for j,f in enumerate((392,370,349)):
        t=np.arange(int(.7*R))/R;add(q+.45+j*.22,.12*np.sign(np.sin(2*np.pi*f*t))*np.exp(-5*t))
    a=np.tanh(a*1.1)*.8
    w=wave.open(v+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
