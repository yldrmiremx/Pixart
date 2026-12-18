import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=s=>document.querySelector(s)
function hasWebGL(){try{const c=document.createElement('canvas');return !!(c.getContext('webgl2')||c.getContext('webgl'))}catch{return false}}
function noWebGL(){document.body.classList.add('nogl');$('#nogl').hidden=false;for(const e of document.querySelectorAll('aside button,aside input'))e.disabled=true}
if(!hasWebGL())noWebGL()
else{try{start()}catch(e){console.warn('Pixart: WebGL başlatılamadı.',e);noWebGL()}}
function start(){
const stage=$('main'),r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
stage.prepend(r.domElement);r.setPixelRatio(Math.min(1.7,devicePixelRatio))
let scene=new T.Scene(),cam=new T.OrthographicCamera(-3,3,3,-3,.01,100),ctrl=new OrbitControls(cam,r.domElement)
ctrl.enablePan=false;ctrl.minZoom=.65;ctrl.maxZoom=3;ctrl.minPolarAngle=1;ctrl.maxPolarAngle=2
scene.add(new T.HemisphereLight(0xfff3e8,0xffdbcd,1.17))
function sun(col,k,x,y,z){let l=new T.DirectionalLight(col,k);l.position.set(x,y,z);scene.add(l)}
sun(0xffebd8,2.1,-4,6,5);sun(0xffe6c6,3,2,4,-4);sun(0xe4efff,.74,4,0,3)
const raw=Uint8Array.from(atob($('#glb').textContent.trim()),c=>c.charCodeAt(0))
let blink=1,root,find=n=>root.getObjectByName(n),focus=false,spin=false
function render(){r.render(scene,cam)}
function resize(){let w=stage.clientWidth,h=stage.clientHeight,a=w/h,b=focus?1.75:2.91;b=Math.max(b,1.32/a);cam.left=-a*b;cam.right=a*b;cam.top=b;cam.bottom=-b;cam.updateProjectionMatrix();r.setSize(w,h);render()}
function view(){let y=focus?3.6:2.45;cam.zoom=1;ctrl.target.set(0,y,0);cam.position.set(2.15,y+1.04,10);ctrl.update();resize()}
new ResizeObserver(resize).observe(stage);ctrl.addEventListener('change',render)
const parameters=[
['size','Baş boyutu',85,114,94],['JawWidth','Çene genişliği',-75,75,0],['NoseDepth','Burun derinliği',-65,65,0],['Cheeks','Yanak dolgunluğu',-75,75,0],['eyes','Göz açıklığı',0,120,81],['brows','Kaş yüksekliği',-50,60,0],['clay','Kil dokusu',0,100,52]]
let cfg={hat:false,beard:true,...Object.fromEntries(parameters.map(([k,a,b,c,d])=>[k,d]))},defaults={...cfg}
function update(){
 if(!root)return
 let h=find('Head'),s=cfg.size/100;h.scale.set(.918*s,s,s);find("Beanie").scale.setScalar(1);h.position.y=2.6+1.05*s
 find('Hair').visible=!cfg.hat;find('Beanie').visible=cfg.hat;find('Beard').visible=cfg.beard
 for(let n of ['hat','beard'])$('#'+n).setAttribute('aria-pressed',cfg[n])
 for(let i of [1,-1]){
 find('Eye'+i).scale.y=Math.max(.055,cfg.eyes/100*blink);find('Brow'+i).position.y=cfg.brows*.0015
 }
 for(let f of [find('Face'),...find('BeardParts').children,...find('HeadParts').children]) if(f.morphTargetDictionary)
 for(let [k,i] of Object.entries(f.morphTargetDictionary)) f.morphTargetInfluences[i]=cfg[k]/100
 root.traverse(o=>{if(o.isMesh&&o.material.bumpMap)o.material.bumpScale=cfg.clay*.00092})
 for(let [k] of parameters){$('#'+k).value=cfg[k];$('#v'+k).textContent=cfg[k]}
 render()
}
for(let [k,label,a,b,d] of parameters){
 let l=document.createElement('label')
 l.innerHTML='<span>'+label+'</span><output id="v'+k+'">'+d+'</output><input type=range id="'+k+'" min="'+a+'" max="'+b+'" value="'+d+'">'
 $('#sliders').append(l);l.lastChild.oninput=e=>{cfg[k]=+e.target.value;update()}
}
for(let n of ['hat','beard'])$('#'+n).onclick=()=>{cfg[n]=!cfg[n];update()}
$('#face').onclick=()=>{focus=!focus;stage.classList.toggle("closeup",focus);$('#face').textContent=focus?'Tam boy':'Yüzü incele';view()}
$('#reset').onclick=()=>{if(playing)$("#play").click();cfg={...defaults};focus=false;stage.classList.remove('closeup');$('#face').textContent='Yüzü incele';view();update()}
$('#save').onclick=()=>{const a=document.createElement('a');a.download='pixart.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(cfg,null,2)]));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
$('#load').onchange=async e=>{try{const p=JSON.parse(await e.target.files[0].text());for(let [k,_,a,b] of parameters)if(!Number.isInteger(p[k])||p[k]<a||p[k]>b)throw Error();if(typeof p.hat!=='boolean'||typeof p.beard!=='boolean')throw Error();for(let k in cfg)cfg[k]=p[k];update()}catch{alert('Geçerli bir Pixart profili seçin.')}e.target.value=''}
new GLTFLoader().parse(raw.buffer,'',g=>{
 root=g.scene;scene.add(root)
 const buf=new Uint8Array(256*256);let seed=3;for(let i=0;i<buf.length;i++){seed=seed*16807%2147483647;buf[i]=(seed%128)+64+45*Math.sin(i*.22+Math.sin((i>>8)*.16)*3)}
 let tex=new T.DataTexture(buf,256,256,T.RedFormat);tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.magFilter=T.LinearFilter;tex.minFilter=T.LinearMipmapLinearFilter;tex.generateMipmaps=true;tex.needsUpdate=true
 root.traverse(o=>{if(!o.isMesh)return
 let m=o.material;m.side=T.DoubleSide
 if(!['Iris','Ivory','Light','Ink'].includes(m.name)){
 let pos=o.geometry.attributes.position,uv=[]
 for(let i=0;i<pos.count;i++)uv.push(pos.getX(i)*1.8+pos.getZ(i)*.83,pos.getY(i)*1.8+pos.getZ(i)*.4)
 o.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2));m.bumpMap=tex
 m.onBeforeCompile=shader=>{
 shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 vec2 clayUV=vBumpMapUv;
 float grain=texture2D(bumpMap,clayUV*.52).r-.5;
 float ridges=sin(clayUV.y*220.+sin(clayUV.x*25.)*4.+sin(clayUV.x*6.)*7.);
 diffuseColor.rgb *= 1.+(grain*3.9+ridges*.68)*bumpScale;
 `)
 }
 }
 })
 if(window.pixartProfile)Object.assign(cfg,window.pixartProfile)
 view();update();$('body').classList.add('ready')
},console.error)
let playing=false,frame=0,last=0
function animate(t){
 if(!playing||!root)return
 frame=requestAnimationFrame(animate)
 if(t-last<42)return
 last=t;const v=(t%4100)/4100
 blink=Math.min(1,Math.abs(v-.54)*40)
 find('Head').rotation.set(.019*Math.sin(t*.002),.105*Math.sin(t*.0011),.044*Math.sin(t*.0017))
 for(let i of [1,-1])find('Eye'+i).scale.y=Math.max(.055,cfg.eyes/100*blink)
 render()
}
$('#play').onclick=()=>{playing=!playing;$('#play').setAttribute('aria-pressed',playing);cancelAnimationFrame(frame);blink=1;find('Head').rotation.set(0,0,0);update();if(playing)frame=requestAnimationFrame(animate)}
}
