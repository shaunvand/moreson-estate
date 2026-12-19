/* The page is the glass: one fixed WebGL canvas drawing the wine behind every dark section. */
window.Wine=(function(){
var FS=`precision highp float;
uniform vec2 uR;uniform float uT,uLevel,uTilt,uFizz,uPour,uDark,uTA,uTY,uShade,uFoam;uniform vec3 uA,uB;uniform vec2 uM,uMouth;uniform sampler2D uTx;uniform float uSplash;
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<3;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
/* one rising layer: returns rim, highlight, refraction offset */
vec4 bub(vec2 p,float s,float sp,float dens,float sd){
 p.x+=sin(p.y*5.+sd*9.+uT*.35)*.006;vec2 q=p*s;float c=floor(q.x);float v=sp*(.7+.6*h1(c+sd));q.y-=uT*v*s;q.y+=h1(c*3.1+sd)*40.;
 vec2 id=vec2(c,floor(q.y));float r=h2(id+sd);if(r>dens)return vec4(0.);
 vec2 o=vec2(.5+.24*(h2(id+sd+3.)-.5),.5+.3*(h2(id+sd+7.)-.5));float rad=.07+.17*pow(h2(id+sd+11.),2.);
 vec2 d=fract(q)-o;float l=length(d)/rad;if(l>1.25)return vec4(0.);
 float px=1.8*s/uR.y/rad;float in_=1.-smoothstep(1.-px,1.+px,l);
 float rim=in_*pow(clamp(l,0.,1.),5.);float hi=(1.-smoothstep(.0,.26,length(d/rad-vec2(-.36,.42))))+.5*(1.-smoothstep(.0,.5,length(d/rad-vec2(.3,-.5))));
 return vec4(rim,hi*in_,-d/rad*in_*l*l);}
/* bead: fine chains rising from fixed points */
float bead(vec2 p,float w,float sd){float c=floor(p.x/w);float on=step(h1(c+sd),.34);float x=(fract(p.x/w)-.5)*w+sin(p.y*9.+c+uT*1.3)*.0016;
 float sp=.075+.05*h1(c*1.7+sd);float g=.021+.014*h1(c*2.3);float y=fract((p.y-uT*sp)/g)-.5;float rad=(.0009+.0022*clamp(p.y,0.,1.2));
 float l=length(vec2(x,y*g));return on*(1.-smoothstep(rad*.5,rad+1.6/uR.y,l))*(.35+.65*h1(floor((p.y-uT*sp)/g)+c));}
float surf(float x){float a=.0055+.02*uFoam+.016*uSplash;float s=uLevel+uTilt*(x-.5*uR.x/uR.y);
 s+=a*(sin(x*5.2+uT*1.15)+.6*sin(x*11.7-uT*1.9)+.35*sin(x*23.+uT*3.1));
 float d=x-uMouth.x+.07;s+=uPour*.028*exp(-d*d*90.)*sin(abs(d)*70.-uT*15.);return s;}
float foam(vec2 p){vec2 q=p*62.;q.y-=uT*.35;vec2 i=floor(q),f=fract(q);float m=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y));float r=h2(i+g);m=min(m,length(g+vec2(r,fract(r*17.))-f)/(.35+.65*fract(r*31.)));}return m;}
void main(){
 vec2 p=gl_FragCoord.xy/uR.y;float asp=uR.x/uR.y;vec2 uv=gl_FragCoord.xy/uR;float sy=surf(p.x);float d=sy-p.y;float below=smoothstep(-1./uR.y,1./uR.y,d);
 /* air */
 vec3 air=mix(vec3(.035,.012,.018),vec3(.15,.035,.05),smoothstep(1.2,.0,length((p-vec2(asp*.72,.75))*vec2(.7,1.))));
 air+=uB*.10*exp(-max(-d,0.)*7.)*(1.-uDark);
 /* wine */
 vec4 b=vec4(0.);vec2 m=p-uM;float ml=length(m);p+=m*.06*exp(-ml*ml*40.);
 float fz=uFizz;
 b+=bub(p,7.,.055,.20*fz,1.);b+=bub(p,13.,.07,.26*fz,5.)*.9;b+=bub(p,24.,.085,.30*fz,9.)*.75;b+=bub(p,44.,.09,.30*fz,13.)*.5;
 vec2 wv=vec2(fbm(p*3.+vec2(0.,uT*.12)),fbm(p*3.+vec2(9.,-uT*.1)))-.45;
 float g=exp(-pow(length((p-vec2(asp*mix(.62,.5,uShade),uLevel*.55+.1))*vec2(.62,.9)),2.)*2.3);
 float sh=fbm(vec2(p.x*3.4+p.y*1.1+wv.x*.7,p.y*.35-uT*.05));
 vec3 w=mix(uA*.30,uA,g);w=mix(w,uB,g*g*.62+.16*smoothstep(.45,.8,sh)*g);w+=uB*.22*smoothstep(.56,.80,sh)*g;
 w*=mix(1.,.72,smoothstep(0.,1.1,d));w+=uB*.30*exp(-max(d,0.)*16.);
 float be=bead(p+wv*.01,.030,2.)+bead(p+wv*.01+.013,.047,6.);w+=mix(uB,vec3(1.,.96,.86),.6)*be*.55*min(1.,fz);
 w+=mix(uB,vec3(1.,.97,.9),.55)*(b.x*.55+b.y*.8);
 float sd=asp>1.?max(smoothstep(.13,.36,abs(uv.x-.5)),.75*smoothstep(.36,.05,uv.y)):smoothstep(.56,.30,uv.y);w*=1.-.64*uShade*sd;
 /* foam cap */
 float th=.012+.05*uFoam+.05*uSplash*(.4+fbm(p*7.+uT*.3));float fb=smoothstep(th,th*.25,d);float fo=foam(p);
 vec3 fc=mix(vec3(1.,.95,.84),uB,.22)*(.55+.45*smoothstep(.95,.35,fo))*(.82+.3*fbm(p*18.));w=mix(w,fc*(.62+.38*smoothstep(th,0.,d)),fb*(.55+.4*uFoam+.4*uSplash)*smoothstep(1.02,.55,fo+.3*(d/th)));
 vec3 c=mix(air,w,below);
 /* pour */
 if(uPour>.01&&p.y<uMouth.y&&d<.05){float dy=uMouth.y-p.y;float cx=uMouth.x-.085*sqrt(dy);cx+=.0035*sin(dy*34.-uT*21.)*dy*2.;float ww=uPour*(.0125/(1.+1.3*dy)+.0022*ns(vec2(p.x*50.,dy*26.-uT*17.)));
  float e=(p.x-cx)/ww;float s=1.-smoothstep(.75,1.1,abs(e));vec3 sc=mix(uB*.75,vec3(1.,.95,.8),.25+.65*smoothstep(.45,.0,abs(e+.35)))*(.75+.4*ns(vec2(e*2.,dy*14.-uT*15.)));c=mix(c,sc,s*.94);}
 if(uPour>.01){float px=p.x-(uMouth.x-.085*sqrt(max(uMouth.y-uLevel,0.)));float pl=exp(-px*px*420./(1.+max(d,0.)*9.))*exp(-max(d,0.)*4.5)*below*uPour;c+=vec3(1.,.92,.75)*pl*(.35+.6*fbm(p*26.+vec2(0.,uT*2.4)));}
 /* headline, refracted under the surface */
 vec2 tv=vec2(uv.x,uv.y-uTY);vec2 rf=(wv*.022+vec2(sin(p.y*46.+uT*1.7)*.0026,0.))*below+b.zw*.02*below;float dd=.006*below;
 float tx=texture2D(uTx,tv+rf+vec2(0.,dd)).r*uTA;
 vec3 tc=mix(vec3(.985,.93,.83),mix(uB*1.25,vec3(1.,.95,.84),.45),below);c=mix(c,tc,tx*mix(1.,.86,below));c+=below*tx*(b.x+b.y)*.4;
 c+=uB*.22*exp(-abs(d)*260.)*(1.-uDark);
 c=mix(c,vec3(.030,.011,.016),uDark);c*=1.-.28*pow(length(uv-.5)*1.25,2.5);c+=(h2(gl_FragCoord.xy+fract(uT))-.5)*.012;
 gl_FragColor=vec4(c,1.);}`;
var VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
var cv=document.getElementById('wine'),gl,u={},tx,ok=false,q=1,W=1,H=1;
function sh(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o}
function init(){
 gl=cv.getContext('webgl',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return false;
 try{var p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw gl.getProgramInfoLog(p);gl.useProgram(p);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(p,0,'a');var l=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 'uR uT uLevel uTilt uFizz uPour uDark uTA uTY uShade uFoam uA uB uM uMouth uTx uSplash'.split(' ').forEach(function(n){u[n]=gl.getUniformLocation(p,n)});
 tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE,1,1,0,gl.LUMINANCE,gl.UNSIGNED_BYTE,new Uint8Array([0]));par()}catch(e){console.warn('wine shader',e);return false}
 cv.addEventListener('webglcontextlost',function(e){e.preventDefault();ok=false;document.documentElement.classList.remove('gl')});
 return ok=true}
function par(){[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]].forEach(function(a){gl.texParameteri(gl.TEXTURE_2D,a[0],a[1])})}
function size(){W=cv.clientWidth;H=cv.clientHeight;var d=Math.min(devicePixelRatio||1,W<800?1.6:1.5)*q;cv.width=Math.round(W*d);cv.height=Math.round(H*d);gl.viewport(0,0,cv.width,cv.height)}
/* paint the real h1 into a texture at its exact position */
function text(el,off){if(!ok)return;var r=el.getBoundingClientRect(),s=getComputedStyle(el),d=cv.width/W,c=document.createElement('canvas');c.width=cv.width;c.height=cv.height;var x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.scale(d,d);x.fillStyle='#fff';x.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;if('letterSpacing' in x)x.letterSpacing=s.letterSpacing==='normal'?'0px':s.letterSpacing;if('fontVariationSettings' in c.style)c.style.fontVariationSettings=s.fontVariationSettings;
 x.textBaseline='alphabetic';var m=x.measureText('Môreson'),asc=m.fontBoundingBoxAscent,des=m.fontBoundingBoxDescent;x.fillText('Môreson',r.left,r.top-(off||0)+(r.height-(asc+des))/2+asc);
 gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE,gl.LUMINANCE,gl.UNSIGNED_BYTE,c);par()}
function draw(s,t){if(!ok)return;gl.uniform2f(u.uR,cv.width,cv.height);gl.uniform1f(u.uT,t);gl.uniform1f(u.uLevel,s.level);gl.uniform1f(u.uTilt,s.tilt);gl.uniform1f(u.uFizz,s.fizz);gl.uniform1f(u.uPour,s.pour);gl.uniform1f(u.uDark,s.dark);gl.uniform1f(u.uTA,s.ta);gl.uniform1f(u.uTY,s.ty);gl.uniform1f(u.uShade,s.shade);gl.uniform1f(u.uFoam,s.foam);gl.uniform1f(u.uSplash,s.splash);gl.uniform3f(u.uA,s.a0,s.a1,s.a2);gl.uniform3f(u.uB,s.b0,s.b1,s.b2);gl.uniform2f(u.uM,s.mx,s.my);gl.uniform2f(u.uMouth,s.ox,s.oy);gl.drawArrays(gl.TRIANGLES,0,3)}
return{init:init,size:size,text:text,draw:draw,quality:function(v){q=v;size()},get ok(){return ok}}
})();
