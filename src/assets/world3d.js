/* Mind XAI 3D world: an isometric night diorama of the company, one building per service.
   Needs three.js r128 (global THREE). Labels are HTML links in #world-pins. */
(function(){
var stage=document.getElementById('world');
if(!stage||!window.THREE){return;}
var T=window.THREE;
var cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');stage.prepend(cv);
var R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});
R.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
var S=new T.Scene();
S.fog=new T.Fog(0x07080d,420,900);
var cam=new T.OrthographicCamera(-1,1,1,-1,-1000,2000);
S.add(new T.HemisphereLight(0xc9d6ff,0x1a1426,0.75));
var sun=new T.DirectionalLight(0xffffff,0.55);sun.position.set(-80,140,60);S.add(sun);
var rim=new T.DirectionalLight(0xe83cf5,0.35);rim.position.set(120,40,-120);S.add(rim);
var seed=11;function rnd(){seed=seed*16807%2147483647;return seed/2147483647;}
function lam(c){return new T.MeshLambertMaterial({color:c});}
function add(geo,mat,x,y,z,parent){var m=new T.Mesh(geo,mat);m.position.set(x,y,z);(parent||S).add(m);return m;}
function boxm(w,h,d,mat,x,y,z,p){return add(new T.BoxGeometry(w,h,d),mat,x,y+h/2,z,p);}

/* glow: a soft additive halo sprite, our cheap "bloom" */
var glowTex=(function(){var c=document.createElement('canvas');c.width=c.height=128;var g=c.getContext('2d');var r=g.createRadialGradient(64,64,0,64,64,64);
 r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.55)');r.addColorStop(.6,'rgba(255,255,255,.12)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128);return new T.CanvasTexture(c);})();
function glow(col,size,x,y,z,parent,op){var m=new T.Sprite(new T.SpriteMaterial({map:glowTex,color:col,transparent:true,opacity:op||.8,blending:T.AdditiveBlending,depthWrite:false}));m.scale.set(size,size,1);m.position.set(x,y,z);(parent||S).add(m);return m;}
/* soft contact shadow under a building */
var shadowTex=(function(){var c=document.createElement('canvas');c.width=c.height=128;var g=c.getContext('2d');var r=g.createRadialGradient(64,64,10,64,64,64);r.addColorStop(0,'rgba(0,0,0,.55)');r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,128,128);return new T.CanvasTexture(c);})();
function shadow(w,d,x,z){var m=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map:shadowTex,transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.set(x,.05,z);S.add(m);return m;}

/* facade texture: dark wall with a grid of windows, some lit */
function facade(cols,rows,wall,lit,dim,litShare){var c=document.createElement('canvas');c.width=256;c.height=256;var g=c.getContext('2d');
 g.fillStyle=wall;g.fillRect(0,0,256,256);var cw=256/cols,rh=256/rows;
 for(var r=0;r<rows;r++)for(var k=0;k<cols;k++){g.fillStyle=rnd()<litShare?lit:dim;g.fillRect(k*cw+cw*.18,r*rh+rh*.22,cw*.64,rh*.5);}
 var t=new T.CanvasTexture(c);t.anisotropy=4;return t;}
function building(w,h,d,x,z,tex,roofCol){var g=new T.Group();g.position.set(x,0,z);S.add(g);
 var side=new T.MeshBasicMaterial({map:tex});var roof=lam(roofCol||0x1b1d29);
 var m=new T.Mesh(new T.BoxGeometry(w,h,d),[side,side,roof,roof,side,side]);m.position.y=h/2;g.add(m);
 boxm(w+1.2,1.2,d+1.2,lam(0x2a2d3b),0,h,0,g);return g;}

/* the island */
var baseW=250,baseD=170;
boxm(baseW,8,baseD,lam(0x161826),0,-8,0);
add(new T.BoxGeometry(baseW+.4,.6,baseD+.4),new T.MeshBasicMaterial({color:0x6d4cff}),0,-.6,0);
var ground=boxm(baseW-6,.5,baseD-6,lam(0x10111a),0,-.5,0);
var edge=new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(baseW,8,baseD)),new T.LineBasicMaterial({color:0x2de2d0,transparent:true,opacity:.35}));edge.position.y=-4;S.add(edge);
/* roads: a cross of avenues with lime dashes */
var roadMat=lam(0x23262f),dash=new T.MeshBasicMaterial({color:0xb4f24a});
boxm(baseW-6,.3,12,roadMat,0,0,10);boxm(12,.3,baseD-6,roadMat,-12,0,0);
for(var i=-115;i<=115;i+=10){boxm(4,.1,.5,dash,i,.3,10);}
for(var i=-78;i<=78;i+=10){boxm(.5,.1,4,dash,-12,.3,i);}
/* trees and lamps */
var leaf=lam(0x1f6b55),trunk=lam(0x3a2c24),poleM=lam(0x59606a),bulb=new T.MeshBasicMaterial({color:0xffe3a3});
function tree(x,z){add(new T.CylinderGeometry(.4,.5,3,5),trunk,x,1.5,z);add(new T.ConeGeometry(2.6,7,7),leaf,x,6,z);}
var lampGlows=[];function lamp(x,z){add(new T.CylinderGeometry(.18,.22,7,5),poleM,x,3.5,z);add(new T.SphereGeometry(.6,8,8),bulb,x,7.2,z);lampGlows.push(glow(0xffd9a0,7,x,7.2,z,null,.55));}
for(var i=-110;i<=110;i+=22){lamp(i,2.5);lamp(i+11,17.5);}
[[-110,-70],[-96,-74],[-30,-72],[-24,-60],[100,-72],[110,-58],[-110,70],[-96,74],[30,72],[16,74],[110,72],[-104,-12],[34,-12],[94,-10],[30,-60]].forEach(function(p){tree(p[0],p[1]);});

var bodies=[];/* {obj, href, label} */

/* HQ: tall glass tower with the logo on the roof */
var hq=building(26,52,26,14,-38,facade(6,14,'#141828','#7fe9ff','#1e2438',.55),0x1b1d29);
var logoTex=new T.TextureLoader().load('assets/logo.png');
var logo=add(new T.PlaneGeometry(20,20),new T.MeshBasicMaterial({map:logoTex,transparent:true}),0,53.4,0,hq);logo.rotation.x=-Math.PI/2;
var spire=add(new T.CylinderGeometry(.3,.5,12,6),poleM,9,59,9,hq);var beacon=add(new T.SphereGeometry(1,10,10),new T.MeshBasicMaterial({color:0xe83cf5}),9,65.5,9,hq);
var beaconGlow=glow(0xe83cf5,14,9,65.5,9,hq,.9);
bodies.push({obj:hq,top:66,href:'about.html',t:'Mind XAI HQ',k:'HQ',s:'Who we are'});

/* Back-office teams: wide violet office block, warm lit floors */
var bo=building(40,30,26,-64,-40,facade(10,8,'#2a1f4a','#ffd27a','#3a2e60',.7),0x231a3d);
boxm(18,6,14,lam(0x352a5c),-6,30,0,bo);
bodies.push({obj:bo,top:38,href:'back-office.html',t:'Back-office teams',k:'Back-office',s:'From $899 / month'});

/* Websites & apps studio: low block with a big glowing screen */
var st=building(36,16,22,68,-40,facade(8,4,'#141a24','#b4f24a','#1d2532',.5),0x1b1d29);
var sc=document.createElement('canvas');sc.width=512;sc.height=256;var sg=sc.getContext('2d');
var gr=sg.createLinearGradient(0,0,512,256);gr.addColorStop(0,'#e83cf5');gr.addColorStop(.45,'#6d4cff');gr.addColorStop(.75,'#2de2d0');gr.addColorStop(1,'#b4f24a');
sg.fillStyle=gr;sg.fillRect(0,0,512,256);sg.fillStyle='rgba(7,8,13,.55)';sg.fillRect(22,22,468,212);
sg.fillStyle='#fff';sg.font='700 54px Space Grotesk, Inter, sans-serif';sg.fillText('mindxai.org',44,110);
sg.fillStyle='rgba(255,255,255,.7)';sg.fillRect(44,140,260,14);sg.fillRect(44,166,200,14);sg.fillStyle='#b4f24a';sg.fillRect(44,196,120,22);
var screen=add(new T.PlaneGeometry(30,15),new T.MeshBasicMaterial({map:new T.CanvasTexture(sc)}),0,26,0,st);
boxm(.8,8,.8,poleM,-10,16,0,st);boxm(.8,8,.8,poleM,10,16,0,st);
bodies.push({obj:st,top:34,href:'services.html#web',t:'Websites & apps',k:'Websites',s:'From $299'});

/* Business AI automation: server hall with blinking rooftop racks */
var dc=building(36,12,24,-64,46,facade(9,3,'#121722','#2de2d0','#1a2130',.45),0x1b1d29);
var blinks=[];
for(var r=0;r<3;r++)for(var k=0;k<4;k++){boxm(5,5,3.4,lam(0x2b3040),-12+k*8,12,-7+r*7,dc);var l=add(new T.BoxGeometry(5.1,.5,.2),new T.MeshBasicMaterial({color:0x2de2d0}),-12+k*8,15.2,-5.2+r*7,dc);blinks.push(l);}
bodies.push({obj:dc,top:0,below:1,href:'services.html#automation',t:'AI automation',k:'Automation',s:'Chat & WhatsApp assistants'});

/* Fleet AI yard: oval track, depot, tower, moving trucks */
var fy=new T.Group();fy.position.set(80,0,52);S.add(fy);
var RX=30,RZ=17;
var ring=[];for(var i=0;i<=120;i++){var a=i/120*Math.PI*2;ring.push(new T.Vector3(Math.cos(a)*RX,0,Math.sin(a)*RZ));}
var tpos=[];for(var i=0;i<120;i++){var p0=ring[i],p1=ring[i+1],d=new T.Vector3().subVectors(p1,p0).normalize(),n=new T.Vector3(-d.z,0,d.x).multiplyScalar(4);
 var a1=p0.clone().add(n),b1=p0.clone().sub(n),c1=p1.clone().add(n),e1=p1.clone().sub(n);tpos.push(a1.x,.35,a1.z,b1.x,.35,b1.z,c1.x,.35,c1.z,b1.x,.35,b1.z,e1.x,.35,e1.z,c1.x,.35,c1.z);}
var tg=new T.BufferGeometry();tg.setAttribute('position',new T.Float32BufferAttribute(tpos,3));tg.computeVertexNormals();
fy.add(new T.Mesh(tg,new T.MeshLambertMaterial({color:0x23262f,side:T.DoubleSide})));
var depot=boxm(16,7,8,lam(0x6d4cff),0,0,0,fy);boxm(17,.8,9,lam(0xeef1ee),0,7,0,fy);
var mast=add(new T.CylinderGeometry(.35,.7,22,6),lam(0x9aa6a0),-12,11,-2,fy);var tip=add(new T.SphereGeometry(1,10,10),new T.MeshBasicMaterial({color:0x2de2d0}),-12,22.5,-2,fy);glow(0x2de2d0,10,-12,22.5,-2,fy,.8);
var pulse=add(new T.RingGeometry(10,10.8,48),new T.MeshBasicMaterial({color:0x2de2d0,transparent:true,opacity:.35,side:T.DoubleSide}),-12,.6,-2,fy);pulse.rotation.x=-Math.PI/2;
var trucks=[],tc=[0xeef1ee,0xe83cf5,0x2de2d0];
function truck(i){var g=new T.Group();var body=lam(tc[i]);
 boxm(2.6,2.4,2.4,body,3.2,.5,0,g);boxm(6.4,2.8,2.6,lam(0xdfe5e2),-1.6,.6,0,g);boxm(9.4,.5,2,lam(0x15181c),0,.2,0,g);
 add(new T.BoxGeometry(.1,.4,.5),new T.MeshBasicMaterial({color:0xfff2cc}),4.55,1.2,.7,g);add(new T.BoxGeometry(.1,.4,.5),new T.MeshBasicMaterial({color:0xfff2cc}),4.55,1.2,-.7,g);
 var pod=boxm(.9,.5,.9,new T.MeshBasicMaterial({color:0x2de2d0}),3.1,2.9,0,g);glow(0x2de2d0,4,3.1,3.2,0,g,.7);
 fy.add(g);trucks.push({g:g,u:i/3,v:.00006+i*.000012,pod:pod});}
for(var i=0;i<3;i++)truck(i);
bodies.push({obj:fy,top:26,href:'fleet-ai.html',t:'Fleet AI · S-Node',k:'Fleet AI',s:'Live 3D demo inside'});

/* container yard between the avenues */
var cc=[0xe83cf5,0x2de2d0,0xb4f24a,0x6d4cff,0xd9b45a,0xeef1ee];
for(var r=0;r<3;r++)for(var k=0;k<4;k++){var hgt=1+Math.floor(rnd()*3);for(var s=0;s<hgt;s++){boxm(9,3.6,4,lam(cc[Math.floor(rnd()*cc.length)]),2+k*10,s*3.8,40+r*5.4);}}
boxm(1,26,1,lam(0xd9b45a),-2,0,36);boxm(1,26,1,lam(0xd9b45a),-2,0,58);boxm(1.4,1.4,24,lam(0xd9b45a),-2,25,47);boxm(1,26,1,lam(0xd9b45a),40,0,36);boxm(1,26,1,lam(0xd9b45a),40,0,58);boxm(1.4,1.4,24,lam(0xd9b45a),40,25,47);
var hook=boxm(4,2,26,lam(0xffb347),18,23,47);

/* Offline AI Lab: round glass tower, a floating holographic brain and a beam of light */
var lab=new T.Group();lab.position.set(-33,0,50);S.add(lab);
(function(){var c=document.createElement('canvas');c.width=512;c.height=256;var g=c.getContext('2d');g.fillStyle='#0d1020';g.fillRect(0,0,512,256);
 for(var r=0;r<8;r++)for(var k=0;k<24;k++){var v=rnd();g.fillStyle=v<.35?'#e83cf5':v<.7?'#2de2d0':'#1a1f35';g.globalAlpha=v<.7?.9:1;g.fillRect(k*21.3+4,r*32+8,13,16);}g.globalAlpha=1;
 var tex=new T.CanvasTexture(c);tex.wrapS=T.RepeatWrapping;
 var body=new T.Mesh(new T.CylinderGeometry(10,11.5,24,32,1,true),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide}));body.position.y=12;lab.add(body);lab.userData.tex=tex;})();
boxm(25,1.4,25,lam(0x1b1d29),0,0,0,lab);
var crown=add(new T.CylinderGeometry(11.8,11.8,1.2,40),lam(0x2a2d3b),0,24.6,0,lab);
var bands=[];[6,12,18].forEach(function(y,i){var b=add(new T.TorusGeometry(11.1-i*.25,.22,6,64),new T.MeshBasicMaterial({color:i==1?0xe83cf5:0x2de2d0}),0,y,0,lab);b.rotation.x=Math.PI/2;bands.push(b);});
var beam=add(new T.CylinderGeometry(3.5,8,34,32,1,true),new T.MeshBasicMaterial({color:0x8b5cf6,transparent:true,opacity:.14,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}),0,42,0,lab);
var holo=new T.Group();holo.position.set(0,40,0);lab.add(holo);
var brainTex=new T.TextureLoader().load('assets/offline/brain-128.png');
var brain=new T.Sprite(new T.SpriteMaterial({map:brainTex,transparent:true,depthWrite:false}));brain.scale.set(18,18,1);holo.add(brain);
glow(0xe83cf5,34,0,0,-.5,holo,.45);glow(0x2de2d0,22,0,0,-.4,holo,.35);
var hrings=[];for(var i=0;i<3;i++){var hr=add(new T.TorusGeometry(12+i*2.6,.16,6,72),new T.MeshBasicMaterial({color:[0x2de2d0,0xe83cf5,0xb4f24a][i],transparent:true,opacity:.75}),0,0,0,holo);hr.rotation.x=Math.PI/2+.35*(i-1);hr.rotation.y=i*.6;hrings.push(hr);}
var halo=add(new T.RingGeometry(14,14.6,64),new T.MeshBasicMaterial({color:0x2de2d0,transparent:true,opacity:.35,side:T.DoubleSide}),0,1.6,0,lab);halo.rotation.x=-Math.PI/2;
bodies.push({obj:lab,top:66,href:'offline-ai.html',t:'Offline AI · free Chrome app',k:'Offline AI',s:'Private AI, no internet',hot:1});

/* soft shadows under the big buildings */
shadow(40,40,14,-38);shadow(56,40,-64,-40);shadow(50,34,68,-40);shadow(50,36,-64,46);shadow(36,36,-33,50);

/* cars on the avenues, with head and tail lights */
var cars=[],carCols=[0xe83cf5,0x2de2d0,0xeef1ee,0xb4f24a,0xffd27a];
function car(axis,lane,u,v,i){var g=new T.Group();var col=carCols[i%carCols.length];
 boxm(5,1.6,2.6,lam(col),0,.3,0,g);boxm(2.8,1.2,2.3,lam(0x1a1d26),-.3,1.9,0,g);
 var hl=glow(0xfff2cc,3.2,2.7,1.1,0,g,.95),tl=glow(0xff3b5c,2.4,-2.7,1.1,0,g,.9);
 S.add(g);cars.push({g:g,axis:axis,lane:lane,u:u,v:v});}
car('x',6.5,.1,.000045,0);car('x',13.5,.55,-.00004,1);car('x',6.5,.7,.00005,2);car('z',-15.5,.3,.00004,3);car('z',-8.5,.8,-.000045,4);

/* drifting light particles over the island */
var pN=160,pPos=new Float32Array(pN*3),pCol=new Float32Array(pN*3),pal=[[.91,.24,.96],[.18,.89,.82],[.71,.95,.29],[.43,.3,1]];
for(var i=0;i<pN;i++){pPos[i*3]=(rnd()-.5)*baseW;pPos[i*3+1]=8+rnd()*70;pPos[i*3+2]=(rnd()-.5)*baseD;var c=pal[i%4];pCol[i*3]=c[0];pCol[i*3+1]=c[1];pCol[i*3+2]=c[2];}
var pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(pPos,3));pg.setAttribute('color',new T.BufferAttribute(pCol,3));
var dots=new T.Points(pg,new T.PointsMaterial({size:2.4,map:glowTex,vertexColors:true,transparent:true,opacity:.8,blending:T.AdditiveBlending,depthWrite:false,sizeAttenuation:true}));S.add(dots);

/* data links: glowing arcs from HQ to every building, with packets moving along */
var hqTop=new T.Vector3(14,50,-38);var links=[];
function link(to,col){var a=hqTop.clone(),b=to.clone(),m=a.clone().lerp(b,.5);m.y=Math.max(a.y,b.y)+26;
 var c=new T.QuadraticBezierCurve3(a,m,b);var pts=c.getPoints(40);
 S.add(new T.Line(new T.BufferGeometry().setFromPoints(pts),new T.LineBasicMaterial({color:col,transparent:true,opacity:.45})));
 var pk=[];for(var i=0;i<3;i++){var pm=add(new T.SphereGeometry(.9,8,8),new T.MeshBasicMaterial({color:col}),0,0,0);glow(col,6,0,0,0,pm,.9);pk.push({m:pm,o:i/3});}
 links.push({c:c,pk:pk});}
link(new T.Vector3(-64,32,-40),0xffd27a);link(new T.Vector3(68,18,-40),0xb4f24a);link(new T.Vector3(-64,16,46),0x2de2d0);link(new T.Vector3(80,9,52),0xe83cf5);link(new T.Vector3(-33,26,50),0x8b5cf6);

/* labels */
var pinsEl=document.getElementById('world-pins');
bodies.forEach(function(b){var a=document.createElement('a');a.className='pin';a.href=b.href;var t=document.createElement('b');t.textContent=b.t;t.className='long';var q=document.createElement('b');q.textContent=b.k;q.className='short';a.appendChild(q);a.setAttribute('aria-label',b.t+', '+b.s);var s=document.createElement('span');s.textContent=b.s;a.appendChild(t);a.appendChild(s);
 if(b.hot)a.classList.add('hot');if(b.below)a.classList.add('below');if(pinsEl)pinsEl.appendChild(a);b.el=a;b.v=new T.Vector3();});

/* hover a building to light it up, click it to open its page */
var ray=new T.Raycaster(),mouse=new T.Vector2(),hovered=null;
bodies.forEach(function(b){b.obj.traverse(function(o){o.userData.body=b;});});
function pick(e){var r=cv.getBoundingClientRect();mouse.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(mouse,cam);
 var hit=ray.intersectObjects(bodies.map(function(b){return b.obj;}),true).filter(function(h){return h.object.userData.body&&!(h.object instanceof T.Sprite);})[0];return hit?hit.object.userData.body:null;}
cv.addEventListener('mousemove',function(e){if(drag)return;var b=pick(e);if(b===hovered)return;if(hovered)hovered.el.classList.remove('lit');hovered=b;if(b)b.el.classList.add('lit');cv.style.cursor=b?'pointer':'grab';});
cv.addEventListener('mouseleave',function(){if(hovered)hovered.el.classList.remove('lit');hovered=null;});
cv.addEventListener('click',function(e){if(moved>6)return;var b=pick(e);if(b)location.href=b.href;});

/* camera: isometric orbit, drag to turn */
var yaw=Math.PI/4-.5,pitch=.9,drag=null,moved=0,zoom=1,intro=0;
cv.addEventListener('pointerdown',function(e){drag={x:e.clientX,y:e.clientY};moved=0;cv.setPointerCapture(e.pointerId);cv.style.cursor='grabbing';});
cv.addEventListener('pointermove',function(e){if(!drag)return;var dx=e.clientX-drag.x,dy=e.clientY-drag.y;moved+=Math.abs(dx)+Math.abs(dy);yaw-=dx*.006;pitch=Math.min(1.2,Math.max(.32,pitch+dy*.004));drag={x:e.clientX,y:e.clientY};});
cv.addEventListener('pointerup',function(){drag=null;cv.style.cursor='grab';});
cv.addEventListener('wheel',function(e){if(!e.ctrlKey)return;e.preventDefault();zoom=Math.min(2.2,Math.max(.8,zoom-e.deltaY*.002));size();},{passive:false});
var W=1,H=1;
function size(){W=stage.clientWidth;H=stage.clientHeight;R.setSize(W,H,false);var asp=W/H;
 var half=Math.max(150/asp,95)/zoom;if(asp<1)half=Math.max(150/asp*.92,95)/zoom;
 cam.left=-half*asp;cam.right=half*asp;cam.top=half;cam.bottom=-half;cam.updateProjectionMatrix();}
new ResizeObserver(size).observe(stage);size();
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var visible=true;new IntersectionObserver(function(es){visible=es[0].isIntersecting;}).observe(stage);
var last=performance.now();
function frame(now){requestAnimationFrame(frame);var dt=Math.min(50,now-last);last=now;if(!visible)return;
 var anim=!reduce;
 if(anim){if(!drag)yaw+=dt*.00004;
  trucks.forEach(function(t){t.u=(t.u+t.v*dt)%1;var a=t.u*Math.PI*2,b=a+.02;t.g.position.set(Math.cos(a)*RX,.4,Math.sin(a)*RZ);t.g.lookAt(Math.cos(b)*RX,.4,Math.sin(b)*RZ);t.g.rotateY(-Math.PI/2);});
  var k=(now/1800)%1;pulse.scale.setScalar(1+k*1.6);pulse.material.opacity=.4*(1-k);
  beacon.material.color.setHSL((now/6000)%1,.85,.6);
  blinks.forEach(function(l,i){l.material.color.set(Math.sin(now/300+i*1.7)>.2?0x2de2d0:0x0d3b38);});
  links.forEach(function(L){L.pk.forEach(function(p){var u=(now/3200+p.o)%1;p.m.position.copy(L.c.getPoint(u));});});
  hook.position.x=19+Math.sin(now/2600)*15;
  holo.position.y=40+Math.sin(now/900)*1.6;hrings.forEach(function(h,i){h.rotation.z+=dt*(.0006+i*.0003)*(i%2?-1:1);});
  brain.material.rotation=Math.sin(now/2400)*.12;beam.material.opacity=.11+Math.sin(now/700)*.04;
  if(lab.userData.tex)lab.userData.tex.offset.x=(now/40000)%1;
  bands.forEach(function(b,i){b.material.color.setHSL(((now/5000)+i*.18)%1,.85,.6);});
  var hk=(now/2200)%1;halo.scale.setScalar(1+hk*.9);halo.material.opacity=.4*(1-hk);
  cars.forEach(function(c){c.u=(c.u+c.v*dt+1)%1;var p=(c.u-.5)*(c.axis=='x'?baseW-14:baseD-14);
   if(c.axis=='x'){c.g.position.set(p,0,c.lane);c.g.rotation.y=c.v>0?0:Math.PI;}else{c.g.position.set(c.lane,0,p);c.g.rotation.y=c.v>0?-Math.PI/2:Math.PI/2;}});
  var pp=dots.geometry.attributes.position;for(var i=0;i<pN;i++){var y=pp.getY(i)+dt*.004;if(y>80)y=8;pp.setY(i,y);}pp.needsUpdate=true;
  edge.material.color.setHSL((now/9000)%1,.8,.6);
  lampGlows.forEach(function(g,i){g.material.opacity=.45+Math.sin(now/500+i)*.08;});
  beaconGlow.scale.setScalar(12+Math.sin(now/400)*3);
  if(intro<1){intro=Math.min(1,intro+dt/1800);var e=1-Math.pow(1-intro,3);if(!drag){yaw=Math.PI/4-.5*(1-e)+(yaw-(Math.PI/4-.5*(1-e)))*0;pitch=.9-(.9-.62)*e;}}}
 else if(intro<1){intro=1;pitch=.62;yaw=Math.PI/4;}
 var r=400;cam.position.set(Math.cos(yaw)*Math.cos(pitch)*r,Math.sin(pitch)*r,Math.sin(yaw)*Math.cos(pitch)*r);cam.lookAt(0,4,6);
 R.render(S,cam);
 bodies.forEach(function(b){b.v.set(0,b.top,0);b.obj.localToWorld(b.v);b.v.project(cam);
  b.el.style.transform='translate('+((b.v.x+1)/2*W).toFixed(1)+'px,'+((1-b.v.y)/2*H).toFixed(1)+'px) translate(-50%,'+(b.below?'14px':'-100%')+')';});}
requestAnimationFrame(frame);
stage.classList.add('ready');
})();
