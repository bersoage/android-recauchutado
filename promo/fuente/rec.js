// uso: node rec.js <lang es|en> <v 0|1> <salida.mp4> <audio.wav>
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const [lang, v, out, audio] = process.argv.slice(2);
const W = v==='1'?1080:1920, H = v==='1'?1920:1080, FPS=30, TOTAL=53;
(async()=>{
  const ff = spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-vcodec','mjpeg','-i','-','-i',audio,
    '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r',String(FPS),'-c:a','aac','-b:a','192k','-t',String(TOTAL),'-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:W,height:H}});
  await p.goto('file://'+require('path').resolve(__dirname,'..','flarebelt-promo.html')+`?lang=${lang}&v=${v}&rec=1&play=0`);
  await p.waitForTimeout(800);
  const N = TOTAL*FPS;
  for (let i=0;i<N;i++){
    await p.evaluate(t=>{seek(t);render(t)}, i/FPS);
    const buf = await p.screenshot({type:'jpeg',quality:94});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%150===0) console.log(out, i+'/'+N);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('listo',out);
})();
