# 更新股價（要連到 Yahoo）-> data.js
import json,urllib.request,datetime as dt,sys
u='https://query1.finance.yahoo.com/v8/finance/chart/KODK?range=2y&interval=1d'
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})))['chart']['result'][0]
c=[(dt.datetime.fromtimestamp(t,dt.timezone.utc).date(),x) for t,x in zip(d['timestamp'],d['indicators']['quote'][0]['close']) if x]
wk={}
for a,x in c: wk[a-dt.timedelta(days=a.weekday())]=(a,x)
w=[wk[k] for k in sorted(wk)]; o=[[str(a),round(x,2),round(sum(v for _,v in w[i-29:i+1])/30,2)] for i,(a,x) in enumerate(w) if i>=29]
o=[r for r in o if r[0]>='2026-01-01']; json.dump(o,open('/dev/stdout','w')); print()
print([(str(a),round(x,2)) for a,x in c[-20:]]); open('data.raw.json','w').write(json.dumps(o))
# 跟住人手改 data.js：D＝上面嘅週線，CH＝標題同讀白（睇完圖先寫）
