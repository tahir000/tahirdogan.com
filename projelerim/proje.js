/* Proje sayfaları: ortak betik. İmleci izleyen efekt yok; her şey dokunma ve tıklamayla çalışır */
{
const $=(s,r=document)=>r.querySelector(s);
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS='http://www.w3.org/2000/svg';
const mk=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const safe=(n,f)=>{try{f()}catch(e){console.error(n,e)}};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const pad=n=>String(n).padStart(2,'0');
const fmt=(x,d=2)=>x.toLocaleString('tr-TR',{minimumFractionDigits:d,maximumFractionDigits:d});
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const sdev=a=>{const m=mean(a);return Math.sqrt(a.reduce((s,x)=>s+(x-m)**2,0)/a.length)};
const io=(el,cb)=>{const o=new IntersectionObserver(es=>cb(es[0].isIntersecting));o.observe(el)};
const countTo=(el,to,suf='')=>{if(!el)return;const from=parseInt(el.textContent,10)||0;if(reduce){el.textContent=to+suf;return}const t1=performance.now();let done=false;const step=now=>{if(done)return;const p=Math.min(1,(now-t1)/900);el.textContent=Math.round(from+(to-from)*(1-Math.pow(1-p,3)))+suf;if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step);setTimeout(()=>{done=true;el.textContent=to+suf},1100)};

/* mavi toz: yalnız dokununca */
const fx=(()=>{
  const cv=$('#fx');if(!cv||!cv.getContext)return {dust(){}};const cx=cv.getContext('2d');
  let parts=[],running=false,W=0,H=0;
  const size=()=>{const d=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)};size();addEventListener('resize',size);
  const P=()=>root.dataset.theme==='light'?['#2e6cb0','#4f88c8','#1f4f86','#16171b']:['#6c9bd2','#a9c6ea','#dfe7f2','#e9ebef'];
  const tick=()=>{cx.clearRect(0,0,W,H);parts=parts.filter(p=>p.l>0&&p.y<H+60);for(const p of parts){p.l-=p.dl;cx.globalAlpha=clamp(p.l*1.3,0,1);p.vy+=.06;p.vx*=.965;p.vy*=.965;p.x+=p.vx;p.y+=p.vy;p.rot+=p.vr;cx.fillStyle=p.c;if(p.s){cx.save();cx.translate(p.x,p.y);cx.rotate(p.rot);cx.fillRect(-p.w/2,-p.w/2,p.w,p.w);cx.restore()}else{cx.beginPath();cx.arc(p.x,p.y,p.w/2,0,Math.PI*2);cx.fill()}}cx.globalAlpha=1;if(parts.length)requestAnimationFrame(tick);else{running=false;cx.clearRect(0,0,W,H)}};
  return {dust(x,y,n=24,s=4){if(reduce)return;const c=P();for(let i=0;i<n;i++){const a=Math.random()*Math.PI*2,v=s*(.25+Math.random());parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-1,w:i%5===0?4:1.4+Math.random()*2.2,rot:Math.random()*6,vr:(Math.random()-.5)*.2,c:c[i%c.length],l:1,dl:.014+Math.random()*.01,s:i%5===0})}if(!running){running=true;requestAnimationFrame(tick)}}};
})();

/* üst menü: Projeler'in altında mavi çizgi, telefon menüsü, ilerleme çizgisi, başa dön */
safe('nav',()=>{
  const ul=$('.uline'),cur=$('.links a.on'),prog=$('#prog');
  const place=()=>{if(!ul||!cur||!cur.offsetWidth)return;ul.style.opacity=1;ul.style.width=(cur.offsetWidth-26)+'px';ul.style.transform=`translateX(${cur.offsetLeft+13}px)`};
  place();addEventListener('resize',place);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(place);
  const scrollTL=CSS.supports&&CSS.supports('animation-timeline: scroll()');
  if(prog&&(!scrollTL||reduce)){let q=false;const f=()=>{if(q)return;q=true;requestAnimationFrame(()=>{q=false;const mx=root.scrollHeight-innerHeight;prog.style.transform=`scaleX(${mx>0?scrollY/mx:0})`})};addEventListener('scroll',f,{passive:true});f()}
  const sheet=$('#sheet'),menu=$('#menu');
  if(sheet&&menu){
    const close=()=>{sheet.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Menüyü aç')};
    menu.addEventListener('click',()=>{const o=sheet.classList.toggle('open');menu.setAttribute('aria-expanded',String(o));menu.setAttribute('aria-label',o?'Menüyü kapat':'Menüyü aç')});
    $$('#sheet a').forEach(a=>a.addEventListener('click',close));
  }
  const up=$('#up');if(up)up.addEventListener('click',()=>scrollTo({top:0,behavior:reduce?'auto':'smooth'}));
});

/* tema: klasik bir masa lambası; dokununca tok bir tık sesiyle yanar ya da söner, ışık lambadan hüzme olarak yayılır ya da lambaya çekilir */
safe('theme',()=>{
  const tb=$('#tema');if(!tb)return;
  tb.className='lamb';
  tb.innerHTML='<svg viewBox="0 0 44 40" aria-hidden="true"><defs><linearGradient id="lpG" x1="0" y1="0" x2="0" y2="1"><stop class="lp-s" offset="0" stop-opacity=".55"/><stop class="lp-s" offset="1" stop-opacity="0"/></linearGradient></defs>'
    +'<path class="lp-glow" d="M8.5 17.6 2 38.6h40l-6.5-21Z"/>'
    +'<path class="lp-l" d="M6.5 17C6.5 10 13 5.6 22 5.6S37.5 10 37.5 17Z"/><path class="lp-l" d="M22 5.6V3.5"/><circle class="lp-l" cx="22" cy="2.5" r="1"/>'
    +'<path class="lp-bulb" d="M18.6 17.4a3.4 3.4 0 0 0 6.8 0Z"/>'
    +'<path class="lp-l" d="M22 21.2v12.4M19.6 26.6h4.8"/><path class="lp-l" d="M13 38.5c0-2.6 3.6-4.7 9-4.7s9 2.1 9 4.7ZM10.5 38.5h23"/>'
    +'<g class="lp-ch"><path class="lp-l" d="M32 17.2v6.2"/><circle class="lp-l" cx="32" cy="24.6" r="1.2"/></g></svg>';
  const theme=()=>root.dataset.theme==='light'?'light':'dark';
  const paint=()=>{const lt=theme()==='light';tb.setAttribute('aria-pressed',String(lt));tb.setAttribute('aria-label',lt?'Lambayı söndür, koyu tema':'Lambayı yak, açık tema');const m=$('meta[name="theme-color"]');if(m)m.content=lt?'#f2f3f5':'#15171b'};
  paint();
  /* tok bir tık: kısa ve keskin bir vuruş, altında boğuk bir gövde, ardından hafif bir mekanizma sesi */
  const tikSes=(ac,t,on)=>{
    const sr=ac.sampleRate,n=Math.floor(sr*.028),b=ac.createBuffer(1,n,sr),d=b.getChannelData(0);
    for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,9);
    const s=ac.createBufferSource();s.buffer=b;const f=ac.createBiquadFilter();f.type='bandpass';f.frequency.value=on?2900:2300;f.Q.value=1.1;
    const g=ac.createGain();g.gain.value=.55;s.connect(f);f.connect(g);g.connect(ac.destination);s.start(t);
    const o=ac.createOscillator();o.type='sine';o.frequency.setValueAtTime(on?200:165,t);o.frequency.exponentialRampToValueAtTime(on?105:85,t+.055);
    const g2=ac.createGain();g2.gain.setValueAtTime(.0001,t);g2.gain.exponentialRampToValueAtTime(.45,t+.003);g2.gain.exponentialRampToValueAtTime(.0001,t+.09);
    o.connect(g2);g2.connect(ac.destination);o.start(t);o.stop(t+.1);
    const s2=ac.createBufferSource();s2.buffer=b;const f2=ac.createBiquadFilter();f2.type='highpass';f2.frequency.value=3800;
    const g3=ac.createGain();g3.gain.value=.14;s2.connect(f2);f2.connect(g3);g3.connect(ac.destination);s2.start(t+.048);
  };
  let ac=null;
  const tik=on=>{try{const A=window.AudioContext||window.webkitAudioContext;if(!A)return;ac=ac||new A();if(ac.state==='suspended')ac.resume();tikSes(ac,ac.currentTime+.004,on)}catch(_){}};
  if(location.search.includes('test'))window.__tdTik=tikSes;
  const set=v=>{if(v==='light')root.dataset.theme='light';else delete root.dataset.theme};
  tb.addEventListener('click',()=>{
    const nx=theme()==='dark'?'light':'dark',on=nx==='light';
    tik(on);
    tb.classList.remove('pull');void tb.offsetWidth;tb.classList.add('pull');
    const apply=()=>{set(nx);try{localStorage.setItem('td-theme',nx)}catch(_){}paint()};
    if(reduce||!document.startViewTransition){apply();return}
    const r=tb.querySelector('svg').getBoundingClientRect();
    root.style.setProperty('--lx',(r.left+r.width*.5).toFixed(1)+'px');root.style.setProperty('--ly',(r.top+r.height*.47).toFixed(1)+'px');
    const cls=on?'lamba-ac':'lamba-kapat';root.classList.add(cls);
    const hale=document.createElement('div');hale.className='hale';hale.setAttribute('aria-hidden','true');
    const vt=document.startViewTransition(()=>{apply();if(on)document.body.appendChild(hale)});
    vt.ready.then(()=>{
      if(on){
        const o={duration:1500,easing:'cubic-bezier(.3,.05,.25,1)',fill:'both',pseudoElement:'::view-transition-new(root)'};
        root.animate({'--lw':['-20deg','70deg','128deg','200deg'],offset:[0,.42,.82,1]},o);
        root.animate({'--lr':['0vmax','55vmax','150vmax'],offset:[0,.4,1]},o);
        root.animate({opacity:[0,1,1],offset:[0,.3,1]},o);
        hale.animate({opacity:[0,.85,.85,0],offset:[0,.22,.55,1]},{duration:2100,easing:'ease-in-out',fill:'both'}).finished.then(()=>hale.remove(),()=>hale.remove());
      }else{
        const o={duration:1300,easing:'cubic-bezier(.45,.05,.35,1)',fill:'both',pseudoElement:'::view-transition-old(root)'};
        root.animate({'--lw':['200deg','128deg','60deg','-20deg'],offset:[0,.18,.6,1]},o);
        root.animate({'--lr':['150vmax','80vmax','0vmax'],offset:[0,.45,1]},o);
        root.animate({opacity:[1,1,0],offset:[0,.55,1]},o);
      }
    }).catch(()=>{hale.remove()});
    vt.finished.finally(()=>root.classList.remove(cls));
  });
  addEventListener('storage',e=>{if(e.key!=='td-theme')return;set(e.newValue==='light'?'light':'dark');paint()});
});

/* Kerteriz halkaları: örnek değerler, kendiliğinden ya da düğmeyle değişir */
safe('ker',()=>{
  const rs=['#r1','#r2','#r3'].map(s=>$(s)),vs=['#kv1','#kv2','#kv3'].map(s=>$(s));if(!rs[0])return;
  const set=v=>v.forEach((x,i)=>{rs[i].style.strokeDasharray=`${x} 100`;countTo(vs[i],x)});
  const rnd=()=>[0,0,0].map(()=>38+Math.round(Math.random()*57));
  $('#krYen').addEventListener('click',e=>{set(rnd());fx.dust(e.clientX,e.clientY,16,3)});
  let on=false;io(rs[0],v=>{on=v});
  if(!reduce)setInterval(()=>{if(on&&!document.hidden)set(rnd())},4600);
});

/* Kerteriz: kişisel aralık örneği. Son 14 gün bir bant çizer, bugünkü değer bu banda göre okunur */
safe('base',()=>{
  const svg=$('#bl');if(!svg)return;
  const N=15,L=40,R=626,T=30,B=214,Y0=30,Y1=70;
  const xs=i=>L+(R-L)*i/(N-1),ys=v=>B-(v-Y0)/(Y1-Y0)*(B-T);
  const num=$('#blN'),say=$('#blS');
  [30,40,50,60,70].forEach(t=>{mk('line',{class:'g-grid',x1:L,x2:R,y1:ys(t),y2:ys(t)},svg);mk('text',{class:'g-tx',x:L-12,y:ys(t)+3.5,'text-anchor':'end'},svg).textContent=t});
  const band=mk('rect',{class:'g-band',x:xs(0)-8,width:xs(N-2)-xs(0)+16,rx:3},svg);
  const avg=mk('line',{class:'g-mean',x1:xs(0)-8,x2:xs(N-2)+8},svg);
  const cut=mk('line',{class:'g-cut',x1:xs(N-1),x2:xs(N-1),y1:T-4,y2:B},svg);
  const line=mk('polyline',{class:'g-line'},svg);
  const ring=mk('circle',{class:'g-ring',cx:xs(N-1),r:6},svg);
  const pts=[...Array(N)].map((_,i)=>mk('circle',{class:i===N-1?'g-now':'g-pt',cx:xs(i),r:i===N-1?6:3.4},svg));
  mk('text',{class:'g-tx',x:xs(0),y:B+26},svg).textContent='14 GÜN ÖNCE';
  mk('text',{class:'g-tx',x:xs(N-1),y:B+26,'text-anchor':'end'},svg).textContent='BUGÜN';
  mk('text',{class:'g-tx',x:L-12,y:T-14,'text-anchor':'end'},svg).textContent='MS';
  const today=past=>{const m=mean(past),sd=sdev(past)||3,c=m+(50-m)*.2;return clamp(c+(Math.random()*2-1)*sd*1.9,Y0+3,Y1-3)};
  const fresh=()=>{const a=[];let v=45+Math.random()*10;for(let i=0;i<N-1;i++){v=clamp(v+(50-v)*.15+(Math.random()-.5)*7,36,64);a.push(v)}a.push(today(a));return a};
  let vals=fresh(),shown=vals.slice(),anim=0;
  const draw=a=>{const past=a.slice(0,N-1),m=mean(past),sd=sdev(past);band.setAttribute('y',ys(m+sd).toFixed(1));band.setAttribute('height',(ys(m-sd)-ys(m+sd)).toFixed(1));avg.setAttribute('y1',ys(m).toFixed(1));avg.setAttribute('y2',ys(m).toFixed(1));line.setAttribute('points',a.map((v,i)=>xs(i).toFixed(1)+','+ys(v).toFixed(1)).join(' '));a.forEach((v,i)=>pts[i].setAttribute('cy',ys(v).toFixed(1)));ring.setAttribute('cy',ys(a[N-1]).toFixed(1))};
  const read=a=>{const past=a.slice(0,N-1),m=mean(past),sd=sdev(past),t=a[N-1],lo=m-sd,hi=m+sd;const pos=t>hi?'kişisel aralığın üstünde':t<lo?'kişisel aralığın altında':'kişisel aralığın içinde';countTo(num,Math.round(t));say.innerHTML=`Bugünkü değer <b>${pos}</b>. Son 14 günün ortalaması ${Math.round(m)} ms; aralık ${Math.round(lo)} ile ${Math.round(hi)} ms arası.`};
  const go=to=>{const from=shown.slice();cancelAnimationFrame(anim);vals=to;read(to);if(reduce){shown=to.slice();draw(shown);return}const t0=performance.now();const f=now=>{const p=Math.min(1,(now-t0)/700),e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;shown=from.map((v,i)=>v+(to[i]-v)*e);draw(shown);if(p<1)anim=requestAnimationFrame(f)};anim=requestAnimationFrame(f)};
  draw(shown);read(vals);
  $('#blYeni').addEventListener('click',e=>{const past=vals.slice(1);go(past.concat(today(past)));fx.dust(e.clientX,e.clientY,12,3)});
  $('#blBas').addEventListener('click',()=>go(fresh()));
});

/* Borsa Tahtası: örnek grafik, saniyede bir seans ilerler; dokununca altı seans */
safe('chart',()=>{
  const L=$('#ccL'),A=$('#ccA'),V=$('#ccV'),Pc=$('#ccP'),card=$('#chart');if(!L)return;
  let v=207.13;const pts=[];for(let i=0;i<40;i++){v*=1+(Math.random()-.5)*.012;pts.push(v)}const base=pts[0];
  const draw=()=>{const mn=Math.min(...pts),mx=Math.max(...pts),Wd=220,Ht=80,pd=6;const xy=pts.map((p,i)=>[i/(pts.length-1)*Wd,Ht-pd-((p-mn)/(mx-mn||1))*(Ht-pd*2)]);const d=xy.map((q,i)=>(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' ');L.setAttribute('d',d);A.setAttribute('d',`${d} L${Wd} ${Ht} L0 ${Ht} Z`);const lastV=pts[pts.length-1],ch=(lastV/base-1)*100;V.textContent=fmt(lastV);Pc.textContent=(ch>=0?'+':'')+fmt(ch)+'%';card.classList.toggle('down',ch<0)};
  const step=()=>{const lastV=pts[pts.length-1]*(1+(Math.random()-.48)*.014);pts.push(lastV);pts.shift();draw()};
  draw();
  let on=false;io(card,x=>{on=x});
  if(!reduce)setInterval(()=>{if(on&&!document.hidden)step()},1000);
  const bump=()=>{for(let i=0;i<6;i++)step()};card.addEventListener('click',bump);card.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();bump()}});
});

/* Borsa Tahtası: izdüşüm örneği. Orta çizgi son 60 seansın eğilimi, bantlar son 20 seansın oynaklığı */
safe('fan',()=>{
  const svg=$('#fan');if(!svg)return;
  const NH=60,NP=20,L=8,R=632,T=34,B=236;
  const xs=i=>L+(R-L)*i/(NH+NP-1);
  const randn=()=>{let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
  let cl=[],drift=0,vol=.015;
  const fresh=()=>{cl=[];let p=60+Math.random()*240;drift=(Math.random()-.42)*.005;vol=.011+Math.random()*.013;for(let i=0;i<90;i++){p*=Math.exp(drift+vol*randn());cl.push(p)}};
  const grid=mk('g',{},svg);
  const fan=mk('g',{class:'g-fan'},svg);
  const b95=mk('polygon',{class:'g-band2'},fan),b68=mk('polygon',{class:'g-band'},fan),mid=mk('polyline',{class:'g-mid'},fan);
  const hist=mk('polyline',{class:'g-hist'},svg);
  const cut=mk('line',{class:'g-cut',x1:xs(NH-1),x2:xs(NH-1),y1:T-6,y2:B},svg);
  const ring=mk('circle',{class:'g-ring',cx:xs(NH-1),r:6},svg),dot=mk('circle',{class:'g-now',cx:xs(NH-1),r:4.5},svg);
  mk('text',{class:'g-tx',x:L,y:T-16},svg).textContent='GEÇMİŞ, 60 SEANS';
  mk('text',{class:'g-tx',x:R,y:T-16,'text-anchor':'end'},svg).textContent='İZDÜŞÜM, 20 SEANS';
  const num=$('#fnV'),say=$('#fnS'),giz=$('#fnGiz');
  const calc=()=>{const n=cl.length,lg=cl.slice(n-60).map(Math.log),xm=29.5,ym=mean(lg);let sxy=0,sxx=0;lg.forEach((y,i)=>{sxy+=(i-xm)*(y-ym);sxx+=(i-xm)**2});const b=sxy/sxx;const r=[];for(let i=n-20;i<n;i++)r.push(Math.log(cl[i]/cl[i-1]));const sg=sdev(r);const last=cl[n-1];const pr=[];for(let h=0;h<=NP;h++){const c=Math.log(last)+b*h,w=sg*Math.sqrt(h);pr.push({c:Math.exp(c),l1:Math.exp(c-w),u1:Math.exp(c+w),l2:Math.exp(c-1.96*w),u2:Math.exp(c+1.96*w)})}return {last,pr}};
  const draw=()=>{const {last,pr}=calc(),h=cl.slice(-NH);let mn=Math.min(...h,...pr.map(p=>p.l2)),mx=Math.max(...h,...pr.map(p=>p.u2));const pd=(mx-mn)*.06;mn-=pd;mx+=pd;const ys=v=>B-(v-mn)/(mx-mn)*(B-T);
    grid.textContent='';for(let k=0;k<4;k++){const v=mn+(mx-mn)*(k+.5)/4,y=ys(v);mk('line',{class:'g-grid',x1:L,x2:R,y1:y.toFixed(1),y2:y.toFixed(1)},grid);mk('text',{class:'g-tx',x:L,y:(y-6).toFixed(1)},grid).textContent=fmt(v)}
    hist.setAttribute('points',h.map((v,i)=>xs(i).toFixed(1)+','+ys(v).toFixed(1)).join(' '));
    const X=k=>xs(NH-1+k).toFixed(1),poly=(u,l)=>pr.map((p,k)=>X(k)+','+ys(p[u]).toFixed(1)).concat(pr.map((p,k)=>X(k)+','+ys(p[l]).toFixed(1)).reverse()).join(' ');
    b95.setAttribute('points',poly('u2','l2'));b68.setAttribute('points',poly('u1','l1'));mid.setAttribute('points',pr.map((p,k)=>X(k)+','+ys(p.c).toFixed(1)).join(' '));
    const yl=ys(last).toFixed(1);dot.setAttribute('cy',yl);ring.setAttribute('cy',yl);
    num.textContent=fmt(last);const e=pr[NP];say.innerHTML=`20 seans sonrası için orta değer <b>${fmt(e.c)}</b>. Koyu bant ${fmt(e.l1)} ile ${fmt(e.u1)}, açık bant ${fmt(e.l2)} ile ${fmt(e.u2)} arası.`};
  fresh();draw();
  $('#fnIl').addEventListener('click',e=>{cl.push(cl[cl.length-1]*Math.exp(drift+vol*randn()));cl.shift();draw();fx.dust(e.clientX,e.clientY,10,3)});
  $('#fnYeni').addEventListener('click',()=>{fresh();draw()});
  giz.addEventListener('click',()=>{const off=svg.classList.toggle('fan-off');giz.setAttribute('aria-pressed',String(off));giz.textContent=off?'İzdüşümü göster':'İzdüşümü gizle'});
});

/* Özünde: dokununca yapraklar savrulur */
safe('leaves',()=>{
  const v=$('#ozVis');if(!v)return;
  v.addEventListener('click',e=>{if(reduce)return;const r=v.getBoundingClientRect(),cols=['#9fbfa8','#e9ebef','#a9c6ea','#6f9a7e'];for(let i=0;i<12;i++){const l=document.createElementNS(NS,'svg');l.setAttribute('viewBox','0 0 24 24');l.setAttribute('class','lf');l.innerHTML='<path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zm0 0 9-9"/>';l.style.left=(e.clientX-r.left)+'px';l.style.top=(e.clientY-r.top)+'px';l.style.setProperty('--lc',cols[i%4]);l.style.setProperty('--tx',((Math.random()-.5)*300).toFixed(0)+'px');l.style.setProperty('--ty',(-(50+Math.random()*200)).toFixed(0)+'px');l.style.setProperty('--tr',((Math.random()-.5)*600).toFixed(0)+'deg');v.appendChild(l);setTimeout(()=>l.remove(),1400)}});
  const c=$('.ozc b',v);if(c){c.textContent='0';io(c,x=>{if(x&&c.textContent==='0')countTo(c,+c.dataset.to||0)})}
});

/* Özünde: ekran şeridi; oklar, klavye, fareyle sürükleme */
safe('gal',()=>{
  const g=$('#gal');if(!g)return;
  const figs=$$('figure',g),n=$('#galN'),prev=$('#galP'),next=$('#galI');
  const stepW=()=>figs.length>1?figs[1].offsetLeft-figs[0].offsetLeft:g.clientWidth;
  const at=()=>clamp(Math.round(g.scrollLeft/stepW()),0,figs.length-1);
  const upd=()=>{const max=g.scrollWidth-g.clientWidth;const i=g.scrollLeft>=max-2?figs.length-1:at();n.textContent=`${pad(i+1)} / ${pad(figs.length)}`;prev.disabled=g.scrollLeft<=2;next.disabled=g.scrollLeft>=max-2};
  let q=false;g.addEventListener('scroll',()=>{if(q)return;q=true;requestAnimationFrame(()=>{q=false;upd()})},{passive:true});addEventListener('resize',upd);upd();
  const by=d=>g.scrollBy({left:d*stepW(),behavior:reduce?'auto':'smooth'});
  prev.addEventListener('click',()=>by(-1));next.addEventListener('click',()=>by(1));
  g.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();by(1)}else if(e.key==='ArrowLeft'){e.preventDefault();by(-1)}});
  let down=false,sx=0,sl=0;
  g.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;down=true;sx=e.clientX;sl=g.scrollLeft;g.setPointerCapture(e.pointerId);g.classList.add('grab')});
  g.addEventListener('pointermove',e=>{if(down)g.scrollLeft=sl-(e.clientX-sx)});
  const end=()=>{if(!down)return;down=false;const tgt=at()*stepW();g.classList.remove('grab');g.scrollTo({left:tgt,behavior:reduce?'auto':'smooth'})};
  g.addEventListener('pointerup',end);g.addEventListener('pointercancel',end);
});

/* Clawd: kendi başına dolaşır, boş kalınca uyur, dokununca zıplar ve yeni öneriyi yazar */
safe('clawd',()=>{
  const C=$('#tipC'),T=$('#tipT'),btn=$('#clawd'),bub=$('#bub'),walk=$('#walk'),vis=$('#clVis');if(!C||!vis)return;
  const tips=[['/compact','Konuşmayı özetleyip bağlamda yer açar. Konuşma kaldığı yerden sürer.'],['Shift+Tab','İzin modları arasında gezer; plan modu da bunlardan biri.'],['/clear','Yeni bir konuşma başlatır, eski bağlamı bırakır.'],['/init','Proje için bir CLAUDE.md dosyası hazırlar.']];
  const hello=['Merhaba. Bugün ne yazıyoruz?','Demleniyor...','Bir öneri daha geliyor.','Buradayım.'];
  let i=0,hi=0,timer=null,typing=null,on=false,started=false,idle=0,asleep=false;
  const speak=(t,ms=2200)=>{bub.textContent=t;bub.classList.add('on');clearTimeout(bub.tm);if(ms)bub.tm=setTimeout(()=>bub.classList.remove('on'),ms)};
  const show=k=>{clearTimeout(timer);clearInterval(typing);const [c,t]=tips[k];C.textContent=c;if(reduce){T.textContent=t;return}T.textContent='';let j=0;typing=setInterval(()=>{T.textContent=t.slice(0,++j);if(j>=t.length){clearInterval(typing);timer=setTimeout(next,3400)}},28)};
  const next=()=>{i=(i+1)%tips.length;show(i)};
  io(vis,x=>{on=x;if(x&&!started){started=true;show(0)}});
  btn.addEventListener('click',e=>{idle=0;if(asleep){asleep=false;walk.classList.remove('zz');speak('Uyanığım, uyanığım.')}else speak(hello[hi++%hello.length]);walk.classList.remove('jump');void walk.offsetWidth;walk.classList.add('jump');fx.dust(e.clientX,e.clientY,18,4);next()});
  let x=20,dir=1,rest=0,lt=performance.now();
  const loop=now=>{const dt=Math.min(.05,(now-lt)/1000);lt=now;
    if(on&&!reduce){idle+=dt;
      if(!asleep&&idle>18){asleep=true;walk.classList.add('zz');walk.classList.remove('mv');speak('Zzz',0)}
      if(!asleep){const maxX=Math.max(0,vis.clientWidth-104);if(rest>0){rest-=dt;walk.classList.remove('mv')}else{x+=dir*58*dt;if(x>=maxX){x=maxX;dir=-1;rest=1.2}else if(x<=0){x=0;dir=1;rest=1.2}else if(Math.random()<.004)rest=.8+Math.random()*1.4;walk.classList.toggle('mv',rest<=0)}walk.style.transform=`translateX(${x.toFixed(1)}px)`}}
    requestAnimationFrame(loop)};
  requestAnimationFrame(loop);
});

/* görünmeyen bölümde süren animasyonları duraklat */
safe('pause',()=>{const o=new IntersectionObserver(es=>es.forEach(en=>en.target.classList.toggle('off',!en.isIntersecting)),{rootMargin:'120px'});$$('main>section').forEach(s=>o.observe(s))});
}
