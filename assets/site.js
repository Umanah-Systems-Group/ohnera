/* Unwanah shared page behaviour: nav, reveals, pinned scroll scenes, live waves */
(()=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const clamp=v=>Math.min(1,Math.max(0,v));
function prog(el){const r=el.getBoundingClientRect();return clamp(-r.top/Math.max(1,r.height-innerHeight))}

/* nav */
const nav=$('#nav');
$('.menu-btn',nav)?.addEventListener('click',()=>nav.classList.toggle('open'));
$$('.nav-links a',nav).forEach(a=>a.addEventListener('click',()=>nav.classList.remove('open')));
const lights=$$('[data-nav=light]');

/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
$$('.reveal,.flow,.split-img,.hs-fig').forEach(el=>io.observe(el));

/* hotspots: numbered parts on clean stills; steps on its own until the visitor points at one */
$$('.hs').forEach(sec=>{const d=$$('.hs-dot',sec),li=$$('.hs-list li',sec),ex=[...$$('.hs-lines line',sec),...$$('.hs-pin',sec)];let k=0,timer,vis=false;
  const show=i=>{k=i;d.forEach((x,j)=>x.classList.toggle('on',j===i));li.forEach((x,j)=>x.classList.toggle('on',j===i));ex.forEach(x=>x.classList.toggle('on',+x.dataset.i===i))};
  const auto=()=>{clearInterval(timer);timer=setInterval(()=>{if(vis)show((k+1)%d.length)},2600)};
  [...d,...li].forEach(x=>{const i=+x.dataset.i;x.addEventListener('mouseenter',()=>{show(i);clearInterval(timer)});x.addEventListener('click',()=>{show(i);auto()});x.addEventListener('mouseleave',auto)});
  new IntersectionObserver(es=>vis=es[0].isIntersecting,{threshold:.3}).observe(sec);
  show(0);auto();
});

/* flow pulse distance */
function sizeFlows(){$$('.flow').forEach(f=>{const n=+getComputedStyle(f).getPropertyValue('--n')||4;f.style.setProperty('--run',(f.clientWidth*(n-1)/n)+'px')})}
sizeFlows();addEventListener('resize',sizeFlows);

/* frame sequences */
const seqs=$$('.seq').map(sec=>{
  const cv=$('canvas',sec),cx=cv.getContext('2d'),N=+sec.dataset.n,src=sec.dataset.src,frames=new Array(N);let last=-1;const crop=sec.dataset.crop?sec.dataset.crop.split(',').map(Number):null;
  const load=i=>{const im=new Image();im.decoding='async';im.src=src.replace('###',String(i).padStart(3,'0'));im.onload=()=>{if(i===0||i===last)draw(i)};frames[i]=im};
  const near=i=>{for(let d=0;d<N;d++)for(const j of[i-d,i+d]){const f=frames[j];if(f&&f.complete&&f.naturalWidth)return f}return null};
  const draw=i=>{const f=near(i);if(!f)return;cx.clearRect(0,0,cv.width,cv.height);if(crop)cx.drawImage(f,crop[0],crop[1],crop[2],crop[3],0,0,cv.width,cv.height);else cx.drawImage(f,0,0,cv.width,cv.height)};
  for(let i=0;i<N;i+=8)load(i);
  new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){for(let i=0;i<N;i++)if(!frames[i])load(i);o.disconnect()}},{rootMargin:'100% 0px'}).observe(sec);
  /* part labels: labels.json gives each part's position per frame (fractions of the full frame).
     Wide screens: a dot on the part and a leader line out to a label beside the device, never on it.
     Phones: a numbered dot on the part and a matching list under the caption. */
  let L=null,key='';const stage=$('.seq-stage',sec),NS='http://www.w3.org/2000/svg';
  if(sec.dataset.labels)fetch(sec.dataset.labels).then(r=>r.json()).then(d=>{const svg=document.createElementNS(NS,'svg');svg.setAttribute('class','seq-lines');svg.setAttribute('aria-hidden','true');stage.appendChild(svg);
    const lg=document.createElement('ol');lg.className='seq-legend';L={d,svg,lg,el:{}};
    for(const id in d.labels){const t=d.labels[id],c=t.indexOf(':'),e=document.createElement('div');e.className='seq-lab';const b=document.createElement('b');b.textContent=c>0?t.slice(0,c):t;e.appendChild(b);
      if(c>0){const s=document.createElement('span');s.textContent=t.slice(c+1).trim();e.appendChild(s)}stage.appendChild(e);
      const g=document.createElementNS(NS,'g');g.innerHTML='<polyline/><circle r="5"/><text text-anchor="middle" dy="4"></text>';svg.appendChild(g);
      const li=document.createElement('li');li.textContent=b.textContent;L.el[id]={e,g,li,name:b.textContent}}
    key='';last=-1}).catch(()=>{});
  const pin=(f,cap)=>{if(!L)return;const ids=cap?cap.dataset.parts||'':'';const k2=f+'|'+ids+'|'+innerWidth+'x'+innerHeight;if(k2===key)return;key=k2;
    const fr=L.d.frames[f]||{},cr=cv.getBoundingClientRect(),sr=stage.getBoundingClientRect(),im=frames[0],FW=(im&&im.naturalWidth)||860,FH=(im&&im.naturalHeight)||1080,c=crop||[0,0,FW,FH];
    const s=Math.min(cr.width/cv.width,cr.height/cv.height),cw=cv.width*s,ch=cv.height*s,ox=cr.left-sr.left+(cr.width-cw)/2,oy=cr.top-sr.top+(cr.height-ch)/2;
    const room=Math.min(ox,sr.width-ox-cw)-36,wide=room>=170,colW=Math.min(250,room);
    L.svg.setAttribute('viewBox',`0 0 ${sr.width} ${sr.height}`);L.svg.classList.toggle('num',!wide);
    const want=ids?ids.split(','):null,side={l:[],r:[]},on=[];
    for(const id in L.el){const o=L.el[id],q=fr[id];o.on=false;
      if(q&&(!want||want.includes(id))){o.x=ox+(q[0]*FW-c[0])/c[2]*cw;o.y=oy+(q[1]*FH-c[1])/c[3]*ch;o.on=o.x>ox&&o.x<ox+cw&&o.y>oy&&o.y<oy+ch}
      if(o.on){on.push(o);side[o.x<ox+cw/2?'l':'r'].push(o)}}
    if(wide)for(const sd of['l','r']){const a=side[sd].sort((p,q)=>p.y-q.y);let prev=-1e9;
      for(const o of a){o.e.style.width=colW+'px';o.e.classList.toggle('r',sd==='r');o.h=o.e.offsetHeight;o.ly=Math.max(o.y-11,prev+12);prev=o.ly+o.h}
      let lim=Math.max(oy+ch,sr.height-40);for(let n=a.length-1;n>=0;n--){const o=a[n];if(o.ly+o.h>lim)o.ly=lim-o.h;lim=o.ly-12}}
    on.sort((p,q)=>p.y-q.y||p.x-q.x).forEach((o,n)=>o.n=n+1);
    for(const id in L.el){const o=L.el[id],[ln,ci,tx]=o.g.children;o.e.classList.toggle('on',o.on&&wide);o.g.classList.toggle('on',o.on);if(!o.on)continue;
      ci.setAttribute('cx',o.x);ci.setAttribute('cy',o.y);tx.setAttribute('x',o.x);tx.setAttribute('y',o.y);tx.textContent=wide?'':o.n;
      if(wide){const r=o.e.classList.contains('r'),lx=r?ox+cw+24:ox-24,my=o.ly+11;o.e.style.transform=`translate(${r?lx:lx-colW}px,${o.ly}px)`;
        ln.setAttribute('points',`${o.x},${o.y} ${r?ox+cw+8:ox-8},${my} ${lx},${my}`)}else ln.setAttribute('points','')}
    /* phone list, inside the active caption so it never sits on the device */
    L.lg.replaceChildren(...(wide?[]:on.sort((p,q)=>p.n-q.n).map(o=>{o.li.value=o.n;return o.li})));
    if(!wide&&cap&&L.lg.parentNode!==cap)cap.appendChild(L.lg);if(wide&&L.lg.parentNode)L.lg.remove()};
  addEventListener('resize',()=>{key=''});
  return{sec,N,caps:$$('.seq-cap',sec),bar:$('.seq-bar i',sec),tick(){const p=prog(sec);const f=Math.min(N-1,Math.floor(p*N));if(f!==last){last=f;draw(f)}
    let act=null;this.caps.forEach(c=>{const o=p>=+c.dataset.from&&p<+c.dataset.to;c.classList.toggle('on',o);if(o)act=c});pin(f,act);if(this.bar)this.bar.style.width=p*100+'%'}};
});

/* layered exploded views */
const lays=$$('.layers').map(sec=>{const st=$('.stack',sec),pl=$$('.plate',st),li=$$('.parts li',sec);
  st.style.setProperty('--mid',(pl.length-1)/2);
  return{tick(){const p=prog(sec);const open=clamp(p/0.22);st.style.setProperty('--p',open);
    const k=p<0.22?-1:Math.min(li.length-1,Math.floor((p-0.22)/0.78*li.length));
    li.forEach((l,i)=>l.classList.toggle('on',i===k||(k<0&&i===0)));
    pl.forEach(x=>{const t=+x.dataset.part;x.classList.toggle('hi',t===k);x.classList.toggle('dim',k>=0&&t!==k)})}};
});

/* app screens (click tabs + auto) */
$$('.app-split').forEach(w=>{const im=$$('.screen img',w),bt=$$('.app-tabs button',w);let k=0,timer;
  const show=i=>{k=i;im.forEach((m,j)=>m.classList.toggle('on',j===i));bt.forEach((b,j)=>b.classList.toggle('on',j===i));$$('[data-cap]',w).forEach((c,j)=>c.hidden=j!==i)};
  const auto=()=>{clearInterval(timer);timer=setInterval(()=>show((k+1)%im.length),4200)};
  bt.forEach((b,i)=>b.onclick=()=>{show(i);auto()});show(0);auto();
});

/* sub nav highlight */
const sublinks=$$('.subnav a');const subsecs=sublinks.map(a=>$(a.getAttribute('href'))).filter(Boolean);

/* waves */
const waves=$$('canvas[data-wave]').map(cv=>{const cx=cv.getContext('2d');let vis=false;
  new IntersectionObserver(es=>vis=es[0].isIntersecting).observe(cv);
  const fit=()=>{const r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);cv.width=r.width*d;cv.height=r.height*d;cx.setTransform(d,0,0,d,0,0)};
  fit();addEventListener('resize',fit);
  return{cv,cx,kind:cv.dataset.wave,vis:()=>vis};
});
const C={g:'#3DDC97',o:'#FF7A2F',v:'#A99BFF',s:'#5BC8F5',r:'#FF8FB1'};
function line(cx,W,H,f,col,lw=2.4,glow=10){cx.beginPath();for(let x=0;x<=W;x+=2){const y=f(x);x?cx.lineTo(x,y):cx.moveTo(x,y)}cx.strokeStyle=col;cx.lineWidth=lw;cx.shadowColor=col;cx.shadowBlur=glow;cx.stroke();cx.shadowBlur=0}
function beat(u){u=((u%1)+1)%1;return Math.exp(-Math.pow((u-.18)/.018,2))*1-Math.exp(-Math.pow((u-.22)/.02,2))*.35+Math.exp(-Math.pow((u-.45)/.06,2))*.18}
function drawWave(w,t){const{cv,cx,kind}=w;const W=cv.clientWidth,H=cv.clientHeight;cx.clearRect(0,0,W,H);
  const dark=!cv.closest('.light');const grid=dark?'rgba(255,255,255,.06)':'rgba(0,0,0,.06)';cx.strokeStyle=grid;cx.lineWidth=1;
  for(let i=1;i<5;i++){cx.beginPath();cx.moveTo(0,H*i/5);cx.lineTo(W,H*i/5);cx.stroke()}
  const s=t/1000;
  if(kind==='breath'){ // exhale curve with a highlighted deep-lung window
    const per=W*0.9,off=(s*80)%per;
    const f=x=>{const u=((x+off)%per)/per;const e=u<.55?Math.sin(Math.PI*u/.55):0;const plate=u>.3&&u<.5?.08*Math.sin(u*60):0;return H*.82-(e*.62+plate)*H};
    cx.fillStyle=dark?'rgba(61,220,151,.08)':'rgba(61,220,151,.14)';
    for(let x0=-off;x0<W;x0+=per){cx.fillRect(x0+per*.3,0,per*.22,H)}
    line(cx,W,H,f,C.g);
  }else if(kind==='heart'){ // pulse + slow breathing swell under it
    const f=x=>{const u=x/W*7-s*1.1;const b=Math.sin((x/W*1.4-s*.18)*Math.PI*2)*.12;return H*.5-(beat(u)*.36+b)*H};
    line(cx,W,H,x=>H*.5-Math.sin((x/W*1.4-s*.18)*Math.PI*2)*.12*H,C.s,2,6);
    line(cx,W,H,f,C.o);
  }else if(kind==='train'){ // breath flow in/out + effort line
    const f=x=>H*.55-Math.sin((x/W*6-s*1.6)*Math.PI*2)*H*.22;
    const g=x=>H*.3-((Math.sin((x/W*.8-s*.05)*Math.PI*2)*.5+.5)*.12)*H;
    line(cx,W,H,f,C.s,2,6);line(cx,W,H,g,C.o);
  }else if(kind==='eka'){ // calm breathing, heart and gentle movement marks
    line(cx,W,H,x=>H*.36-Math.sin((x/W*2.2-s*.12)*Math.PI*2)*H*.08,C.s,2,6);
    line(cx,W,H,x=>H*.66-beat(x/W*6-s*.9)*H*.2,C.r);
    cx.fillStyle=C.g;for(let k=0;k<5;k++){const x=((k*0.23+0.07-s*.03)%1+1)%1*W;cx.beginPath();cx.arc(x,H*.9,4+2*Math.sin(s*3+k),0,7);cx.fill()}
  }else if(kind==='steth'){ // audible band above, below-hearing band shaded
    cx.fillStyle=dark?'rgba(91,200,245,.07)':'rgba(91,200,245,.12)';cx.fillRect(0,H*.55,W,H*.45);
    cx.fillStyle=dark?'#6e6a64':'#8a837a';cx.font='12px Inter,sans-serif';cx.fillText('Sounds you can hear',12,20);cx.fillText('Below the range of human hearing',12,H*.55+20);
    line(cx,W,H,x=>H*.28-beat(x/W*5-s)*H*.18+Math.sin(x*.9+s*40)*1.2,C.o,2,8);
    line(cx,W,H,x=>H*.8-Math.sin((x/W*1.2-s*.15)*Math.PI*2)*H*.1,C.s,2.4,8);
  }
}

function frame(t){
  nav.classList.toggle('solid',scrollY>30);
  nav.classList.toggle('light',!nav.classList.contains('open')&&lights.some(s=>{const r=s.getBoundingClientRect();return r.top<36&&r.bottom>36}));
  seqs.forEach(s=>s.tick());lays.forEach(l=>l.tick());
  if(subsecs.length){let cur=-1;subsecs.forEach((s,i)=>{if(s.getBoundingClientRect().top<160)cur=i});sublinks.forEach((a,i)=>a.classList.toggle('on',i===cur))}
  waves.forEach(w=>{if(w.vis())drawWave(w,t)});
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
})();
