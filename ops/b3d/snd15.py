import numpy as np,wave
sr=44100;L=13.6;t=np.arange(int(L*sr))/sr;a=np.zeros_like(t);R=np.random.default_rng(15).normal(size=len(t))
def add(k,d,f):
    i=int(k*sr);n=min(int(d*sr),len(t)-i);u=np.arange(n)/sr;a[i:i+n]+=f(u)
S=np.sin;P=2*np.pi
HK,R1E,R2S,R2E,STOP,REV=2.0,5.0,6.2,10.2,11.3,11.6
box=lambda f,v=.2,k=5:(lambda u:v*(S(P*f*u)+.4*S(P*2.76*f*u)*np.exp(-9*u))*np.exp(-k*u))
on=lambda k:not((HK<=k<R1E) or (R2S<=k<R2E))
N=[659,784,988,784,622,784,932,784];k=0;j=0
while k<STOP:
    if on(k):add(k,1,box(N[j%8],.13))
    else:add(k,1,box(N[j%8]/2,.07,7))
    if j%4==0:add(k,1.2,lambda u,f=[165,156][(j//4)%2]:.2*(S(P*f*u)+.5*S(P*2*f*u))*np.exp(-2.4*u))
    k+=.25;j+=1
# flicker clicks + teeth chatter at hook
for q in range(8):add(q/7,.03,lambda u:.25*R[:len(u)]*np.exp(-90*u))
for q in range(int(1.9/.07)):add(.05+q*.07,.03,lambda u:.08*S(P*1900*u)*np.exp(-120*u))
add(0,.6,lambda u:.35*S(P*(90*u+30*(1-np.exp(-6*u))))*np.exp(-5*u))
# heartbeat + footsteps while lights off; switch thunk at each change
for s0,e0,stp in((HK,R1E,.62),(R2S,R2E,.48)):
    add(s0,.25,lambda u:.5*S(P*60*u)*np.exp(-14*u))
    b=s0+.1
    while b<e0-.05:
        add(b,.15,lambda u:.45*S(P*(55*u))*np.exp(-20*u));add(b+.18,.15,lambda u:.3*S(P*(50*u))*np.exp(-22*u));b+=.75
    b=s0+.3
    while b<e0-.1:add(b,.12,lambda u:.22*R[:len(u)]*np.exp(-45*u)+.2*S(P*90*u)*np.exp(-30*u));b+=stp
    for q in range(int(e0-s0)):add(e0-1-q,.2,box(1047,.25,14))
for k0 in(R1E,R2E):
    add(k0,.25,lambda u:.5*S(P*60*u)*np.exp(-14*u))
    for q,f in enumerate([784,988,1319]):add(k0+.05+q*.08,.8,box(f,.3,4))
add(STOP-.05,.3,lambda u:.3*S(P*(300*u-150*u*u))*np.exp(-8*u))
a[(t>=STOP)&(t<REV)]=0
add(REV,.5,lambda u:.6*R[:len(u)]*np.exp(-22*u)+.5*S(P*75*u)*np.exp(-8*u))
def br(f,v=.2):return lambda u:v*sum(S(P*f*h*u)/h for h in range(1,7))*np.minimum(1,u*60)*np.exp(-3.2*u)
for k,fs in((.0,(262,330,392)),(.22,(262,330,392)),(.44,(311,392,466)),(.75,(196,247,294))):
    for f in fs:add(REV+k,.55,br(f,.12))
add(REV+.1,.3,lambda u:.35*S(P*(240*u+700*u*u))*np.exp(-12*u))
add(REV+.35,.25,lambda u:.4*R[:len(u)]*np.exp(-30*u)*S(P*900*u))  # crunch
for k,f in((1.2,523),(1.35,523),(1.5,659),(1.75,784)):add(REV+k,.35,box(f,.3,6))
a[t>L-.05]*=np.linspace(1,0,(t>L-.05).sum())
w=wave.open('/tmp/ca15s.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a*1.1)*28000).astype('<i2').tobytes());w.close()
