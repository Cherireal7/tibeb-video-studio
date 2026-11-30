import * as THREE from '/vendor/three.module.js';
const brief=await(await fetch('brief.json')).json();
const canvas=document.getElementById('stage'),ctx=canvas.getContext('2d');
const W=1080,H=1920;window.total=12;
const clamp=v=>Math.max(0,Math.min(1,v)),ease=v=>1-(1-clamp(v))**3;
const renderer=new THREE.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});
renderer.setSize(1080,1000);renderer.setClearColor(0,0);renderer.shadowMap.enabled=true;
renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;
const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(35,1.08,.1,100);
scene.add(new THREE.HemisphereLight(0xffffff,0x625175,1.4));
const sun=new THREE.DirectionalLight(0xfff1de,3);sun.position.set(-4,8,5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);scene.add(sun);
const accent=new THREE.MeshStandardMaterial({color:brief.accent,roughness:.35});
const cream=new THREE.MeshStandardMaterial({color:brief.paper,roughness:.7});
const dark=new THREE.MeshStandardMaterial({color:brief.ink,roughness:.5});
const city=new THREE.Group();scene.add(city);
function box(x,y,z,w,h,d,material){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),material);m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;city.add(m);return m;}
box(0,-.1,0,6,.2,4,cream);box(0,.015,0,6,.03,.5,dark);
const buildings=[];
for(let i=0;i<6;i++){const x=(i%3-1)*1.7,z=i<3?-1:1,h=.65+(i%3)*.45;const m=box(x,h/2,z,1.1,h,.9,i===4?accent:cream);const roof=box(x,h+.08,z,1.2,.12,1,accent);buildings.push({m,roof,h});}
const pin=new THREE.Mesh(new THREE.SphereGeometry(.18,24,16),accent);pin.position.set(0,2,1);city.add(pin);
const floor=new THREE.Mesh(new THREE.PlaneGeometry(60,60),new THREE.ShadowMaterial({opacity:.16}));floor.rotation.x=-Math.PI/2;floor.position.y=-.22;floor.receiveShadow=true;scene.add(floor);
function text(s,x,y,size=70,color=brief.ink){ctx.fillStyle=color;ctx.font=`800 ${size}px system-ui,sans-serif`;ctx.textAlign='center';ctx.textBaseline='middle';while(ctx.measureText(String(s)).width>880){size-=2;ctx.font=`800 ${size}px system-ui,sans-serif`;}ctx.fillText(String(s),x,y);}
function line(x,y,X,Y){ctx.strokeStyle=brief.accent;ctx.lineWidth=8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.stroke();}
function renderAt(t){t=Math.max(0,Math.min(window.total,t));ctx.fillStyle=brief.paper;ctx.fillRect(0,0,W,H);
 if(t<4){
  text('Can customers find you?',540,300,85);
  const p=ease(t/4);camera.position.set(4-p*2,4+p,7.8);camera.lookAt(0,.5,0);
  buildings.forEach(({m,roof,h},i)=>{const s=.05+.95*ease((t-i*.08)/.55);m.scale.y=s;m.position.y=h*s/2;roof.position.y=h*s+.08;});pin.position.y=2+Math.sin(t*2)*.06;
  renderer.render(scene,camera);ctx.drawImage(renderer.domElement,0,440,1080,1000);
  text(brief.brand,540,1450,70,brief.accent);text('Illustrated business location',540,1550,32);
 }else if(t<9){
  const u=t-4,enquiries=brief.visitors*brief.enquiryRate,customers=enquiries*brief.closeRate;
  text('What could it bring?',540,300,86);
  text(brief.visitors,260,650,150,brief.accent);text('visitors',260,780,42);line(420,650,610,650);
  text(`${brief.enquiryRate*100}%`,520,550,42);
  if(u>.8){text(enquiries,820,650,150,brief.accent);text('enquiries',820,780,42);}
  if(u>1.8){line(820,870,540,1030);text(`${brief.closeRate*100}%`,800,1000,42);text(customers,540,1160,190,brief.accent);text('paying customers',540,1340,48);}
  text('Illustrative assumptions, not a forecast',540,1530,32);
 }else{
  ctx.fillStyle=brief.ink;ctx.fillRect(0,0,W,H);text(brief.brand,540,600,110,brief.paper);text(brief.offer,540,900,65,brief.paper);text(brief.website,540,1100,70,'#cfb8ee');text(brief.credit,540,1550,35,brief.paper);
 }
}
window.renderAt=renderAt;window.ready=true;renderAt(Number(new URLSearchParams(location.search).get('t')||0));
