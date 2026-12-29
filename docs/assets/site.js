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
for(const root of document.querySelectorAll('.kit')){
  const D=JSON.parse(root.querySelector('script').textContent),T=D.t,A={};let C=D.country;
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
    return m==='s'?['old',{laptop:1,kiwix:1}]:m==='m'?['drive',{hdd:1,laptop:1}]:C==='us'?['halow',{halow:2}]:['drive_boards',{hdd:1,laptop:1,board:2}]};
  const NS='http://www.w3.org/2000/svg';let now='';
  const put=list=>{const k=list.join();if(k===now)return;const old=now.split(',');now=k;pile.textContent='';const n=list.length;
    list.forEach((id,i)=>{const g=document.createElementNS(NS,'g'),u=document.createElementNS(NS,'use'),x=n===1?200:200+(i-(n-1)/2)*Math.min(74,196/(n-1||1));
      g.setAttribute('transform',`translate(${x-60} ${i%2?62:40}) rotate(${n===1?6:(i-(n-1)/2)*9} 60 170)`);u.setAttribute('href','#i-'+id);if(!old.includes(id)){u.setAttribute('class','drop');u.style.animationDelay=i*.09+'s'}g.append(u);pile.append(g)})};
  const text=(a,b)=>{label.children[0].textContent=a;label.children[1].textContent=b};
  const flags=()=>{const f=el('p','kflag',T.where+' ');for(const c of['us','de']){const b=el('button','',T[c]);b.type='button';b.setAttribute('aria-pressed',c===C);b.onclick=()=>{C=c;draw()};f.append(b)}return f};
  const prop={home:'lamp',hike:'tree',road:'wheel',town:'house',play:'tool'},hint={text:'board',voice:'ht',files:'hdd'};
  const draw=focus=>{const S=steps(),i=S.findIndex(k=>!A[k]);panel.textContent='';panel.append(flags());
    if(i>=0){const k=S[i],[q,o]=T.q[k];
      put([...(A.why?[prop[A.why]]:[]),...(A.what?[hint[A.what]]:[])]);text(A.why?T.name[A.why]:'?',T.step.replace('{a}',i+1).replace('{b}',A.what?S.length:4));
      const h=el('h2','',q);h.tabIndex=-1;panel.append(h);const w=el('div','kopts');
      for(const v in o){const b=el('button');b.type='button';b.append(el('b','',fill(o[v][0])),el('span','',o[v][1]));b.onclick=()=>{A[k]=v;draw(true)};w.append(b)}
      panel.append(w);if(i){const b=el('button','kback',T.back);b.type='button';b.onclick=()=>{delete A[S[i-1]];draw(true)};panel.append(b)}
      if(focus)h.focus({preventScroll:true});return}
    const [id,items]=recipe(),[why,nope,links,serves]=T.r[id];let sum=0,ad=0;
    put([prop[A.why],...Object.keys(items)]);
    const L=el('div','klist'),h=el('h2','',T.name[A.why]);h.tabIndex=-1;L.append(h,el('p','kserve',`${T.serves}: ${serves}`));
    L.append(el('h3','',T.contains));const ul=el('ul','king');
    for(const it in items){const n=items[it],d=D.items[C][it],li=el('li'),l=el('div'),nm=(C==='de'&&T.itemde[it])||T.item[it]||d.n;
      l.append(el('b','',(n>1?n+' × ':'')+nm));
      if(d){sum+=d.p*n;const a=el('a','',d.s),z=(D.amz[C]||{})[it]||[];a.href=d.u;
        const shop=()=>{l.append(el('br'),a,', '+money(d.p));if(d.x)l.append(el('small','',' '+T.x[d.x]));if(d.alt){const b=el('a','',d.alt[0]);b.href=d.alt[1];l.append(el('br'),b,', '+money(d.alt[2]))}};
        if(d.first)shop();
        for(const[x,u,p]of z){const y=el('a','',x);y.href=u;if(p)y.rel='sponsored nofollow';ad=1;l.append(el('br'),y)}
        if(!d.first)shop()}
      else if(it==='kiwix'){const a=el('a','','library.kiwix.org');a.href='https://library.kiwix.org';l.append(el('br'),a)}
      li.append(l,el('span','',d?money(Math.round(d.p*n*100)/100):T.free));ul.append(li)}
    L.append(ul);const tot=el('p','ktot');tot.append(el('b','',T.total),el('b','',sum?money(Math.round(sum*100)/100):T.free));L.append(tot);
    if(sum)L.append(el('p','note',T.ship+', '+D.date));
    L.append(el('h3','',T.why),el('p','',fill(why)),el('h3','',T.tip),el('p','',T.tip_[A.why][A.what==='files'?'files':A.what==='voice'||id==='ht_instead'?'voice':'mesh']),el('h3','',T.nope));
    const no=el('ul','knope');nope.forEach(x=>no.append(el('li','',fill(x))));L.append(no,el('h3','',T.read));
    const rd=el('ul','kread');links.forEach(k=>{const li=el('li'),a=el('a','',D.links[k][0]);a.href=D.links[k][1];li.append(a);rd.append(li)});L.append(rd);panel.append(L);
    if(ad)L.append(el('p','note',D.notice));
    panel.append(el('p','kchg',T.change));const ch=el('div','kchips');
    S.forEach(k=>{const b=el('button','',fill(T.q[k][1][A[k]][0]));b.type='button';b.setAttribute('aria-label',T.q[k][0]+' '+b.textContent);b.onclick=()=>{delete A[k];draw(true)};ch.append(b)});
    const e=el('button','kback',T.again);e.type='button';e.onclick=()=>{for(const k in A)delete A[k];draw(true)};panel.append(ch,e);
    text(T.name[A.why],sum?money(Math.round(sum)):T.free);if(focus)h.focus({preventScroll:true});
    if(focus&&panel.getBoundingClientRect().top<0)panel.scrollIntoView({block:'start'})};
  const start=()=>{const m=location.hash.match(/~(\w+)$/);if(m&&T.q.why[1][m[1]]){for(const k in A)delete A[k];A.why=m[1]}draw()};
  addEventListener('hashchange',start);start();
}
for(const c of document.querySelectorAll('.dclock')){const [d,n]=c.querySelectorAll('b'),p=x=>String(x).padStart(2,'0');
  const f=()=>{const t=new Date(),s=(t.getHours()*3600+t.getMinutes()*60+t.getSeconds()+t.getMilliseconds()/1000)/.864|0;d.textContent=`${s/1e4|0}:${p((s/100|0)%100)}:${p(s%100)}`;n.textContent=`${p(t.getHours())}:${p(t.getMinutes())}`};f();setInterval(f,216)}
for(const f of document.querySelectorAll('.filters'))f.onclick=e=>{const b=e.target.closest('button');if(!b)return;f.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));f.parentNode.querySelectorAll('.card').forEach(c=>c.hidden=!!b.value&&c.dataset.t!==b.value)};
}