import json,wave,sys,numpy as np
R=44100;g=np.random.default_rng(7);v=sys.argv[1];c=json.load(open(v+'.json'));n=int(c['dur']*R);a=np.zeros(n);T=np.arange(n)/R
def add(t,s):
    i=int(t*R);e=min(n,i+len(s));a[i:e]+=s[:max(0,e-i)]
a+=.045*np.sin(2*np.pi*55*T)*(.6+.4*np.sin(2*np.pi*.22*T))+.025*np.sin(2*np.pi*58.3*T)
t=.9
while t<c['dur']-3:
    x=np.arange(int(.25*R))/R
    for d,k in((0,.4),(.17,.25)):add(t+d,k*np.sin(2*np.pi*52*x)*np.exp(-22*x))
    t+=.82
x=np.arange(int(1.1*R))/R;N=lambda:g.standard_normal(len(x))
for t,k in c['ev']:
    if k=='slam':add(t,.6*np.sin(2*np.pi*(48*x+1.5*(1-np.exp(-x*20))))*np.exp(-5*x)+.25*N()*np.exp(-30*x))
    elif k in('tick','tickhi'):add(t,.22*np.sin(2*np.pi*(1750 if k=='tickhi' else 1150)*x)*np.exp(-60*x))
    elif k=='creak':
        y=x[:int(.5*R)];f=170+240*y+30*np.sin(2*np.pi*9*y);p=2*np.pi*np.cumsum(f)/R;add(t,.16*np.sign(np.sin(p))*np.sin(2*np.pi*31*y)**2*np.minimum(1,y*20)*np.exp(-2*y))
    elif k=='ding':add(t,.2*(np.sin(2*np.pi*880*x)+.5*np.sin(2*np.pi*1320*x))*np.exp(-6*x))
    elif k=='scare':
        y=x[:int(.55*R)];s=sum(np.sin(2*np.pi*(f*y+f*.35*y*y)) for f in(415,587,622,880))/4;add(t,(.7*s+.35*g.standard_normal(len(y))*np.exp(-7*y))*np.minimum(1,y*25)*np.exp(-3.4*y)+.5*np.sin(2*np.pi*46*y)*np.exp(-6*y))
    elif k=='step':add(t,.25*N()*np.exp(-55*x)+.35*np.sin(2*np.pi*80*x)*np.exp(-25*x))
    elif k=='end':add(t,.3*np.sin(2*np.pi*(40*x+2*(1-np.exp(-x*10))))*np.exp(-3*x))
a=np.tanh(a*1.2)*.82;w=wave.open(v+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
