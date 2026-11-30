// Frame-exact local renderer. Only serves this example and its installed Three.js build.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawn} from 'node:child_process';
import puppeteer from 'puppeteer-core';
const root=path.dirname(fileURLToPath(import.meta.url));
const threeDir=path.dirname(fileURLToPath(import.meta.resolve('three')));
const args=Object.fromEntries(process.argv.slice(2).map(x=>{const [k,v]=x.replace(/^--/,'').split('=');return[k,v??true];}));
const fps=30,output=path.join(root,'out');fs.mkdirSync(output,{recursive:true});
const chrome=process.env.CHROME_PATH||[
 '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
 '/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser',
 process.env.PROGRAMFILES&&path.join(process.env.PROGRAMFILES,'Google/Chrome/Application/chrome.exe'),
].filter(Boolean).find(p=>fs.existsSync(p));
if(!chrome)throw new Error('Set CHROME_PATH to your installed Chrome or Chromium executable.');
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const server=http.createServer((req,res)=>{
 const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
 const vendor=name.startsWith('/vendor/');const base=vendor?threeDir:root;
 const rel=vendor?name.slice('/vendor/'.length):name==='/'?'index.html':name.slice(1);
 const file=path.resolve(base,rel);
 if(!file.startsWith(base+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);res.end();return;}
 res.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).pipe(res);
});
let browser,encoder;
try{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));browser=await puppeteer.launch({executablePath:chrome,headless:true});
 const page=await browser.newPage();await page.setViewport({width:1080,height:1920,deviceScaleFactor:1});
 const failures=[];page.on('pageerror',e=>failures.push(e.message));
 await page.goto(`http://127.0.0.1:${server.address().port}/`,{waitUntil:'networkidle0'});await page.waitForFunction('window.ready === true');
 if(failures.length)throw new Error(failures.join('\n'));
 async function frame(t,format='jpeg'){return Buffer.from(await page.evaluate((time,fmt)=>{window.renderAt(time);return document.getElementById('stage').toDataURL(`image/${fmt}`,0.94).split(',')[1];},t,format),'base64');}
 if(args.still!==undefined){const file=path.join(output,'still.png');fs.writeFileSync(file,await frame(Number(args.still),'png'));console.log(file);}
 else{
  const total=await page.evaluate('window.total'),count=Math.round(total*fps),temp=path.join(output,'video.partial.mp4'),final=path.join(output,'video.mp4');
  encoder=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-an','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',temp],{stdio:['pipe','inherit','inherit']});
  const done=new Promise((resolve,reject)=>{encoder.once('error',reject);encoder.once('close',code=>code===0?resolve():reject(new Error(`FFmpeg exited ${code}`)));});
  for(let i=0;i<count;i++){if(!encoder.stdin.write(await frame(i/fps)))await new Promise(r=>encoder.stdin.once('drain',r));}
  encoder.stdin.end();await done;fs.renameSync(temp,final);console.log(`${final}: ${count} frames, ${total}s, silent example`);
 }
}finally{if(encoder&&encoder.exitCode===null)encoder.kill();if(browser)await browser.close();server.closeAllConnections();await new Promise(r=>server.close(r));}
