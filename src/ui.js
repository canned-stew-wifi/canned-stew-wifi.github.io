// search window: the index is loaded on first use, so pages stay light
for(const d of document.querySelectorAll('dialog.find')){
  const q=d.querySelector('input'),out=d.querySelector('.hits'),L=d.dataset.l,start=out.innerHTML;let sel=-1;
  const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ß/g,'ss').replace(/([aou])e/g,'$1').replace(/(\w)[-‑.](?=\w)/g,'$1').replace(/[^a-z0-9$€]+/g,' ').trim();
  const load=()=>new Promise((ok,no)=>{if(self['FIND_'+L])return ok(self['FIND_'+L]);const s=document.createElement('script');s.src=d.dataset.a+'/find-'+L+'.js';s.onload=()=>{const F=self['FIND_'+L];F.forEach(e=>{e.n=[e.t,e.x,e.z,e.b].map(v=>' '+norm(v||''))});ok(F)};s.onerror=no;document.head.append(s)});
  // filler words don't have to be in the article
  const skip=' '+norm('how much what is are the a an i do does can to for with my in of and wie viel was wo ist sind der die das den ein eine ich mit im in und man fur')+' ';
  const ask=()=>{const w=norm(q.value).split(' ').filter(Boolean),k=w.filter(x=>!skip.includes(' '+x+' '));return k.length?k:w};
  const run=async()=>{let words=ask();sel=-1;if(!words.length){out.innerHTML=start;return}
    let F;try{F=await load()}catch(e){out.textContent=d.dataset.err;return}
    if(ask().join()!==words.join())return;
    const W=[9,7,3,1],one=(e,w)=>e.n.reduce((m,h,i)=>Math.max(m,h.includes(' '+w)?W[i]+(i===1&&h.indexOf(' '+w)<12?4:0):w.length>3&&h.includes(w)?W[i]/2:0),0);
    const score=all=>F.map(e=>{const s=words.map(w=>one(e,w));return[all&&s.includes(0)?0:s.reduce((a,b)=>a+b,0),e]}).filter(x=>x[0]>0).sort((a,b)=>b[0]-a[0]);
    let r=score(true);if(!r.length)r=score(false);
    out.textContent='';
    if(!r.length){const p=document.createElement('p');p.className='none';p.textContent=d.dataset.none;out.append(p);const k=document.createElement('div');k.innerHTML=start;out.append(...k.children);return}
    for(const[,e]of r.slice(0,8)){const a=document.createElement('a'),i=new Image(),t=document.createElement('span'),b=document.createElement('b'),s=document.createElement('small');a.href=/^#/.test(e.u)?e.u:(d.dataset.a==='/assets'?(L==='de'?'/de/':'/'):'')+e.u;i.src=d.dataset.a+'/'+e.i+'-s.webp';i.alt='';b.textContent=e.t;s.textContent=e.z;t.append(b,s);a.append(i,t);out.append(a)}};
  q.addEventListener('input',run);
  d.querySelector('form').onsubmit=e=>{e.preventDefault();const a=out.querySelectorAll('a')[Math.max(sel,0)];if(a&&q.value.trim())a.click()};
  d.addEventListener('keydown',e=>{const a=[...out.querySelectorAll('a')];if(!a.length||!/^Arrow(Up|Down)$/.test(e.key))return;e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach((x,i)=>x.classList.toggle('on',i===sel));a[sel].scrollIntoView({block:'nearest'})});
  d.addEventListener('click',e=>{if(e.target===d||e.target.closest('a,.x'))d.close()});
}
const seek=()=>{const d=[...document.querySelectorAll('dialog.find')].find(x=>!x.closest('[hidden]'));if(d&&d.showModal&&!d.open){d.showModal();const q=d.querySelector('input');q.focus();q.select()}};
document.addEventListener('click',e=>{if(e.target.closest('[data-find]'))seek()});
addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)){e.preventDefault();seek()}});
// shop: the list of shelves follows you
if(self.IntersectionObserver)for(const n of document.querySelectorAll('.aisle')){const L=[...n.querySelectorAll('a')],o=new IntersectionObserver(E=>{for(const e of E)if(e.isIntersecting)for(const a of L){const on=a.hash.endsWith(e.target.id);if(on){a.setAttribute('aria-current','true');if(n.scrollWidth>n.clientWidth)n.scrollTo({left:a.offsetLeft-20,behavior:'smooth'})}else a.removeAttribute('aria-current')}},{rootMargin:'-25% 0px -65%'});n.parentNode.querySelectorAll('.shelf').forEach(s=>o.observe(s))}

// goods walking past: stops under a finger, a mouse or the keyboard, and can be swiped
for(const b of document.querySelectorAll('.belt')){if(matchMedia('(prefers-reduced-motion:reduce)').matches){b.lastElementChild.remove();continue}
  let x=0,last=0,rest=0,hold=false;const h=v=>()=>{hold=v;if(!v)rest=performance.now()+1500};
  b.addEventListener('pointerenter',h(true));b.addEventListener('pointerleave',h(false));b.addEventListener('focusin',h(true));b.addEventListener('focusout',h(false));b.addEventListener('touchstart',h(true),{passive:true});b.addEventListener('touchend',h(false));b.addEventListener('touchcancel',h(false));
  const f=t=>{const w=b.firstElementChild.offsetWidth,d=Math.min(60,t-last);last=t;if(Math.abs(b.scrollLeft-x)>2)x=b.scrollLeft;if(w&&!hold&&t>rest)x+=d*.035;if(w&&x>=w)x-=w;if(Math.abs(b.scrollLeft-x)>=.5)b.scrollLeft=x;requestAnimationFrame(f)};requestAnimationFrame(f)}

// US or European stores
self.setLand=v=>{const h=document.documentElement;if(!h.dataset.land)return;h.dataset.land=v;try{localStorage.setItem('land',v)}catch(e){}mark()};
const mark=()=>document.querySelectorAll('[data-land] [data-land]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.land===document.documentElement.dataset.land));
document.addEventListener('click',e=>{const b=e.target.closest('button[data-land]');if(!b)return;const a=b.closest('.stay')?[...document.querySelectorAll('.ware')].find(w=>w.getBoundingClientRect().bottom>130):b,y=a.getBoundingClientRect().top;setLand(b.dataset.land);scrollBy(0,a.getBoundingClientRect().top-y)});mark();
