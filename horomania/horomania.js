/* Horomania arşivi: canlı saatler, süzgeçler, kaydedilenler, galeri, büyük görsel, teknik bilgileri kopyalama.
   İmleci izleyen efekt yok; arşiv sayıları gösterilmez */
{
const $=(s,r=document)=>r.querySelector(s);
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS='http://www.w3.org/2000/svg';
const mk=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const safe=(n,f)=>{try{f()}catch(e){console.error(n,e)}};
const pad=n=>String(n).padStart(2,'0');
const norm=s=>String(s||'').toLocaleLowerCase('tr-TR').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i');
const toastEl=$('#toast');
const toast=t=>{if(!toastEl)return;toastEl.textContent=t;toastEl.classList.add('on');clearTimeout(toastEl.tm);toastEl.tm=setTimeout(()=>toastEl.classList.remove('on'),2400)};
const KEY='horomania-saved';
let saved;try{saved=new Set(JSON.parse(localStorage.getItem(KEY)||'[]'))}catch(_){saved=new Set()}
const store=()=>{try{localStorage.setItem(KEY,JSON.stringify([...saved]))}catch(_){toast('Kaydedilenler bu oturum boyunca saklanacak.')}};

/* canlı saatler: yazı her saniye, kadranlarda saniye akar */
safe('clock',()=>{
  const g=$('#nbT');if(g)for(let i=0;i<60;i++){const f=i%5===0;mk('line',{x1:100,y1:8,x2:100,y2:f?18:13,'stroke-width':f?1.6:.6,transform:`rotate(${i*6} 100 100)`},g)}
  $$('.clk .tks').forEach(t=>{for(let i=0;i<12;i++)mk('line',{class:'tk',x1:50,y1:8,x2:50,y2:i%3?13:17,'stroke-width':i%3?1.2:2.2,transform:`rotate(${i*30} 50 50)`},t)});
  const digs=$$('.digital'),hands=$$('[data-h]');
  const f=new Intl.DateTimeFormat('tr-TR',{hour:'2-digit',minute:'2-digit',second:'2-digit'});
  let last=-1;
  const tick=()=>{const d=new Date(),s=d.getSeconds()+(reduce?0:d.getMilliseconds()/1000),m=d.getMinutes()+s/60,h=d.getHours()%12+m/60;
    if(d.getSeconds()!==last){last=d.getSeconds();const t=f.format(d);digs.forEach(e=>{e.textContent=t})}
    hands.forEach(e=>{const k=e.dataset.h,c=e.dataset.c||'100',a=k==='h'?h*30:k==='m'?m*6:s*6;e.setAttribute('transform',`rotate(${a.toFixed(2)} ${c} ${c})`)})};
  tick();
  if(reduce)setInterval(()=>{if(!document.hidden)tick()},1000);
  else{const loop=()=>{if(!document.hidden)tick();requestAnimationFrame(loop)};requestAnimationFrame(loop)}
});

/* kaydedilenler: kartta ve saat sayfasında elmas düğme */
const paintSave=id=>$$('[data-save]').filter(b=>b.dataset.save===id).forEach(b=>{const on=saved.has(id);b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label',on?'Kaydedilenlerden çıkar':'Saati kaydet');const l=$('.svl',b);if(l)l.textContent=on?'Kaydedildi':'Saati kaydet'});
safe('save',()=>{
  $$('[data-save]').forEach(b=>{paintSave(b.dataset.save);b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();const id=b.dataset.save;if(saved.has(id))saved.delete(id);else saved.add(id);store();paintSave(id);toast(saved.has(id)?'Kaydedilenlere eklendi.':'Kaydedilenlerden çıkarıldı.');document.dispatchEvent(new CustomEvent('hm-saved'))})});
  addEventListener('storage',e=>{if(e.key!==KEY)return;try{saved=new Set(JSON.parse(e.newValue||'[]'))}catch(_){saved=new Set()}$$('[data-save]').forEach(b=>paintSave(b.dataset.save));document.dispatchEvent(new CustomEvent('hm-saved'))});
});

/* arşiv: arama, kategori, marka, mekanizma, gönderiler, kaydedilenler, sıralama */
safe('filters',()=>{
  const grid=$('#grid');if(!grid)return;
  const cards=$$('.wc',grid),raw=JSON.parse($('#ara').textContent),idx=raw.map(norm);
  const q=$('#q'),fb=$('#fBrand'),ft=$('#fType'),fs=$('#fSort'),fm=$('#fMov'),fp=$('#fPost'),fv=$('#fSaved'),svN=$('#svN'),empty=$('#empty'),kcs=$$('.kc');
  const base={q:'',k:'',b:'',t:'',s:'default',m:false,p:false,v:false};
  let st={...base},order='default';
  try{Object.assign(st,JSON.parse(sessionStorage.getItem('hm-state')||'{}'))}catch(_){}
  if(![...fb.options].some(o=>o.value===st.b))st.b='';
  if(![...ft.options].some(o=>o.value===st.t))st.t='';
  const sync=()=>{q.value=st.q;fb.value=st.b;ft.value=st.t;fs.value=st.s;fm.setAttribute('aria-pressed',String(!!st.m));fp.setAttribute('aria-pressed',String(!!st.p));fv.setAttribute('aria-pressed',String(!!st.v));kcs.forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.k===st.k)))};
  const count=()=>{const n=cards.filter(c=>saved.has(c.dataset.id)).length;svN.textContent=n?String(n):'';svN.hidden=!n};
  const keyOf={default:c=>+c.dataset.i,brand:c=>c.dataset.b,diameter:c=>c.dataset.d?+c.dataset.d:Infinity,reserve:c=>c.dataset.r?-c.dataset.r:Infinity};
  const apply=()=>{
    const qq=norm(st.q).trim();let n=0;
    cards.forEach((c,i)=>{const d=c.dataset;const ok=(!st.k||d.k===st.k)&&(!st.b||d.b===st.b)&&(!st.t||d.t===st.t)&&(!st.m||d.m==='1')&&(!st.p||d.p==='1')&&(!st.v||saved.has(d.id))&&(!qq||idx[i].includes(qq));c.hidden=!ok;if(ok)n++});
    if(order!==st.s){order=st.s;const key=keyOf[st.s]||keyOf.default;[...cards].sort((a,b)=>{const x=key(a),y=key(b);const c=typeof x==='string'?x.localeCompare(y,'tr'):(x-y);return c||(+a.dataset.i-+b.dataset.i)}).forEach(c=>grid.appendChild(c))}
    empty.hidden=n>0;
    if(!n){const none=st.v&&!cards.some(c=>saved.has(c.dataset.id));$('#emptyT').textContent=none?'Henüz kaydettiğiniz saat yok.':'Bu aramada saat bulunamadı.';$('#emptyP').textContent=none?'Kartlardaki elmasa dokunarak saat kaydedebilirsiniz; kayıtlar bu tarayıcıda durur.':'Başka bir model adı deneyin ya da süzgeçleri temizleyin.'}
    try{sessionStorage.setItem('hm-state',JSON.stringify(st))}catch(_){}
  };
  const reset=()=>{st={...base};sync();apply()};
  q.addEventListener('input',()=>{st.q=q.value;apply()});
  fb.addEventListener('change',()=>{st.b=fb.value;apply()});
  ft.addEventListener('change',()=>{st.t=ft.value;apply()});
  fs.addEventListener('change',()=>{st.s=fs.value;apply()});
  [[fm,'m'],[fp,'p'],[fv,'v']].forEach(([b,k])=>b.addEventListener('click',()=>{st[k]=!st[k];b.setAttribute('aria-pressed',String(st[k]));apply()}));
  kcs.forEach(c=>c.addEventListener('click',()=>{st.k=c.dataset.k;kcs.forEach(x=>x.setAttribute('aria-pressed',String(x===c)));apply()}));
  $('#fReset').addEventListener('click',reset);$('#emptyR').addEventListener('click',reset);
  document.addEventListener('hm-saved',()=>{count();if(st.v)apply()});
  const more=$('#fMore'),moN=$('#moN');
  const advN=()=>[st.b,st.t,st.m,st.p,st.v].filter(Boolean).length;
  const paintMore=()=>{const n=advN();moN.textContent=n?String(n):'';moN.hidden=!n};
  if(more)more.addEventListener('click',()=>{const o=$('.tools').classList.toggle('more');more.setAttribute('aria-expanded',String(o))});
  ['change','click'].forEach(ev=>$('.tools').addEventListener(ev,()=>setTimeout(paintMore,0)));
  sync();count();apply();paintMore();
  if(advN()&&more){$('.tools').classList.add('more');more.setAttribute('aria-expanded','true')}
});

/* saat sayfası: galeri, klavye okları, büyük görsel */
safe('gallery',()=>{
  const data=$('#galeri');if(!data)return;
  const items=JSON.parse(data.textContent),img=$('#gImg'),no=$('#gNo'),cap=$('#gCap'),dl=$('#gDl'),src=$('#gSrc'),th=$$('.gt button');
  let cur=0,req=0;
  const paint=i=>{const it=items[i];img.src=it.path;img.alt=it.alt;no.textContent=`${pad(i+1)} / ${pad(items.length)}`;cap.textContent=it.caption;dl.href=it.path;if(src)src.href=it.source||src.dataset.def;th.forEach((b,j)=>b.setAttribute('aria-current',String(j===i)))};
  const show=async i=>{i=(i+items.length)%items.length;if(i===cur&&img.getAttribute('src')===items[i].path)return;const t=++req;const pre=new Image();pre.src=items[i].path;try{await pre.decode()}catch(_){}if(t!==req)return;cur=i;if(!reduce){img.classList.add('fade');await new Promise(r=>setTimeout(r,170));if(t!==req)return}paint(i);requestAnimationFrame(()=>img.classList.remove('fade'))};
  th.forEach((b,j)=>b.addEventListener('click',()=>show(j)));
  $('.gm').addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();show(cur+1)}else if(e.key==='ArrowLeft'){e.preventDefault();show(cur-1)}});
  const L=$('#lbx'),LI=$('#lbxI'),LC=$('#lbxC');let back=null;
  const lshow=i=>{cur=(i+items.length)%items.length;LI.src=items[cur].path;LI.alt=items[cur].alt;LC.textContent=`${pad(cur+1)} / ${pad(items.length)} · ${items[cur].caption}`};
  const open=()=>{back=document.activeElement;lshow(cur);L.hidden=false;document.documentElement.style.overflow='hidden';$('#lbxX').focus()};
  const close=()=>{L.hidden=true;document.documentElement.style.overflow='';paint(cur);if(back)back.focus()};
  $('#gOpen').addEventListener('click',open);
  $('#lbxX').addEventListener('click',close);
  $('#lbxP').addEventListener('click',()=>lshow(cur-1));$('#lbxN').addEventListener('click',()=>lshow(cur+1));
  L.addEventListener('click',e=>{if(e.target===L)close()});
  addEventListener('keydown',e=>{if(L.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowRight')lshow(cur+1);else if(e.key==='ArrowLeft')lshow(cur-1);else if(e.key==='Tab'){const f=[...L.querySelectorAll('button:not([hidden])')];const i=f.indexOf(document.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
  if(items.length<2){$('#lbxP').hidden=true;$('#lbxN').hidden=true}
});

/* teknik bilgileri kaynağıyla birlikte kopyala */
safe('copy',()=>{
  const b=$('#kopya');if(!b)return;
  b.addEventListener('click',async()=>{const txt=b.dataset.copy;try{await navigator.clipboard.writeText(txt);toast('Teknik bilgiler ve kaynak kopyalandı.')}catch(_){const t=document.createElement('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.append(t);t.select();let ok=false;try{ok=document.execCommand('copy')}catch(_){}t.remove();toast(ok?'Teknik bilgiler kopyalandı.':'Panoya erişilemedi; tablodan seçip kopyalayabilirsiniz.')}});
});
}
