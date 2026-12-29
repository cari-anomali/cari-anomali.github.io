import numpy as np,wave
sr=44100;L=12.3;t=np.arange(int(L*sr))/sr;a=np.zeros_like(t);R=np.random.default_rng(17).normal(size=len(t))
def add(k,d,f):
    i=int(k*sr);n=min(int(d*sr),len(t)-i);u=np.arange(n)/sr;a[i:i+n]+=f(u)
S=np.sin;P=2*np.pi
CH,OP,OK,DB,STOP,REV=2,5.6,6.1,7.9,9.6,10.0
box=lambda f,v=.2,k=5:(lambda u:v*(S(P*f*u)+.4*S(P*2.76*f*u)*np.exp(-9*u))*np.exp(-k*u))
pz=lambda f,v:(lambda u:v*(S(P*f*u)+.5*S(P*2*f*u)+.25*S(P*3*f*u))*np.exp(-11*u))
# pizzicato mengendap-endap + bas, mulai 0 detik
N=[440,523,494,440,415,440,0,330,440,523,587,523,494,415,0,330];k=0;j=0
while k<STOP-.02:
    if N[j%16]:add(k,.5,pz(N[j%16],.24))
    if j%4==0:add(k,.5,pz([110,110,87.3,82.4][(j//4)%4],.42))
    if j%4==2:add(k,.06,lambda u:.09*R[:len(u)]*np.exp(-70*u))
    k+=.15;j+=1
add(0,.6,lambda u:.35*S(P*(90*u+30*(1-np.exp(-6*u))))*np.exp(-5*u))
for k in (.15,.55,.95,1.35,2.6,3.6,4.6):add(k,.16,lambda u:.2*S(P*(320*u+700*u*u))*np.exp(-14*u))   # lompat-lompat
add(CH,.25,lambda u:.25*S(P*(400*u+1500*u*u))*np.exp(-12*u))
for i in range(3):add(CH+i*1.2,.3,box(880 if i<2 else 1319,.4,12))
add(OP,.5,lambda u:.22*S(P*(180*u+30*S(P*7*u)/7+200*u*u))*np.exp(-2*u)*(1+.5*S(P*34*u)))
add(OK-.05,.6,lambda u:.3*(S(P*620*u)+S(P*655*u)+S(P*930*u))/2*np.exp(-6*u))
for q,f in enumerate([784,988,1319]):add(OK+.15+q*.08,.8,box(f,.3,4))
for q in range(9):add(.1+q*.19,.1,lambda u:.3*S(P*(110*u))*np.exp(-40*u)+.12*R[:len(u)]*np.exp(-90*u))  # lari
for k in (.3,1.1,3.0,4.2,8.3,9.0):add(k,.5,lambda u:.13*S(P*(620*u-260*u*u+9*S(P*7*u)/7))*np.minimum(1,u*30)*np.exp(-3*u))  # nangis
a[t>=STOP]=0
add(REV,.4,lambda u:.5*S(P*90*u)*np.exp(-10*u)+.3*R[:len(u)]*np.exp(-40*u))
for q,f in enumerate((523,659,784,1046)):add(REV+.05+q*.11,1.0,box(f,.32,4))
for f in (523,659,784):add(REV+.6,1.6,box(f,.2,2.2))
for q in range(3):add(REV+.3+q*.52,.2,lambda u:.3*S(P*(300*u+600*u*u))*np.exp(-13*u))
w=wave.open('/tmp/ca17.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a*1.1)*28000).astype('<i2').tobytes());w.close()
