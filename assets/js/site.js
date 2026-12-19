(function(){
var root=document.documentElement,$=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var motion=root.classList.contains('motion')&&window.gsap&&window.ScrollTrigger;if(!motion){root.classList.remove('motion');root.classList.add('still')}
var mob=function(){return innerWidth<=800},lenis=null;
/* ---------- wine state ---------- */
var GOLD=[.62,.33,.07,1,.76,.34],ROSE=[.72,.27,.19,1,.64,.50],PALE=[.50,.44,.13,1,.93,.56],COL=['a0','a1','a2','b0','b1','b2'],KEYS=['level','fizz','ta','dark','shade','foam'].concat(COL);
var S={level:-.06,tilt:0,fizz:1,pour:0,dark:0,ta:1,ty:0,shade:.5,foam:.25,splash:0,mx:-9,my:-9,ox:2,oy:2,a0:.62,a1:.33,a2:.07,b0:1,b1:.76,b2:.34};
/* ---------- order builder ---------- */
var lines=$$('.line'),q={},R=function(n){return'R'+String(n).replace(/\B(?=(\d{3})+$)/g,',')};
function sum(){var r=0,c=0,b=0,m=0,p=[];lines.forEach(function(l){var d=l.dataset,n=q[d.k]||0;$('output',l).textContent=n;$('[data-d="-1"]',l).disabled=!n;r+=n*d.p;c+=n;b+=n*d.b;m+=n*d.b*d.m;if(n)p.push(d.v+':'+n)});
 $('#sum-r').textContent=R(r);$('#sum-n').textContent=c?c+(c>1?' cases, ':' case, ')+b+' bottles':'No cases yet';
 $('#sum-d').textContent=m?'R'+m+' of this goes to the South African Guide-Dogs Association. Good human.':c?'Miss Molly bottles also give R1 each to the South African Guide-Dogs Association.':'Add a case and the dogs get something too.';
 var a=$('#checkout');a.href=c?'https://moreson.co.za/cart/'+p.join(','):'https://moreson.co.za/collections/all';a.textContent=c?'Check out on moreson.co.za':'Browse the shop';
 var k=$('#nav-count');k.hidden=!c;k.textContent=c;k.setAttribute('aria-label',c+(c===1?' case':' cases'))}
function add(k,n){q[k]=Math.max(0,Math.min(20,(q[k]||0)+n));sum()}
lines.forEach(function(l){$$('button',l).forEach(function(b){b.addEventListener('click',function(){add(l.dataset.k,+b.dataset.d)})})});
$$('[data-add]').forEach(function(b){var t;b.addEventListener('click',function(){add(b.dataset.add,1);b.textContent='Added';clearTimeout(t);t=setTimeout(function(){b.textContent='Add a case'},1800);S.splash=1.4})});
$('#box').addEventListener('submit',function(e){e.preventDefault()});
/* ---------- gate ---------- */
var gate=$('#gate'),behind=[$('#nav'),$('main'),$('.foot'),$('.skip')];
function lock(v){behind.forEach(function(e){v?e.setAttribute('inert',''):e.removeAttribute('inert')})}
function enter(){root.classList.remove('gated');lock(false);try{localStorage.setItem('moreson18','1')}catch(e){}if(lenis)lenis.start();$('#title').setAttribute('tabindex','-1');$('#title').style.outline='none';$('#title').focus({preventScroll:true});if(motion)begin()}
$('#gate-yes').addEventListener('click',function(){if(motion){gate.style.display='grid';gate.style.pointerEvents='none';
 gsap.timeline({onComplete:function(){gate.style.display='none'}}).to('.gate-crest',{scale:1.25,opacity:0,duration:.45,ease:'power2.in'},0).to('.gate-in > :not(.gate-crest)',{y:20,opacity:0,duration:.3,stagger:.03},0).to(gate,{opacity:0,duration:.6},.25)}enter()});
$('#gate-no').addEventListener('click',function(){$('#gate-msg').innerHTML='Then this wine will have to wait for you. The puppies won\'t: <a href="https://guidedog.org.za/" rel="noopener">meet the guide dogs</a>.'});
gate.addEventListener('keydown',function(e){if(e.key!=='Tab')return;var f=$$('button,a',gate),i=f.indexOf(document.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&i===f.length-1){e.preventDefault();f[0].focus()}});
sum();if(root.classList.contains('gated')){lock(true);$('#gate-yes').focus({preventScroll:true})}
/* ---------- nav ---------- */
var lastY=scrollY,nav=$('#nav'),dayS=$$('.record,.farm,.order'),dawn=$('.dawn');
function navs(){var y=40,d=false;dayS.concat(dawn.classList.contains('day')||!motion?[dawn]:[]).forEach(function(e){var r=e.getBoundingClientRect();if(r.top<y&&r.bottom>y)d=true});if(mob()){var o=$('.order').getBoundingClientRect();if(o.top<y&&o.bottom>y)d=true}nav.classList.toggle('day',d);nav.classList.toggle('past',scrollY>innerHeight*.9);var dy=scrollY-lastY;if(Math.abs(dy)>6){nav.classList.toggle('hid',dy>0&&scrollY>innerHeight*.6&&!nav.contains(document.activeElement));lastY=scrollY}}
/* ---------- cellar: bottle bases seen by torchlight, each with a chalk mark ---------- */
var rack=$('#rack'),rx=rack.getContext('2d'),cells=[],rw,rh,rd,spr,torch={x:.7,y:.45,tx:.7,ty:.45,own:false};
function sprite(){var s=document.createElement('canvas');s.width=s.height=220;var c=s.getContext('2d'),g;c.translate(110,110);
 g=c.createRadialGradient(-34,-40,10,0,0,104);g.addColorStop(0,'#6f7a3a');g.addColorStop(.5,'#2f3a17');g.addColorStop(.86,'#141b0a');g.addColorStop(1,'#050703');c.fillStyle=g;c.beginPath();c.arc(0,0,103,0,7);c.fill();
 g=c.createRadialGradient(18,24,6,0,0,66);g.addColorStop(0,'#59662b');g.addColorStop(.55,'#20290f');g.addColorStop(1,'#070a04');c.fillStyle=g;c.beginPath();c.arc(0,0,64,0,7);c.fill();
 c.lineWidth=3;c.strokeStyle='rgba(214,224,150,.5)';c.beginPath();c.arc(0,0,97,3.5,4.9);c.stroke();c.lineWidth=2;c.strokeStyle='rgba(214,224,150,.32)';c.beginPath();c.arc(0,0,63,.3,1.6);c.stroke();c.fillStyle='rgba(8,10,4,.9)';c.beginPath();c.arc(0,0,15,0,7);c.fill();
 c.fillStyle='rgba(206,218,150,.22)';for(var i=0;i<40;i++){c.save();c.rotate(i*Math.PI/20);c.fillRect(80,-1.6,9,3.2);c.restore()}return s}
function rackSize(){rw=rack.clientWidth;rh=rack.clientHeight;rd=Math.min(devicePixelRatio||1,1.5);rack.width=rw*rd;rack.height=rh*rd;cells=[];var s=mob()?74:Math.max(96,rw/15),i=0;for(var y=-s/2,r=0;y<rh+s;y+=s*.866,r++)for(var x=(r%2?s/2:0)-s/2;x<rw+s;x+=s){i++;var n=Math.abs(Math.sin(i*127.1)*43758.5453)%1;cells.push({x:x,y:y,g:n<.4?0:n<.7?1:2,r:n*7,d:(n*7919)%1,s:s})}}
var LV=[[11.2,.8],[13,5],[34.4,1]],CG=['255,200,104','255,146,120','222,226,130'];
function rackDraw(m,t){rx.setTransform(rd,0,0,rd,0,0);rx.fillStyle='#0d0507';rx.fillRect(0,0,rw,rh);torch.x+=(torch.tx-torch.x)*.07;torch.y+=(torch.ty-torch.y)*.07;var mb=mob();
 if(!torch.own){torch.tx=(mb?.5:.7)+.2*Math.sin(t*.35);torch.ty=(mb?.26:.45)+.2*Math.sin(t*.52)}
 var tx=torch.x*rw,ty=torch.y*rh,rad=Math.max(rw*.34,300);
 cells.forEach(function(c){var l=LV[c.g],o=Math.max(0,Math.min(1,(m-l[0]-c.d*l[1])/.9)),d=Math.hypot(c.x-tx,c.y-ty),b=Math.exp(-d*d/(rad*rad*.55))+.09;
  b*=mb?Math.max(0,Math.min(1,(rh*.52-c.y)/(rh*.16))):Math.max(0,Math.min(1,(c.x-rw*.52)/(rw*.14)));if(b<.02)return;var s;
  if(o<1){rx.globalAlpha=Math.min(1,b*1.15)*(1-o);s=c.s*.97*(1+o*.5);var k=m*1.4+c.d;rx.save();rx.translate(c.x,c.y);rx.drawImage(spr,-s/2,-s/2,s,s);rx.rotate(c.r+(Math.floor(k)+Math.min(1,(k%1)*4))*.785);rx.strokeStyle='#efe4cf';rx.lineWidth=s*.045;rx.lineCap='round';rx.beginPath();rx.moveTo(s*.34,-s*.02);rx.lineTo(s*.435,s*.015);rx.stroke();rx.restore()}
  if(o>0&&o<1){rx.globalAlpha=Math.sin(o*Math.PI)*.9*Math.min(1,b*2);var g=rx.createRadialGradient(c.x,c.y,0,c.x,c.y,c.s*.9);g.addColorStop(0,'rgba('+CG[c.g]+',.95)');g.addColorStop(1,'rgba('+CG[c.g]+',0)');rx.fillStyle=g;rx.beginPath();rx.arc(c.x,c.y,c.s*.9,0,7);rx.fill()}
  if(o===1){rx.globalAlpha=Math.min(1,b)*.6;rx.strokeStyle='#4a262c';rx.lineWidth=1.5;rx.beginPath();rx.arc(c.x,c.y,c.s*.45,0,7);rx.stroke()}});rx.globalAlpha=1}
spr=sprite();rackSize();
if(!motion){torch.own=true;rackDraw(10,1);addEventListener('scroll',navs,{passive:true});navs();return}

/* ---------- scroll keyframes for the glass ---------- */
var kf=[],rest=.36,intro={v:0},heroEnd=1,drawEnd=1,wh=innerHeight;
function K(y,level,c,o){var k={y:y,level:level,fizz:1,ta:0,dark:0,shade:.5,foam:.25};COL.forEach(function(n,i){k[n]=c[i]});for(var n in o||{})k[n]=o[n];kf.push(k)}
function topOf(e){return e.getBoundingClientRect().top+scrollY}
function keys(){var vh=innerHeight,w=$('#wines'),tw=topOf(w),hw=w.offsetHeight-vh;kf=[];rest=mob()?.50:.36;heroEnd=$('#hero').offsetHeight-vh;drawEnd=topOf($('#cellar'));
 K(0,rest,GOLD,{ta:1,shade:.9});K(heroEnd*.45,rest+.3,GOLD,{ta:1,foam:.5});K(heroEnd*.9,1.1,GOLD,{ta:.75,foam:.6});K(heroEnd+vh*.4,1.22,GOLD,{ta:0,shade:.3});
 K(tw-vh*.7,1.22,GOLD,{shade:.3});K(tw-vh*.1,1.22,GOLD,{shade:1});
 [[.305,GOLD,ROSE],[.638,ROSE,PALE]].forEach(function(a){K(tw+hw*(a[0]-.045),1.22,a[1],{shade:.8});K(tw+hw*a[0],-.08,a[1],{shade:.8,foam:.6});K(tw+hw*a[0]+1,-.08,a[2],{shade:.8,foam:.9});K(tw+hw*(a[0]+.05),1.22,a[2],{shade:.8,foam:.6})});
 K(tw+hw*.97,1.22,PALE,{shade:.8});K(tw+hw+vh*.75,.1,PALE,{shade:.8,dark:.4});K(tw+hw+vh,-.1,PALE,{dark:1})}
function at(y){var i=1;while(i<kf.length-1&&kf[i].y<y)i++;var a=kf[i-1],b=kf[i],p=Math.max(0,Math.min(1,(y-a.y)/(b.y-a.y||1))),o={};KEYS.forEach(function(k){o[k]=a[k]+(b[k]-a[k])*p});return o}

/* ---------- motion ---------- */
gsap.registerPlugin(ScrollTrigger);ScrollTrigger.config({ignoreMobileResize:true});
if(window.Lenis&&matchMedia('(pointer:fine)').matches){lenis=new Lenis({lerp:.11});lenis.on('scroll',ScrollTrigger.update);gsap.ticker.add(function(t){lenis.raf(t*1000)});gsap.ticker.lagSmoothing(0);if(root.classList.contains('gated'))lenis.stop()}
$$('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(e){var t=$(a.getAttribute('href'));if(!t)return;e.preventDefault();if(lenis)lenis.scrollTo(t,{duration:1.4,force:true});else t.scrollIntoView({behavior:'smooth'});if(a.className==='skip'){t.setAttribute('tabindex','-1');t.focus({preventScroll:true})}})});
var gl=window.Wine&&Wine.init(),title=$('#title .word'),mouth=$('#mouth'),pour=$('#pour'),started=false;if(gl)root.classList.add('gl');
function begin(){if(started)return;started=true;var m=mob();
 gsap.timeline().fromTo(pour,{x:m?260:520,y:m?-160:-60,rotation:m?-70:-40},{x:0,y:0,rotation:m?-142:-112,duration:1.5,ease:'power3.out'},.1)
 .to(S,{pour:1,duration:.45,ease:'power2.out'},1.15).to(intro,{v:1,duration:2.6,ease:'power1.inOut'},1.35)
 .to(S,{pour:0,duration:.7,ease:'power2.in'},4.4).to(pour,{rotation:m?-96:-72,duration:1.3,ease:'power2.inOut'},4.5);
 gsap.from('.hero-foot > *',{opacity:0,y:24,duration:.9,stagger:.12,delay:.5,ease:'power3.out'});
 if(!gl)gsap.from(title,{yPercent:30,opacity:0,duration:1.2,ease:'power3.out'})}
function tl(sel,vars){return gsap.timeline({defaults:{ease:'none'},scrollTrigger:Object.assign({trigger:sel,start:'top top',end:'bottom bottom',scrub:true},vars||{})})}
tl('#hero').to('.pour img',{y:'-70vh',x:'30vh',duration:.5},.02).fromTo('.hero-copy',{opacity:1},{opacity:gl?1:0,duration:.3},.2).to('.hero-foot .lede',{y:-40,autoAlpha:0,duration:.2},.16).to('.hero-foot .row',{y:-40,autoAlpha:0,duration:.2},.19).to({},{duration:.3},.7);
/* creed: words surface one by one */
var ct=$('#creed-t');ct.innerHTML=ct.innerHTML.split(/(\s+|&nbsp;)/).map(function(w){return /^(\s+|&nbsp;)$/.test(w)?w:'<span class="w">'+w+'</span>'}).join('');
tl('#creed',{start:'top 62%',end:'bottom 88%'}).from('#creed-t .w',{y:90,opacity:0,stagger:.12,duration:.5,ease:'power2.out'}).to('#creed-t',{y:-120,opacity:0,duration:.6},'+=1.1');
/* three wines: the glass empties and refills between them */
var P=[[0,.29],[.335,.62],[.67,1]],tt=tl('#wines');
$$('.wine').forEach(function(w,i){var a=P[i][0],b=P[i][1],n=$('.w-name',w),f=$('.w-facts',w),bo=$('.w-bottle',w),s=b-a;
 if(i)tt.set(w,{visibility:'visible'},a);else{gsap.set(w,{visibility:'visible'});gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:'#wines',start:'top 75%',end:'top top',scrub:true}}).fromTo(bo,{yPercent:40,rotation:-9},{yPercent:0,rotation:0,duration:1,ease:'power2.out'},0).fromTo([n,f],{opacity:0},{opacity:1,duration:.5},.5)}
 if(i)tt.fromTo(bo,{yPercent:125,rotation:i%2?9:-9},{yPercent:0,rotation:0,duration:.06,ease:'power2.out'},a);tt.fromTo(bo,{scale:1},{scale:1.035,duration:s*.6},a+.06);
 if(i)tt.fromTo(n,{opacity:0,x:-70},{opacity:1,x:0,duration:.05,ease:'power2.out'},a+.02).fromTo(f,{opacity:0,x:mob()?-70:70},{opacity:1,x:0,duration:.05,ease:'power2.out'},a+.03);
 $$('.words i',w).forEach(function(e,k){tt.fromTo(e,{y:0,x:0},{y:function(){return-(innerHeight+420)},x:k%2?26:-26,duration:s*.52},a+.02+k*s*.15)});
 if(i<2){tt.to([n,f],{opacity:0,duration:.025},b-.045).to(bo,{yPercent:-130,rotation:i%2?-7:7,duration:.05,ease:'power2.in'},b-.04).set(w,{visibility:'hidden'},b+.012)}});
tt.to({},{duration:.001},.999);
/* cellar */
var cs={p:0,on:false},mo=$('#months'),lv=$$('.leave li');
function months(s){cs.p=s.progress;var m=Math.round(cs.p*36);mo.textContent=m;lv.forEach(function(l){l.classList.toggle('on',m>=+l.dataset.m)})}
ScrollTrigger.create({trigger:'#cellar',start:'top bottom',end:'bottom top',onToggle:function(s){cs.on=s.isActive}});
ScrollTrigger.create({trigger:'#cellar',start:'top 20%',end:'bottom 115%',onUpdate:months,onRefresh:months});
/* scores */
$$('.big').forEach(function(b){var n=+b.textContent,o={v:60};gsap.to(o,{v:n,duration:1.6,ease:'power3.out',onUpdate:function(){b.textContent=Math.round(o.v)},scrollTrigger:{trigger:b,start:'top 88%',once:true}})});
/* the crest opens like an iris */
tl('#molly').fromTo('.molly-crest',{scale:.82,rotation:-5},{scale:1,rotation:0,duration:.16},0).fromTo('#iris-g',{scale:.02,svgOrigin:'0 0'},{scale:.98,duration:.1,ease:'power1.in'},.16).to('.molly-crest',{opacity:0,duration:.07},.17).to('#iris-g',{scale:9,duration:.32,ease:'power2.in'},.26).set('#iris',{autoAlpha:0},.581).fromTo('.molly-photo',{scale:1.22},{scale:1,duration:.6},.16).from('.molly-copy > *',{opacity:0,y:60,stagger:.05,duration:.12,ease:'power2.out'},.56).to({},{duration:.15},.85);
/* reveals and parallax */
$$('.frame img').forEach(function(i){gsap.fromTo(i,{yPercent:-13},{yPercent:0,ease:'none',scrollTrigger:{trigger:i.closest('.frame'),start:'top bottom',end:'bottom top',scrub:true}})});
$$('.rec-list p,.record h2,.guide-in>*,.farm-lead>*,.gates>*,.strip figure,.order-in h2,.line,.score>div').forEach(function(e){gsap.from(e,{opacity:0,y:44,duration:.9,ease:'power3.out',scrollTrigger:{trigger:e,start:'top 90%',once:true}})});
gsap.fromTo('.guide-board',{backgroundPositionY:'0px'},{backgroundPositionY:'960px',ease:'none',scrollTrigger:{trigger:'#guide',start:'top bottom',end:'bottom top',scrub:true}});
/* dawn */
tl('#farm',{start:'top 55%'}).fromTo('.sky-2',{opacity:0},{opacity:1,duration:.4},.05).fromTo('.sky-3',{opacity:0},{opacity:1,duration:.4},.4).fromTo('.sun',{y:'62vh',scale:.8},{y:0,scale:1,duration:.8,ease:'power1.out'},.05).fromTo('.sun svg',{rotation:-40,opacity:0},{rotation:20,opacity:.55,duration:.95},.05).to('.nite',{opacity:0,duration:.5},.3).fromTo('.m1',{y:40},{y:0,duration:.9},0).fromTo('.m2',{y:80},{y:0,duration:.9},0).fromTo('.dawn-copy h2',{y:60,opacity:0},{y:0,opacity:1,duration:.18},.02).fromTo('.dawn-copy p',{opacity:0},{opacity:1,duration:.12},.3).to({},{duration:.1},.9);
function dayT(s){dawn.classList.toggle('day',s.progress>.52)}
ScrollTrigger.create({trigger:'#farm',start:'top top',end:'bottom bottom',onUpdate:dayT,onRefresh:dayT});
/* ---------- frame loop ---------- */
var last=scrollY,vel=0,t0=performance.now(),mx=-9999,my=-9999,slow=0,fr=0,qual=1;
addEventListener('pointermove',function(e){mx=e.clientX;my=e.clientY;if(e.pointerType==='mouse'){torch.own=true;torch.tx=e.clientX/innerWidth;torch.ty=e.clientY/innerHeight}},{passive:true});
function shift(){return Math.min(0,heroEnd-scrollY)}
gsap.ticker.add(function(_,dt){var t=(performance.now()-t0)/1000,y=scrollY,k=1-Math.exp(-dt/90);vel+=((y-last)-vel)*.12;last=y;
 if(gl&&kf.length&&y<drawEnd){var o=at(y);
  KEYS.forEach(function(n){var v=o[n];if(n==='level'&&y<heroEnd)v=-.06+(v+.06)*Math.max(intro.v,Math.min(1,y/(heroEnd*.4||1)));if(n==='level')S[n]+=(v-S[n])*Math.min(1,k*1.7);else if(n==='foam')S[n]+=(v-S[n])*k;else S[n]=v});
  S.ty=-shift()/wh;S.tilt+=(Math.max(-.09,Math.min(.09,vel*.0011+Math.sin(t*.7)*.006))-S.tilt)*.09;S.splash+=((Math.min(1,Math.abs(vel)/70)+S.pour*.35)-S.splash)*.05;
  S.mx+=(mx/wh-S.mx)*.14;S.my+=(1-my/wh-S.my)*.14;if(S.pour>.01){var r=mouth.getBoundingClientRect();S.ox=r.left/wh;S.oy=1-r.top/wh}
  Wine.draw(S,t);
  if(!document.hidden&&dt>30)slow++;else slow=Math.max(0,slow-.5);if(slow>45&&qual>.5){qual-=.2;slow=0;Wine.quality(qual);Wine.text(title,shift())}}
 if(cs.on)rackDraw(cs.p*36,t);if(fr++%6===0)navs()});
function setup(){keys();rackSize();if(gl){wh=$('#wine').clientHeight;Wine.size();Wine.text(title,shift())}}
var lw=innerWidth,lh=innerHeight,rt;addEventListener('resize',function(){if(innerWidth===lw&&Math.abs(innerHeight-lh)<140&&mob())return;lw=innerWidth;lh=innerHeight;clearTimeout(rt);rt=setTimeout(function(){ScrollTrigger.refresh();setup()},160)});
setup();
if(document.fonts)document.fonts.load('500 100px "Moreson Title"','Môreson').then(function(){return document.fonts.ready}).then(function(){ScrollTrigger.refresh();setup()});
addEventListener('load',function(){ScrollTrigger.refresh();setup()});
if(!root.classList.contains('gated'))begin();
})();
