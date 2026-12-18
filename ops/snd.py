import json,wave,sys,numpy as np
R=44100;rng=np.random.default_rng(5)
for v in sys.argv[1].split(','):
    c=json.load(open(v+'.json'));n=int(c['dur']*R);a=np.zeros(n)
    def add(t,s):
        i=int(t*R);e=min(n,i+len(s));a[i:e]+=s[:e-i]
    T=np.arange(n)/R
    a+=.05*np.sin(2*np.pi*55*T)*(0.6+.4*np.sin(2*np.pi*.25*T))+.03*np.sin(2*np.pi*82.4*T)  # drone
    for t,k in c['ev']:
        x=np.arange(int(.9*R))/R
        if k=='slam':add(t,.6*np.sin(2*np.pi*(48*x+30*(1-np.exp(-x*20))))*np.exp(-5*x)+.25*rng.standard_normal(len(x))*np.exp(-30*x))
        elif k in('tick','tickhi'):f=1800 if k=='tickhi' else 1200;add(t,.25*np.sin(2*np.pi*f*x)*np.exp(-60*x))
        elif k=='buzz':add(t,.2*np.sign(np.sin(2*np.pi*110*x))*np.exp(-3*x))
        elif k=='ding':add(t,.22*(np.sin(2*np.pi*988*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-6*x))
        elif k=='boo':add(t,.45*np.sin(2*np.pi*(70*x-15*x*x))*np.exp(-2.5*x)+.15*rng.standard_normal(len(x))*np.exp(-8*x))
        elif k=='end':add(t,.3*np.sin(2*np.pi*(40*x+20*(1-np.exp(-x*10))))*np.exp(-3*x))
    a=np.tanh(a*1.2)*.85
    w=wave.open(v+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
