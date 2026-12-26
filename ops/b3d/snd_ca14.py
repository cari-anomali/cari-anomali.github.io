import numpy as np,wave
sr=44100;L=12.0;t=np.arange(int(L*sr))/sr;a=np.zeros_like(t);R=np.random.default_rng(9).normal(size=len(t))
def add(k,d,f):
    i=int(k*sr);n=min(int(d*sr),len(t)-i);u=np.arange(n)/sr;a[i:i+n]+=f(u)
S=np.sin;P=2*np.pi
CH,OP,OK,DB,STOP,REV=2,5.6,6,7.7,9.6,10.0
box=lambda f,v=.2,k=5:(lambda u:v*(S(P*f*u)+.4*S(P*2.76*f*u)*np.exp(-9*u))*np.exp(-k*u))
# 音樂盒小調＋低音，0 秒就有
N=[659,784,988,784,622,784,932,784];k=0;j=0
while k<STOP:
    add(k,1,box(N[j%8],.13));
    if j%4==0:add(k,1.2,lambda u,f=[165,156][(j//4)%2]:.2*(S(P*f*u)+.5*S(P*2*f*u))*np.exp(-2.4*u))
    k+=.25 if not OP-2.4<k<OP else .2;j+=1
# 發抖（牙齒打顫）
for q in range(int(1.7/.07)):add(.05+q*.07,.03,lambda u:.10*S(P*1900*u)*np.exp(-120*u))
for q in range(int((STOP-DB)/.055)):add(DB+q*.055,.03,lambda u:.13*S(P*2100*u)*np.exp(-120*u))
add(0,.6,lambda u:.35*S(P*(90*u+30*(1-np.exp(-6*u))))*np.exp(-5*u))
add(CH,.25,lambda u:.25*S(P*(400*u+1500*u*u))*np.exp(-12*u))
for i in range(3):add(CH+i*1.2,.3,box(880 if i<2 else 1319,.4,12))
add(OP,.5,lambda u:.22*S(P*(180*u+30*S(P*7*u)/7+200*u*u))*np.exp(-2*u)*(1+.5*S(P*34*u)))
for q,f in enumerate([784,988,1319]):add(OK+q*.08,.8,box(f,.3,4))
add(DB,.7,lambda u:.35*S(P*(150*u-40*u*u))*np.exp(-4*u))
for q in range(8):b=DB+.1+q*.2;add(b,.18,lambda u:.35*S(P*(70*u+6*(1-np.exp(-30*u))))*np.exp(-18*u))
a[t>=STOP]=0
# 房東登場：門甩開＋滑稽銅管
add(REV,.5,lambda u:.6*R[:len(u)]*np.exp(-22*u)+.5*S(P*75*u)*np.exp(-8*u))
def br(f,v=.2):return lambda u:v*sum(S(P*f*h*u)/h for h in range(1,7))*np.minimum(1,u*60)*np.exp(-3.2*u)
for k,fs in((.0,(262,330,392)),(.22,(262,330,392)),(.44,(311,392,466)),(.75,(196,247,294))):
    for f in fs:add(REV+k,.55,br(f,.12))
for q in range(3):add(REV+.37*(q+1)+.05,.2,lambda u:.35*S(P*(240*u+700*u*u))*np.exp(-12*u))   # pocong 跳
for k,f in((1.35,523),(1.5,523),(1.65,659),(1.95,784)):add(REV+k,.4,box(f,.3,6))
w=wave.open('/tmp/ca14s.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a*1.1)*28000).astype('<i2').tobytes());w.close()
