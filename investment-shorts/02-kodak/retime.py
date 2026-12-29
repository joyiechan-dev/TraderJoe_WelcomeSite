# python retime.py 旁白.mp3 [加速倍數=1.15]  -> voice.wav，並按旁白停頓改 lines.js
# 做法：揾出有聲嘅時間，再按每句字數分配；分句位會貼近最近嘅停頓。出完請睇一次字幕對唔對。
import sys,re,json,subprocess
src=sys.argv[1]; sp=float(sys.argv[2]) if len(sys.argv)>2 else 1.15
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'atempo={sp},aresample=44100,loudnorm=I=-15:TP=-1.5,aresample=44100','-ac','1','voice.wav'],check=True)
err=subprocess.run(['ffmpeg','-hide_banner','-i','voice.wav','-af','silencedetect=noise=-35dB:d=0.14','-f','null','-'],capture_output=True,text=True).stderr
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice.wav'],capture_output=True,text=True).stdout)
ss=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',err)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',err)]
if len(se)<len(ss): se.append(dur)
sil=[(max(0,a),b) for a,b in zip(ss,se)]
talk=[];p=0.
for a,b in sil:
    if a>p: talk.append((p,a))
    p=b
if p<dur: talk.append((p,dur))
raw=open('lines.js',encoding='utf-8').read(); L=json.loads(re.search(r'LINES=(\[.*\]);',raw,re.S).group(1))
say=re.search(r'"say":\s*"([^"]+)"',open('data.js',encoding='utf-8').read())
n=[len(re.sub(r'[|，、。？！ ]','',say.group(1) if say and q[2]=='__CHART__' else q[2])) for q in L]
tot=sum(b-a for a,b in talk)
def pos(f):
    r=f*tot
    for a,b in talk:
        if r<=b-a: return a+r
        r-=b-a
    return talk[-1][1]
gaps=[g for g in sil if g[0]>talk[0][0] and g[1]<talk[-1][1]]; cuts=[]; c=0; last=0
for k in n[:-1]:
    c+=k; x=pos(c/sum(n)); near=[g for g in gaps if g[0]>last+.5 and abs((g[0]+g[1])/2-x)<1.3]
    g=max(near,key=lambda g:(g[1]-g[0])-.25*abs((g[0]+g[1])/2-x)) if near else (x,x+.05); cuts.append(g); last=g[1]
st=[talk[0][0]]+[g[1] for g in cuts]; en=[g[0] for g in cuts]+[talk[-1][1]]
for q,a,b in zip(L,st,en): q[0],q[1]=round(a,2),round(b,2)
L[0][0]=0.0
open('lines.js','w',encoding='utf-8').write('window.LINES=[\n'+',\n'.join(json.dumps(q,ensure_ascii=False) for q in L)+'\n];\n')
for q in L: print(q)
