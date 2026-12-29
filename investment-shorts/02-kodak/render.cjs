// node render.cjs <out folder> [sec,sec,...]   冇秒數就出全片
const fs=require('fs'),path=require('path'),http=require('http');
const {chromium}=require('playwright');
(async()=>{const [,,out,mode]=process.argv;fs.mkdirSync(out,{recursive:true});
const mt={'.html':'text/html','.js':'text/javascript','.css':'text/css'};
const sv=http.createServer((q,s)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0);
const url='http://127.0.0.1:'+sv.address().port+'/index.html';let fr=mode?mode.split(',').map(Number):null,q=0;
const work=async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const g=await b.newPage({viewport:{width:1080,height:1920}});g.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await g.goto(url);await g.waitForFunction('window.READY',null,{timeout:60000});
// 先行一次，等中文字款載齊
const D=await g.evaluate(async()=>{for(let t=0;t<DUR;t+=1)render(t);await document.fonts.ready;return DUR});await g.waitForTimeout(500);
if(!fr)fr=[...Array(Math.ceil(D*30)).keys()].map(i=>i/30);
while(q<fr.length){const i=q++;const f=path.join(out,String(i).padStart(5,'0')+'.jpg');if(!mode&&fs.existsSync(f))continue;await g.evaluate(x=>render(x),fr[i]);await g.screenshot({path:f,type:'jpeg',quality:93});if(!mode&&i%200==0)console.log(i,'/',fr.length)}await b.close()};
await Promise.all([...Array(mode?2:4)].map(work));console.log('frames',fr.length);sv.close()})()
