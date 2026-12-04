/* Mind XAI live control room + scroll story. Reads window.MXF from fleet3d.js. */
(function(){
var $=function(id){return document.getElementById(id);};
/* scroll story: each .story-step switches the 3D camera shot */
var hd=document.querySelector('.top');function hv(){if(hd)document.documentElement.style.setProperty('--hdr',hd.offsetHeight+'px');}hv();addEventListener('resize',hv);
var steps=document.querySelectorAll('.story-step');
if(steps.length){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&window.MXF&&MXF.setShot){steps.forEach(function(s){s.classList.remove('on');});e.target.classList.add('on');var n=+e.target.dataset.shot;if(n===1||n===2){var off=MXF.trucks.filter(function(t){return MXF.inDead(t.u);})[0];if(off&&n===1)MXF.sel=off;}MXF.setShot(n);}});},{rootMargin:matchMedia('(max-width:760px)').matches?'-72% 0px -14% 0px':'-45% 0px -45% 0px'});steps.forEach(function(s){io.observe(s);});}
var map=$('ctl-map'),chart=$('ctl-chart');
if(!map||!chart)return;
function css(v){return getComputedStyle(document.documentElement).getPropertyValue(v).trim()||'#fff';}
function fit(c){var r=c.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);c.width=Math.max(10,r.width*d);c.height=Math.max(10,r.height*d);var x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);return {x:x,w:r.width,h:r.height};}
var cols=['#eef1ee','#e83cf5','#2de2d0','#b4f24a'];
function drawMap(){var m=fit(map),x=m.x,w=m.w,h=m.h;x.clearRect(0,0,w,h);
 var cx=w/2,cy=h/2,rx=w*.42,ry=h*.36;
 x.lineWidth=10;x.strokeStyle='rgba(255,255,255,.08)';x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,Math.PI*2);x.stroke();
 x.lineWidth=3;x.strokeStyle='rgba(45,226,208,.85)';x.beginPath();x.ellipse(cx,cy,rx,ry,0,.55*Math.PI*2,.95*Math.PI*2);x.stroke();
 x.strokeStyle='rgba(232,60,245,.85)';x.setLineDash([6,6]);x.beginPath();x.ellipse(cx,cy,rx,ry,0,-.05*Math.PI*2,.55*Math.PI*2);x.stroke();x.setLineDash([]);
 [.62,.75,.88].forEach(function(u){var a=u*Math.PI*2;var px=cx+Math.cos(a)*rx*1.25,py=cy+Math.sin(a)*ry*1.25;x.fillStyle='#2de2d0';x.beginPath();x.arc(px,py,4,0,7);x.fill();x.strokeStyle='rgba(45,226,208,.25)';x.lineWidth=1;x.beginPath();x.arc(px,py,26,0,7);x.stroke();});
 x.fillStyle='#6d4cff';x.fillRect(cx-16,cy-9,32,18);x.fillStyle='rgba(255,255,255,.75)';x.font='600 11px Inter,system-ui';x.textAlign='center';x.fillText('Depot',cx,cy+24);
 x.fillStyle='rgba(232,60,245,.95)';x.fillText('No-signal zone',cx,cy+ry+22);x.fillStyle='rgba(45,226,208,.95)';x.fillText('Covered',cx,cy-ry-12);
 if(!window.MXF)return;
 MXF.trucks.forEach(function(t,i){var a=t.u*Math.PI*2;var px=cx+Math.cos(a)*rx,py=cy+Math.sin(a)*ry;var sel=t===MXF.sel;
  if(sel){x.strokeStyle='#fff';x.lineWidth=2;x.beginPath();x.arc(px,py,11+Math.sin(Date.now()/200)*2,0,7);x.stroke();}
  x.fillStyle=cols[i];x.beginPath();x.arc(px,py,6,0,7);x.fill();
  x.fillStyle='rgba(255,255,255,.9)';x.font='600 10px Inter,system-ui';x.textAlign='left';x.fillText(t.id,px+10,py-8);});}
function drawChart(){var m=fit(chart),x=m.x,w=m.w,h=m.h;x.clearRect(0,0,w,h);if(!window.MXF)return;var hs=MXF.sel.hist;if(hs.length<2)return;
 var pad=28,W=w-pad-8,H=h-24;
 x.strokeStyle='rgba(255,255,255,.08)';x.lineWidth=1;x.fillStyle='rgba(255,255,255,.55)';x.font='10px Inter,system-ui';x.textAlign='right';
 [0,40,80,120].forEach(function(v){var y=8+H-(v/120)*H;x.beginPath();x.moveTo(pad,y);x.lineTo(w-8,y);x.stroke();x.fillText(v,pad-6,y+3);});
 var step=W/89;
 hs.forEach(function(p,i){if(p.off){x.fillStyle='rgba(232,60,245,.13)';x.fillRect(pad+i*step,8,step+1,H);}});
 function line(key,col,max){x.strokeStyle=col;x.lineWidth=2;x.beginPath();hs.forEach(function(p,i){var y=8+H-(p[key]/max)*H;var xx=pad+i*step;i?x.lineTo(xx,y):x.moveTo(xx,y);});x.stroke();}
 line('s','#2de2d0',120);line('f','#b4f24a',120);}
function tiles(){if(!window.MXF)return;var on=0,km=0,off=0;MXF.trucks.forEach(function(t){if(!MXF.inDead(t.u))on++;km+=t.km;off+=t.offkm;});
 $('k-on').textContent=on+' / '+MXF.trucks.length;$('k-off').textContent=(MXF.trucks.length-on)+' on S-Node';$('k-alerts').textContent=MXF.alerts;$('k-km').textContent=Math.round(km).toLocaleString();$('k-offkm').textContent=Math.round(off).toLocaleString()+' km with no signal';
 $('ctl-sel').textContent=MXF.sel.id+' · '+MXF.sel.route;
 var tb=$('ctl-rows');tb.textContent='';MXF.trucks.forEach(function(t,i){var tr=document.createElement('tr');if(t===MXF.sel)tr.className='sel';tr.tabIndex=0;
  var c=[t.id,t.route,MXF.speed(t)+' km/h',Math.round(t.fuel)+'%',MXF.inDead(t.u)?'S-Node (offline)':'Cloud online',String(t.alerts)];
  c.forEach(function(v,j){var td=document.createElement('td');if(j===0){var d=document.createElement('i');d.style.background=cols[i];td.appendChild(d);}if(j===4){td.className=MXF.inDead(t.u)?'st off':'st';}td.appendChild(document.createTextNode(v));tr.appendChild(td);});
  tr.onclick=tr.onkeydown=function(e){if(e.type==='keydown'&&e.key!=='Enter')return;MXF.sel=t;};tb.appendChild(tr);});
 var ul=$('ctl-events');ul.textContent='';MXF.events.slice(0,7).forEach(function(ev){var li=document.createElement('li');if(ev.alert)li.className='al';var b=document.createElement('b');b.textContent=new Date(ev.t).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit',second:'2-digit'})+' '+ev.id;li.appendChild(b);li.appendChild(document.createTextNode(' '+ev.msg+(ev.off?' · handled offline':'')));ul.appendChild(li);});}
function loop(){drawMap();drawChart();tiles();}
setInterval(loop,500);loop();
var fb=$('ctl-fatigue');if(fb)fb.onclick=function(){if(window.MXF)MXF.fatigue();};
})();
