import numpy as np,wave
sr=44100;L=13.3;t=np.arange(int(L*sr))/sr;a=np.zeros_like(t);R=np.random.default_rng(18).normal(size=len(t))
def add(k,d,f):
    i=int(k*sr);n=min(int(d*sr),len(t)-i);u=np.arange(n)/sr;a[i:i+n]+=f(u)
S=np.sin;P=2*np.pi
CH,OK,DB,STOP,REV=1.7,6.7,9.1,10.6,11.0
box=lambda f,v=.2,k=5:(lambda u:v*(S(P*f*u)+.4*S(P*2.76*f*u)*np.exp(-9*u))*np.exp(-k*u))
mar=lambda f,v:(lambda u:v*(S(P*f*u)+.35*S(P*4*f*u)*np.exp(-20*u))*np.exp(-9*u))
# marimba 3/4 agak aneh + bas, mulai 0 detik
N=[294,440,415,294,440,466,277,440,415,277,392,440];B=[73.4,69.3,65.4,69.3];k=0;j=0
while k<STOP-.02:
    add(k,.5,mar(N[j%12]*(2 if (j//12)%2 and j%3==2 else 1),.26))
    if j%3==0:add(k,.6,mar(B[(j//6)%4]*2,.42))
    else:add(k,.05,lambda u:.08*R[:len(u)]*np.exp(-80*u))
    k+=.2;j+=1
add(0,.6,lambda u:.35*S(P*(90*u+30*(1-np.exp(-6*u))))*np.exp(-5*u))
for i in range(5):add(CH+i,.3,box(880 if i<4 else 1319,.36,12))
add(OK-.03,.1,lambda u:.3*R[:len(u)]*np.exp(-50*u))
for q,f in enumerate([784,988,1319]):add(OK+q*.5,.8,box(f,.36,4));add(OK+q*.5+.07,.6,box(f*1.5,.2,5))
add(DB,.7,lambda u:.25*S(P*(220*u-70*u*u+6*S(P*6*u)/6))*np.exp(-2.4*u))
a[t>=STOP]=0
add(REV,.4,lambda u:.5*S(P*90*u)*np.exp(-10*u)+.3*R[:len(u)]*np.exp(-40*u))
for q,f in enumerate((587,740,880,1175)):add(REV+.05+q*.1,1.0,box(f,.32,4))
for q in range(4):add(REV+.77+q*.42,.2,box(660 if q%2 else 520,.28,12))
for f in (587,740,880):add(REV+.6,1.5,box(f,.18,2.2))
w=wave.open('/tmp/ca18.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a*1.1)*28000).astype('<i2').tobytes());w.close()
