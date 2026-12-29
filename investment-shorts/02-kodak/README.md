# 整呢條片
1. `bash setup.sh`：裝 three.js 同字款
2. `python data.py`：睇最新股價；有變就改 `data.js` 同 `lines.js`
3. `python retime.py 旁白.mp3 1.15`：畫面自動跟旁白時間（會改 `lines.js`）
4. `python music.py`
5. `node render.cjs frames`（要有 playwright；Windows 用自己嘅 Chrome 就改 `launch` 嗰行）
6. `ffmpeg -framerate 30 -i frames/%05d.jpg -i voice.wav -i music.wav -filter_complex "[1:a][2:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89:level=false[a]" -map 0:v -map "[a]" -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart kodak.mp4`
