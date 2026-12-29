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
}