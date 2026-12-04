/* Mind XAI interactive fleet demo v2. Needs three.js r128 (global THREE).
   Exposes window.MXF for the control room and the scroll story. */
(function(){
var stage=document.getElementById('stage');
if(!stage||!window.THREE){return;}
var T=window.THREE;
var cv=document.createElement('canvas');stage.prepend(cv);
var R=new T.WebGLRenderer({canvas:cv,antialias:true});
R.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
var S=new T.Scene();
var night=true;
var cam=new T.PerspectiveCamera(42,1,0.1,1200);
var hemi=new T.HemisphereLight(0xbfd8ff,0x2a2016,0.55);S.add(hemi);
var sun=new T.DirectionalLight(0xffffff,0.6);sun.position.set(-60,80,40);S.add(sun);
var groundMat=new T.MeshLambertMaterial({color:0x120f1a});
function setSky(){var c=night?0x06070b:0xcfe3ee;S.background=new T.Color(c);S.fog=new T.Fog(c,140,520);hemi.intensity=night?0.5:1.0;sun.intensity=night?0.35:1.1;groundMat.color.set(night?0x120f1a:0xd9b98a);
 lamps.forEach(function(l){l.material.color.set(night?0xffe3a3:0x777777);});winMat.color.set(night?0xffd27a:0x8aa0ad);}
var g=new T.Mesh(new T.PlaneGeometry(1600,1600),groundMat);g.rotation.x=-Math.PI/2;S.add(g);
/* road: a long loop shaped like a stadium */
var RX=150,RZ=60;
function roadPt(t){var a=t*Math.PI*2;return new T.Vector3(Math.cos(a)*RX,0,Math.sin(a)*RZ);}
var pts=[];for(var i=0;i<=240;i++){pts.push(roadPt(i/240));}
var roadGeo=new T.BufferGeometry();var pos=[];
for(var i=0;i<240;i++){var p0=pts[i],p1=pts[i+1];var d=new T.Vector3().subVectors(p1,p0).normalize();var n=new T.Vector3(-d.z,0,d.x).multiplyScalar(8);
var a=p0.clone().add(n),b=p0.clone().sub(n),c=p1.clone().add(n),e=p1.clone().sub(n);
pos.push(a.x,.05,a.z,b.x,.05,b.z,c.x,.05,c.z,b.x,.05,b.z,e.x,.05,e.z,c.x,.05,c.z);}
roadGeo.setAttribute('position',new T.Float32BufferAttribute(pos,3));roadGeo.computeVertexNormals();
S.add(new T.Mesh(roadGeo,new T.MeshLambertMaterial({color:0x1d2226,side:T.DoubleSide})));
var dashMat=new T.MeshBasicMaterial({color:0xb4f24a});
for(var i=0;i<240;i+=3){var p=pts[i],q=pts[i+1];var m=new T.Mesh(new T.BoxGeometry(2.2,.06,.35),dashMat);m.position.set(p.x,.1,p.z);m.lookAt(q.x,.1,q.z);m.rotateY(Math.PI/2);S.add(m);}
/* street lamps along the covered (north) arc */
var lamps=[];var poleMat=new T.MeshLambertMaterial({color:0x59606a});
for(var i=0;i<240;i+=10){var u=i/240;if(!(u>.55&&u<.95))continue;var p=roadPt(u).multiplyScalar(1.12);
 var pole=new T.Mesh(new T.CylinderGeometry(.18,.25,9,6),poleMat);pole.position.set(p.x,4.5,p.z);S.add(pole);
 var lamp=new T.Mesh(new T.SphereGeometry(.6,8,8),new T.MeshBasicMaterial({color:0xffe3a3}));lamp.position.set(p.x,9.2,p.z);S.add(lamp);lamps.push(lamp);}
/* coverage towers on the north half; the south arc is a dead zone */
var towers=[];
function tower(t){var p=roadPt(t);var o=p.clone().multiplyScalar(1.3);var grp=new T.Group();
var mast=new T.Mesh(new T.CylinderGeometry(.35,.7,24,6),new T.MeshLambertMaterial({color:0x9aa6a0}));mast.position.y=12;grp.add(mast);
for(var k=0;k<3;k++){var arm=new T.Mesh(new T.BoxGeometry(3.4,.25,.25),new T.MeshLambertMaterial({color:0x9aa6a0}));arm.position.y=17+k*2.4;arm.rotation.y=k;grp.add(arm);}
var tip=new T.Mesh(new T.SphereGeometry(.9,10,10),new T.MeshBasicMaterial({color:0x2de2d0}));tip.position.y=24.5;grp.add(tip);
var ring=new T.Mesh(new T.RingGeometry(40,41.2,64),new T.MeshBasicMaterial({color:0x2de2d0,transparent:true,opacity:.28,side:T.DoubleSide}));ring.rotation.x=-Math.PI/2;ring.position.y=.2;grp.add(ring);
grp.position.set(o.x,0,o.z);S.add(grp);towers.push({grp:grp,ring:ring,tip:tip});}
[.62,.75,.88].forEach(tower);
/* dead-zone marker: a faint magenta band on the south arc */
var dz=[];for(var i=0;i<=60;i++){var u=-.05+i/60*.6;var p=roadPt(u).multiplyScalar(1.0);dz.push(p.x,.12,p.z);}
var dzG=new T.BufferGeometry();dzG.setAttribute('position',new T.Float32BufferAttribute(dz,3));
S.add(new T.Line(dzG,new T.LineBasicMaterial({color:0xe83cf5,transparent:true,opacity:.55})));
/* dunes, seeded */
var seed=7;function rnd(){seed=seed*16807%2147483647;return seed/2147483647;}
var duneMat=new T.MeshLambertMaterial({color:0x1c1726});
for(var i=0;i<80;i++){var r=210+rnd()*300,a=rnd()*Math.PI*2;var s=8+rnd()*28;var d=new T.Mesh(new T.SphereGeometry(s,10,6,0,Math.PI*2,0,Math.PI/2),duneMat);d.scale.y=.35+rnd()*.3;d.position.set(Math.cos(a)*r,0,Math.sin(a)*r*.8);S.add(d);}
/* depot: control building with lit windows, yard and a far skyline */
var winMat=new T.MeshBasicMaterial({color:0xffd27a});
var depot=new T.Mesh(new T.BoxGeometry(34,10,18),new T.MeshLambertMaterial({color:0x6d4cff}));depot.position.set(0,5,0);S.add(depot);
var roof=new T.Mesh(new T.BoxGeometry(36,1,20),new T.MeshLambertMaterial({color:0xeef1ee}));roof.position.set(0,10.5,0);S.add(roof);
for(var k=-3;k<=3;k++){var w=new T.Mesh(new T.BoxGeometry(3,2,.2),winMat);w.position.set(k*4.4,6,9.1);S.add(w);var w2=w.clone();w2.position.z=-9.1;S.add(w2);}
var dish=new T.Mesh(new T.SphereGeometry(2.4,12,8,0,Math.PI*2,0,Math.PI/2),new T.MeshLambertMaterial({color:0xdfe5e2}));dish.position.set(12,11,4);dish.rotation.x=-.6;S.add(dish);
var skyMat=new T.MeshLambertMaterial({color:0x17142a});
for(var i=0;i<26;i++){var h=20+rnd()*70;var b=new T.Mesh(new T.BoxGeometry(14+rnd()*16,h,14+rnd()*16),skyMat);b.position.set(-520+i*40,h/2,-430-rnd()*60);S.add(b);
 if(rnd()>.4){var lw=new T.Mesh(new T.BoxGeometry(1.4,h*.7,.3),winMat);lw.position.set(b.position.x,h*.45,b.position.z+8);S.add(lw);}}
/* trucks: tractor unit + box trailer, with lights and an S-Node pod */
var colors=[0xeef1ee,0xe83cf5,0x2de2d0,0xb4f24a];
var names=['PK-TRK 01','PK-TRK 02','GCC-TRK 03','PK-TRK 04'];
var routes=['Islamabad – Lahore','Karachi – Quetta','Dubai – Al Ain','Peshawar – Gilgit'];
var trucks=[];
function box(w,h,d,mat,x,y,z,grp){var m=new T.Mesh(new T.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);grp.add(m);return m;}
function truck(i){var grp=new T.Group();var body=new T.MeshLambertMaterial({color:colors[i]});
var dark=new T.MeshLambertMaterial({color:0x15181c});var chrome=new T.MeshLambertMaterial({color:0xb9c2c9});
box(16,.7,2.6,dark,0,1.25,0,grp); /* chassis */
var cab=box(3.6,3.6,3.4,body,6.6,3.2,0,grp);
box(1.4,2.2,3.4,body,8.9,2.3,0,grp); /* hood */
box(2.8,1.2,3.2,body,6.4,5.4,0,grp); /* sleeper roof */
box(.15,1.5,3,new T.MeshLambertMaterial({color:0x1a2a33}),8.42,4.1,0,grp); /* windscreen */
box(.2,1.3,2.4,chrome,9.62,2.2,0,grp); /* grille */
box(.5,.6,3.5,dark,9.8,1.1,0,grp); /* bumper */
box(.3,.9,.15,dark,8.3,4.2,1.9,grp);box(.3,.9,.15,dark,8.3,4.2,-1.9,grp); /* mirrors */
var hlMat=new T.MeshBasicMaterial({color:0xfff2cc});box(.1,.4,.7,hlMat,9.7,1.9,1.25,grp);box(.1,.4,.7,hlMat,9.7,1.9,-1.25,grp);
var bar=box(.3,.25,2.4,new T.MeshBasicMaterial({color:0xffb347}),7.6,6.1,0,grp); /* roof light bar */
var tr=box(12,4.6,3.6,new T.MeshLambertMaterial({color:0xdfe5e2}),-2.4,4.1,0,grp); /* trailer */
box(12.05,.55,3.65,body,-2.4,2.2,0,grp); /* trailer stripe */
var tlMat=new T.MeshBasicMaterial({color:0xff3b3b});box(.1,.35,.6,tlMat,-8.45,2.1,1.4,grp);box(.1,.35,.6,tlMat,-8.45,2.1,-1.4,grp);
var wm=new T.MeshLambertMaterial({color:0x101010}),hub=new T.MeshLambertMaterial({color:0x9aa3aa});var wheels=[];
[[8.2,1.6],[8.2,-1.6],[4.2,1.6],[4.2,-1.6],[2.9,1.6],[2.9,-1.6],[-5.4,1.6],[-5.4,-1.6],[-6.8,1.6],[-6.8,-1.6]].forEach(function(w){var wh=new T.Group();
 var tyre=new T.Mesh(new T.CylinderGeometry(.95,.95,.7,14),wm);tyre.rotation.x=Math.PI/2;wh.add(tyre);
 var cap=new T.Mesh(new T.CylinderGeometry(.45,.45,.72,8),hub);cap.rotation.x=Math.PI/2;wh.add(cap);
 var spoke=new T.Mesh(new T.BoxGeometry(1.5,.18,.74),hub);wh.add(spoke);
 wh.position.set(w[0],.95,w[1]);grp.add(wh);wheels.push(wh);});
var node=box(1.2,.6,1.2,new T.MeshBasicMaterial({color:0x2de2d0}),6.2,6.3,0,grp);
var halo=new T.Mesh(new T.RingGeometry(1.4,1.9,24),new T.MeshBasicMaterial({color:0x2de2d0,transparent:true,opacity:.6,side:T.DoubleSide}));halo.rotation.x=-Math.PI/2;halo.position.set(6.2,6.8,0);grp.add(halo);
var hl=new T.SpotLight(0xfff2cc,night?1.6:0,70,.5,.6);hl.position.set(9.8,2,0);var hlT=new T.Object3D();hlT.position.set(30,0,0);grp.add(hlT);hl.target=hlT;grp.add(hl);
grp.scale.setScalar(1.5);S.add(grp);
var t={grp:grp,node:node,halo:halo,hl:hl,bar:bar,wheels:wheels,id:names[i],route:routes[i],u:i/4+.05,v:.00042+i*.00006,fuel:62+i*9,temp:88,fat:0,km:0,offkm:0,alerts:0,hist:[],hit:[cab,tr]};trucks.push(t);return t;}
for(var i=0;i<4;i++){truck(i);}
/* shared state for the control room */
var MXF=window.MXF={trucks:trucks,sel:trucks[0],events:[],alerts:0,inDead:inDead,speed:function(t){return Math.round(t.v*190000);},listeners:[]};
/* HUD */
var $=function(id){return document.getElementById(id);};
var paused=false;var shot=0;
function inDead(u){var a=((u%1)+1)%1;return !(a>.55&&a<.95);}
var logEl=$('fleet-log');
function log(t,msg,alert){var li=document.createElement('li');var s=document.createElement('span');s.textContent=t.id+' ';li.appendChild(s);li.appendChild(document.createTextNode(msg));if(logEl){logEl.prepend(li);while(logEl.children.length>6){logEl.lastChild.remove();}}
 if(alert){t.alerts++;MXF.alerts++;}MXF.events.unshift({t:Date.now(),id:t.id,msg:msg,alert:!!alert,off:inDead(t.u)});MXF.events.length=Math.min(MXF.events.length,40);}
function hud(){var sel=MXF.sel;if(!$('f-id'))return;$('f-id').textContent=sel.id+' · '+sel.route;$('f-spd').textContent=MXF.speed(sel)+' km/h';$('f-fuel').textContent=Math.round(sel.fuel)+'%';$('f-temp').textContent=Math.round(sel.temp)+'°C';
var on=!inDead(sel.u);$('f-sig').textContent=on?'Cloud link: online':'No signal · AI running on S-Node';$('f-dot').className='dot'+(on?'':' off');}
/* input: drag to orbit, wheel to zoom, click to pick */
var yaw=.9,pitch=.5,dist=150,drag=null,moved=0;
cv.addEventListener('pointerdown',function(e){drag={x:e.clientX,y:e.clientY};moved=0;cv.setPointerCapture(e.pointerId);cv.style.cursor='grabbing';});
cv.addEventListener('pointermove',function(e){if(!drag)return;var dx=e.clientX-drag.x,dy=e.clientY-drag.y;moved+=Math.abs(dx)+Math.abs(dy);yaw-=dx*.005;pitch=Math.min(1.35,Math.max(.12,pitch+dy*.004));drag={x:e.clientX,y:e.clientY};if(moved>6&&shot!==0)setShot(0,true);});
cv.addEventListener('pointerup',function(e){cv.style.cursor='grab';var wasClick=moved<6;drag=null;if(wasClick)pick(e);});
cv.addEventListener('wheel',function(e){if(!e.ctrlKey)return;e.preventDefault();dist=Math.min(420,Math.max(40,dist+e.deltaY*.2));},{passive:false});
var ray=new T.Raycaster(),mv=new T.Vector2();
function pick(e){var r=cv.getBoundingClientRect();mv.x=(e.clientX-r.left)/r.width*2-1;mv.y=-(e.clientY-r.top)/r.height*2+1;ray.setFromCamera(mv,cam);var objs=[];trucks.forEach(function(t){objs=objs.concat(t.hit);});var h=ray.intersectObjects(objs);if(h.length){var o=h[0].object;trucks.forEach(function(t){if(t.hit.indexOf(o)>-1){MXF.sel=t;log(t,'selected');}});hud();}}
function press(id,on){var b=$(id);if(b)b.setAttribute('aria-pressed',on?'true':'false');}
/* camera shots: 0 orbit, 1 chase, 2 cab close-up, 3 aerial over towers */
function setShot(n,quiet){shot=n;press('b-follow',n===1);if(!quiet&&n===2){fatigue();}}
function fatigue(){var s=MXF.sel;s.fat=1;log(s,'Fatigue alert: eyes closed 1.8 s. Driver warned in cab.',true);hud();}
MXF.setShot=setShot;MXF.fatigue=fatigue;
function on(id,f){var b=$(id);if(b)b.onclick=f;}
on('b-pause',function(){paused=!paused;press('b-pause',paused);this.textContent=paused?'Play':'Pause';});
on('b-follow',function(){setShot(shot===1?0:1);});
on('b-night',function(){night=!night;press('b-night',!night);this.textContent=night?'Day view':'Night view';setSky();trucks.forEach(function(t){t.hl.intensity=night?1.6:0;});});
on('b-fatigue',function(){fatigue();});
on('b-next',function(){MXF.sel=trucks[(trucks.indexOf(MXF.sel)+1)%trucks.length];hud();});
function size(){var w=stage.clientWidth,h=stage.clientHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();}
var ro=new ResizeObserver(size);ro.observe(stage);size();setSky();
var last=performance.now(),acc=0,tick=0,hacc=0;
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(reduce){paused=true;press('b-pause',true);var pb=$('b-pause');if(pb)pb.textContent='Play';}
var camPos=new T.Vector3(120,80,120),camLook=new T.Vector3();
var visible=true;new IntersectionObserver(function(es){visible=es[0].isIntersecting;}).observe(stage);
function frame(now){var dt=Math.min(50,now-last);last=now;requestAnimationFrame(frame);
if(!paused){trucks.forEach(function(t){var was=inDead(t.u);var step=t.v*dt/16;t.u=(t.u+step)%1;var p=roadPt(t.u),q=roadPt(t.u+.002);var off=new T.Vector3().subVectors(q,p).normalize();var side=new T.Vector3(-off.z,0,off.x).multiplyScalar(4);t.grp.position.copy(p.add(side));t.grp.lookAt(q.add(side));t.grp.rotateY(-Math.PI/2);
t.wheels.forEach(function(w){w.rotation.z-=step*900;});
var km=step*2*Math.PI*105/1000*40;t.km+=km;var dead=inDead(t.u);if(dead)t.offkm+=km;
t.fuel=Math.max(8,t.fuel-dt*.00025);if(t.fuel<=8)t.fuel=96;t.temp=88+Math.sin(now/3000+t.u*9)*4;if(dead!==was){log(t,dead?'entered no-signal zone; S-Node keeps alerts running':'back in coverage; synced 1 summary');}
var col=dead?0xe83cf5:0x2de2d0;t.node.material.color.set(col);t.halo.material.color.set(col);t.halo.scale.setScalar(1+Math.sin(now/220)*.12);
t.bar.material.color.set(t.fat>0&&Math.sin(now/90)>0?0xff3b3b:0xffb347);if(t.fat>0){t.fat-=dt/2500;}});
towers.forEach(function(w,i){var k=(now/1600+i/3)%1;w.ring.scale.setScalar(1+k*.25);w.ring.material.opacity=.3*(1-k);});
acc+=dt;if(acc>4200){acc=0;tick++;var t=trucks[tick%trucks.length];var ev=['Harsh braking detected at 74 km/h','Engine temp 97°C, check coolant','Fuel level dropped 3% in 2 min, possible leak','Lane drift corrected'];log(t,ev[tick%ev.length],true);}
hacc+=dt;if(hacc>500){hacc=0;trucks.forEach(function(t){t.hist.push({s:MXF.speed(t)+Math.round(Math.sin(now/700+t.u*20)*6),f:t.fuel,off:inDead(t.u)});if(t.hist.length>90)t.hist.shift();});}
hud();}
if(!visible)return;
var sel=MXF.sel,sp=sel.grp.position,fw=new T.Vector3(1,0,0).applyQuaternion(sel.grp.quaternion);
var wantPos,wantLook;
if(shot===1){wantPos=sp.clone().sub(fw.clone().multiplyScalar(34)).add(new T.Vector3(0,16,0));wantLook=sp.clone().add(fw.clone().multiplyScalar(14));}
else if(shot===2){var sd=new T.Vector3(-fw.z,0,fw.x);wantPos=sp.clone().add(fw.clone().multiplyScalar(34)).add(sd.multiplyScalar(20)).add(new T.Vector3(0,11,0));wantLook=sp.clone().add(fw.clone().multiplyScalar(6)).add(new T.Vector3(0,5,0));}
else if(shot===3){wantPos=new T.Vector3(0,230,-40);wantLook=new T.Vector3(0,0,10);}
else{wantPos=new T.Vector3(Math.cos(yaw)*Math.cos(pitch)*dist,Math.sin(pitch)*dist,Math.sin(yaw)*Math.cos(pitch)*dist);wantLook=new T.Vector3(0,0,0);if(!paused&&!drag)yaw+=dt*.00003;}
var k=shot===0&&drag?1:Math.min(1,dt*.004);camPos.lerp(wantPos,k);camLook.lerp(wantLook,k);cam.position.copy(camPos);cam.lookAt(camLook);
R.render(S,cam);}
hud();log(MXF.sel,'S-Node online. Models loaded locally.');requestAnimationFrame(frame);
})();
