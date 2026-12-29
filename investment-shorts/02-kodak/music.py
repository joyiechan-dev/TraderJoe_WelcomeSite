# 程式生成配樂同音效 -> music.wav（音效位置跟 lines.js）
import numpy as np, wave, json, re
L=json.loads(re.sub(r',\s*\]\s*$',']',re.search(r'LINES=(\[.*\]);',open('lines.js',encoding='utf-8').read(),re.S).group(1)))
dur=L[-1][1]+.8; sr=44100; N=int(sr*dur); a=np.zeros(N); rng=np.random.default_rng(7)
def add(t,x,g):
    i=int(t*sr)
    if 0<=i<N: n=min(len(x),N-i); a[i:i+n]+=x[:n]*g
tt=lambda d:np.arange(int(sr*d))/sr
def pluck(f,d=.6): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t)*np.exp(-14*t))*np.exp(-6*t)
def bass(f,d=.5): t=tt(d); return np.tanh(1.6*np.sin(2*np.pi*f*t))*np.exp(-4*t)
hat=rng.normal(size=int(sr*.04))*np.exp(-tt(.04)[:int(sr*.04)]*120); kick=np.sin(2*np.pi*(45*tt(.25)+4*(1-np.exp(-30*tt(.25)))))*np.exp(-14*tt(.25))
b=60/104; ch=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)]; m=lambda n:440*2**((n-69)/12); k=0; t=0.
while t<dur:
    c=ch[(k//4)%4]; add(t,bass(m(c[0]-24)),.45 if k%2==0 else .22); add(t+b/2,hat,.09)
    if k%2==0: add(t,kick,.5)
    for j,p in enumerate((0,2,1,2)): add(t+j*b/4,pluck(m(c[p]+12)),.2 if (j+k)%3 else .28)
    t+=b;k+=1
bed=a/np.abs(a).max()*.11; a=np.zeros(N)
x=tt(.14); whoosh=np.sin(2*np.pi*(380*x+2400*x*x))*np.exp(-26*x)
for q in L: add(q[0],whoosh,.15)
bang=rng.normal(size=int(sr*.12))*np.exp(-np.arange(int(sr*.12))/sr*45); add((L[16][0]+L[16][1])/2,bang,.16)
y=bed+a; y[-sr:]*=np.linspace(1,0,sr)
w=wave.open('music.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); print('music',round(dur,1))
