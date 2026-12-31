{for(const box of document.querySelectorAll('.lab')){
  const T=JSON.parse(box.querySelector('script').textContent),out=box.querySelector('output'),s=[...box.querySelectorAll('select')];
  const F={US:{LongFast:'906.875',LongTurbo:'908.750'}};
  const check=()=>{
    const [ra,pa,rb,pb]=s.map(x=>x.value);let ok=false,m;
    if((ra==='EU'&&pa==='LongTurbo')||(rb==='EU'&&pb==='LongTurbo'))m=T.eu;
    else if(ra!==rb)m=T.region;
    else if(pa!==pb)m=ra==='US'&&F.US[pa]&&F.US[pb]?T.turbo:T.preset;
    else{ok=true;m=T.good}
    out.className=ok?'yes':'nope';out.textContent='';
    const b=document.createElement('b');b.textContent=ok?T.yes:T.no;out.append(b,m)};
  s.forEach(x=>x.addEventListener('change',check));check();
}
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
for(const root of document.querySelectorAll('.kit')){
  const D=JSON.parse(root.querySelector('script').textContent),T=D.t,A={};let C=D.lang==='en'&&document.documentElement.dataset.land==='eu'?'de':D.country;
  const panel=root.querySelector('.kpanel'),pile=root.querySelector('.pile'),label=root.querySelector('.klabel');
  const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
  const money=n=>new Intl.NumberFormat(D.lang==='en'?'en-US':'de-DE',{style:'currency',currency:C==='us'?'USD':'EUR',minimumFractionDigits:n%1?2:0}).format(n);
  const fill=s=>s.replace(/\{(70|200|400)\}/,(_,n)=>money(+n)).replace('{deck}',money(Math.round(D.items[C].deck.p))).replace('{wiki}',D.lang==='en'?'119 GB':'47 GB');
  const steps=()=>['why','what',...(A.what==='text'?['phone']:[]),'money'];
  const recipe=()=>{const {why:w,what:t,money:m}=A,stay=w!=='hike'&&w!=='road';
    if(t==='text'&&A.phone==='yes')return m==='s'?['boards',{board:2}]:m==='m'?['cards',{card:2}]:w==='home'?['cards_all',{card:2,solar:1,hdd:1}]:['cards_sun',{card:2,solar:1}];
    if(t==='text')return m==='s'?['ht_instead',{ht:1}]:m==='m'?['deck_card',{deck:1,card:1}]:stay?['decks_sun',{deck:2,solar:1}]:['decks',{deck:2}];
    if(t==='voice'){if(m==='s')return['ht',{ht:1}];
      if(w==='hike')return m==='m'?['ht_cards',{ht:1,card:2}]:['ht_sun',{ht:1,card:2,solar:1}];
      return m==='m'?['cb',{cb:1,whip:1}]:w==='play'?['cb_boards',{cb:1,whip:1,board:2}]:['cb2',{cb:2,whip:2}]}
    const dr=stay?'hdd':'rug'; // a drive that travels gets the rugged case
    return m==='s'?['old',{laptop:1,kiwix:1}]:m==='m'?['drive',{[dr]:1,laptop:1}]:C==='us'?['halow',{halow:2}]:['drive_boards',{[dr]:1,laptop:1,board:2}]};
  const NS='http://www.w3.org/2000/svg';let now='';
  const put=list=>{const k=list.join();if(k===now)return;const old=now.split(',');now=k;pile.textContent='';const n=list.length;
    list.forEach((id,i)=>{const g=document.createElementNS(NS,'g'),u=document.createElementNS(NS,'use'),x=n===1?200:200+(i-(n-1)/2)*Math.min(74,196/(n-1||1));
      g.setAttribute('transform',`translate(${x-60} ${i%2?62:40}) rotate(${n===1?6:(i-(n-1)/2)*9} 60 170)`);u.setAttribute('href','#i-'+id);if(!old.includes(id)){u.setAttribute('class','drop');u.style.animationDelay=i*.09+'s'}g.append(u);pile.append(g)})};
  const text=(a,b)=>{label.children[0].textContent=a;label.children[1].textContent=b};
  const flags=()=>{const f=el('p','kflag',T.where+' ');for(const c of['us','de']){const b=el('button','',T[c]);b.type='button';b.setAttribute('aria-pressed',c===C);b.onclick=()=>{C=c;if(self.setLand)setLand(c==='us'?'us':'eu');draw()};f.append(b)}return f};
  const prop={home:'lamp',hike:'tree',road:'wheel',town:'house',play:'tool'},hint={text:'board',voice:'ht',files:'hdd'};
  const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,base=()=>location.hash.split('~')[0]||'#';
  // answers live in the address: the phone's back button takes one answer back, and a packed can can be shared
  const keep=()=>{const v=steps().map(k=>A[k]).filter(Boolean),h=v.length?base()+'~'+v.join('-'):location.pathname+location.search+(base().length>1?base():'');try{history.pushState(null,'',h)}catch(e){}};
  const shake=()=>{const c=root.querySelector('.kcan');if(!calm&&c.animate)c.animate([{transform:'rotate(0)'},{transform:'rotate(-4deg)'},{transform:'rotate(3deg)'},{transform:'rotate(0)'}],{duration:420,delay:330})};
  const count=(e,to)=>{if(calm||!to){e.textContent=to?money(to):T.free;return}const t0=performance.now(),f=t=>{const k=Math.min(1,Math.max(0,(t-t0)/700)),v=to*(1-(1-k)**3);e.textContent=money(k<1?Math.round(v):to);if(k<1)requestAnimationFrame(f)};e.textContent=money(to);requestAnimationFrame(f)};
  const top=()=>{if(root.getBoundingClientRect().top<0)scrollTo({top:root.getBoundingClientRect().top+scrollY})};
  const draw=focus=>{const S=steps(),i=S.findIndex(k=>!A[k]);if(focus){keep();shake()}root.classList.toggle('packed',i<0);panel.textContent='';panel.append(flags());
    if(i>=0){const k=S[i],[q,o]=T.q[k];
      put([...(A.why?[prop[A.why]]:[]),...(A.what?[hint[A.what]]:[])]);text(A.why?T.name[A.why]:'?',T.step.replace('{a}',i+1).replace('{b}',A.what?S.length:4));
      const bar=el('div','kbar');for(let n=0;n<(A.what?S.length:4);n++)bar.append(el('i',n<=i?'on':''));panel.append(bar);const h=el('h2','',q);h.tabIndex=-1;panel.append(h);const w=el('div','kopts');
      for(const v in o){const b=el('button');b.type='button';b.append(el('b','',fill(o[v][0])),el('span','',o[v][1]));b.onclick=()=>{A[k]=v;draw(true)};w.append(b)}
      panel.append(w);if(i){const b=el('button','kback',T.back);b.type='button';b.onclick=()=>{delete A[S[i-1]];draw(true)};panel.append(b)}
      if(focus){h.focus({preventScroll:true});top()}return}
    const [id,items]=recipe(),[why,nope,links,serves]=T.r[id];let sum=0,ad=0;
    put([prop[A.why],...Object.keys(items)]);
    const L=el('div','klist'),h=el('h2','',T.name[A.why]);h.tabIndex=-1;L.append(h,el('p','kserve',`${T.serves}: ${serves}`));
    L.append(el('h3','',T.contains));const ul=el('ul','king');
    const di=el('p','disc',D.disc);di.hidden=true;L.append(di);
    for(const it in items){const n=items[it],d=D.items[C][it],li=el('li'),l=el('div'),nm=(C==='de'&&T.itemde[it])||T.item[it]||d.n;
      l.append(el('b','',(n>1?n+' × ':'')+nm));
      if(d){sum+=d.p*n;const a=el('a','',d.s),Z=(D.amz[C]||{})[it]||[],near=Z.filter(x=>x[1].includes(C==='us'?'amazon.com/':'amazon.de/')),z=near.length?near:Z;a.href=d.u;
        const box=el('div','shops'),row=(e,t,p)=>{e.textContent='';e.append(el('span','',t));if(p)e.append(el('b','',money(p)));box.append(e)};
        const shop=()=>{row(a,d.s,d.p);if(d.x)box.append(el('small','',T.x[d.x]));if(d.alt){const b=el('a');b.href=d.alt[1];row(b,d.alt[0],d.alt[2])}};
        if(d.first)shop();
        for(const[x,u,p]of z){const y=el('a','az');y.href=u;if(p)y.rel='sponsored nofollow';ad=1;row(y,x)}
        if(!d.first)shop();li.box=box}
      else if(it==='kiwix'){const a=el('a','','library.kiwix.org');a.href='https://library.kiwix.org';const s=el('div','shops');a.textContent='';a.append(el('span','','library.kiwix.org'),el('b','',T.free));s.append(a);li.box=s}
      li.append(l,el('span','',d?money(Math.round(d.p*n*100)/100):T.free));if(li.box)li.append(li.box);ul.append(li)}
    L.append(ul);const tot=el('p','ktot');const tb=el('b');tot.append(el('b','',T.total),tb);if(focus)count(tb,Math.round(sum*100)/100);else tb.textContent=sum?money(Math.round(sum*100)/100):T.free;L.append(tot);
    if(sum)L.append(el('p','note',T.ship+', '+D.date));
    L.append(el('h3','',T.why),el('p','',fill(why)),el('h3','',T.tip),el('p','',T.tip_[A.why][A.what==='files'?'files':A.what==='voice'||id==='ht_instead'?'voice':'mesh']),el('h3','',T.nope));
    const no=el('ul','knope');nope.forEach(x=>no.append(el('li','',fill(x))));L.append(no,el('h3','',T.read));
    const rd=el('ul','kread');links.forEach(k=>{const li=el('li'),a=el('a','',D.links[k][0]);a.href=D.links[k][1];li.append(a);rd.append(li)});L.append(rd);panel.append(L);
    di.hidden=!ad;if(ad)L.append(el('p','note',D.notice));
    panel.append(el('p','kchg',T.change));const ch=el('div','kchips');
    S.forEach(k=>{const b=el('button','',fill(T.q[k][1][A[k]][0]));b.type='button';b.setAttribute('aria-label',T.q[k][0]+' '+b.textContent);b.onclick=()=>{delete A[k];draw(true)};ch.append(b)});
    const sh=el('button','btn kshare',T.share);sh.type='button';sh.onclick=async()=>{const u=location.href;try{if(navigator.share)await navigator.share({title:T.name[A.why],url:u});else{await navigator.clipboard.writeText(u);sh.textContent=T.copied}}catch(e){if(e.name!=='AbortError')sh.textContent=u}};
    const e=el('button','kback',T.again);e.type='button';e.onclick=()=>{for(const k in A)delete A[k];draw(true)};panel.append(ch,sh,e);
    text(T.name[A.why],sum?money(Math.round(sum)):T.free);if(focus){h.focus({preventScroll:true});top()}};
  const start=()=>{const v=(location.hash.match(/~([\w-]+)$/)||['',''])[1].split('-');for(const k in A)delete A[k];for(const x of v){const k=steps().find(s=>!A[s]);if(k&&Object.hasOwn(T.q[k][1],x))A[k]=x;else break}draw()};
  addEventListener('popstate',start);addEventListener('hashchange',start);start();
}
for(const c of document.querySelectorAll('.dclock')){const [d,n]=c.querySelectorAll('b'),p=x=>String(x).padStart(2,'0');
  const f=()=>{const t=new Date(),s=(t.getHours()*3600+t.getMinutes()*60+t.getSeconds()+t.getMilliseconds()/1000)/.864|0;d.textContent=`${s/1e4|0}:${p((s/100|0)%100)}:${p(s%100)}`;n.textContent=`${p(t.getHours())}:${p(t.getMinutes())}`};f();setInterval(f,216)}

}