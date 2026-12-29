import sys,re,html,json,shutil,pathlib
sys.path.insert(0,'src'); import en,de,kit
from stories import S as ST
from settings import links as amz,EU,US,NOTICE,PRICE,BANDS
from art import SPRITE,CAN
R=pathlib.Path('.');css=open('src/style.css').read();js=open('src/lab.js').read()+open('src/kit.js').read()
E=html.escape
M={'en':en,'de':de}
# feed order; buy, setup and cb live in en.py/de.py, the rest in stories.py
FEED=['tdeck','ask','gps','power','cb','hdd','week','law','mesh','orbit','rugged','clock','core','manet','cell','fido','ret','oct','battery','setup','buy']
TOPIC=dict(cb='radio',setup='radio',buy='radio')
TEASE=dict(en=dict(cb='A truck, a hill, a cabin and a city block each give a different answer.',setup='Antenna, firmware, region, preset. Miss the last one and your node sits in silence.',buy='One that works out of the packet, one for people who like to tinker, and one that needs no phone.'),
 de=dict(cb='Lkw, Hügel, Wochenendhaus und Häuserblock geben jeweils eine andere Antwort.',setup='Antenne, Firmware, Region, Preset. Vergisst du das Letzte, sitzt dein Knoten in der Stille.',buy='Eins, das sofort läuft, eins zum Basteln und eins, das gar kein Handy braucht.'))
VID=dict(cb=('nsl851jIYT0','sjsfmvMl3FM'))
for k,v in ST.items():
    TOPIC[k]=v['topic'];VID[k]=v['vid']
    for i,l in enumerate(M):
        f,t,z,lead,b=v[l];M[l].N['files'][k]=f;TEASE[l][k]=z
        M[l].P[k]=dict(title=t,desc=z,img=v['img'],alt='',lead=lead,body=b,src=[(s[i],s[2] if isinstance(s[2],str) else s[2][l]) for s in v['src']])
DC=dict(en='<div class="dclock"><div><span>In Paris, 1794</span><b></b></div><div><span>On your watch</span><b></b></div></div>',de='<div class="dclock"><div><span>In Paris, 1794</span><b></b></div><div><span>Auf deiner Uhr</span><b></b></div></div>')
KP=dict(en=dict(title='Pack your can',desc='Four questions and you get an off-grid kit with prices, shops and an honest list of what it cannot do.'),de=dict(title='Pack deine Dose',desc='Vier Fragen, und du bekommst eine Ausrüstung mit Preisen, Shops und einer ehrlichen Liste, was sie nicht kann.'))
for l in M: M[l].P['kit']=dict(KP[l],body='',src=[])
# in texts: AMZ(card) right before another shop's link, because Amazon always comes first, AMZB(card) in brackets, AMZP(card) in brackets as an example, AMZLI(card) as list items,
# AMZNOTE = whose prices these are, AMZBANDS = the same plus "take the link for where you live"
def ads(l,x):
    a=lambda i:[f'<a{" rel=\"sponsored nofollow\"" if ad else ""} href="{u}">{t}</a>' for t,u,ad in amz(l,i)]
    eg=dict(en='like this one: ',de='zum Beispiel diese: ')[l]
    x=re.sub(r'AMZLI\((\w+)\)',lambda g:''.join(f'<li>{y}</li>' for y in a(g[1])),x)
    x=re.sub(r'AMZP\((\w+)\)',lambda g:f' ({eg}{", ".join(a(g[1]))})',x)
    x=re.sub(r'AMZL\((\w+)\)',lambda g:', '.join(a(g[1])),x)
    x=re.sub(r'AMZB\((\w+)\)',lambda g:f' ({", ".join(a(g[1]))})',x)
    x=re.sub(r'AMZ\((\w+)\)',lambda g:''.join(y+', ' for y in a(g[1])),x)
    return x.replace('AMZBANDS',PRICE[l]+BANDS[l]).replace('AMZNOTE',PRICE[l])
def card(m,k,link,h='h2'):
    l=m.N['lang'];p=m.P[k]
    return f'<a class="card" data-t="{TOPIC[k]}" href="{link(l,k)}"><img src="ASSETS/{p["img"]}-{l}.webp" alt="" loading="lazy"><{h}>{p["title"]}</{h}><p>{TEASE[l][k]}</p></a>'
def home(m,link):
    N=m.N;l=N['lang'];k=FEED[0];p=m.P[k]
    w=kit.T[l]['q']['why'][1]
    chips=''.join(f'<a href="@kit~{i}">{v[0]}</a>' for i,v in w.items())
    band=f'<section class="band"><img src="ASSETS/can-{l}.webp" width="758" height="920" alt=""><div><h2>{N["kit"][0]}</h2><p>{N["kit"][1]}</p><p class="bq">{kit.T[l]["q"]["why"][0]}</p><div class="chips">{chips}</div></div></section>'
    cs=[card(m,x,link) for x in FEED[1:]]
    fl=f'<div class="filters"><button type="button" value="" aria-pressed="true">{N["all"]}</button>'+''.join(f'<button type="button" value="{a}" aria-pressed="false">{b}</button>' for a,b in N['topics'].items())+'</div>'
    return f'<div class="top"><div class="wrap"><h1 class="tag">{N["h1"]}</h1><a class="lead" href="{link(l,k)}"><div><h2>{p["title"]}</h2><p>{TEASE[l][k]}</p><span class="btn">{N["read"]}</span></div><img src="ASSETS/{p["img"]}-{l}.webp" alt=""></a></div></div><div class="wrap home">{fl}<div class="feed">{"".join(cs[:6])}{band}{"".join(cs[6:])}</div></div>'+m.ASK
def kitpage(m,link):
    N=m.N;l=N['lang'];T=kit.T[l];used={x for r in T['r'].values() for x in r[2]}
    d=dict(lang=l,country='us' if l=='en' else 'de',t=T,items=kit.ITEMS,date=m.D,amz={c:{i:amz(l,i) for i in {**EU,**US}} for c in(['us','de'] if l=='en' else ['de'])},notice=PRICE[l]+BANDS[l]+' '+NOTICE[l],links={x:[m.P[x]['title'],link(l,x)] for x in used})
    return f'<div class="top kit"><div class="wrap"><div class="kleft">{CAN}<div class="klabel" aria-hidden="true"><b></b><span></span></div></div><div class="kpanel" aria-live="polite"></div><script type="application/json">{json.dumps(d,ensure_ascii=False).replace("</","<\\/")}</script></div></div>'
def page(m,k,link,A,docs):
    N,p=m.N,m.P[k];l=N['lang']
    nav=''.join(f'<a class="p" href="{link(l,i)}"{" aria-current=page" if i==k else ""}>{t}</a>' for i,t in N['nav'].items())
    sw='<span class="sw">'+''.join(f'<b lang="{x}">{x.upper()}</b>' if x==l else f'<a href="{link(x,k)}" hreflang="{x}" lang="{x}" aria-label="{M[x].N["name"]}, {"English" if x=="en" else "Deutsch"}">{x.upper()}</a>' for x in M)+'</span>'
    yt=f'<a class="yt" href="{N["channel"][1]}"><svg viewBox="0 0 28 20" width="28" height="20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#1a1720"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>{N["channel"][0]}</a>'
    top=f'<div class="top"><nav class="wrap"><a class="logo" href="{link(l,"home")}">{E(N["name"])}</a>{nav}{yt}{sw}</nav></div>'
    if k=='home': b=home(m,link)
    elif k=='kit': b=kitpage(m,link)
    else:
        im=f'<img src="ASSETS/{p["img"]}-{l}.webp" alt="{p["alt"]}">' if 'img' in p else ''
        lead=f'<p>{p["lead"]}</p>' if 'lead' in p else ''
        v=VID.get(k,('',''))[list(M).index(l)]
        vid=f'<p><a class="btn" href="https://www.youtube.com/watch?v={v}">{N["watch"]}</a></p>' if v and k in ST else ''
        src=f'<div class="src"><h2>{N["src"]}</h2><ul>'+''.join(f'<li><a href="{E(u)}">{t}</a></li>' for t,u in p['src'])+'</ul></div>' if p['src'] else ''
        nx=''
        if k in FEED:
            same=[x for x in FEED if TOPIC[x]==TOPIC[k]];i=same.index(k);o=[x for x in FEED if TOPIC[x]!=TOPIC[k]]
            nx=f'<section class="wrap more"><h2>{N["next"]}</h2><div class="feed">'+''.join(card(m,x,link,'h3') for x in[same[(i+1)%len(same)],same[(i+2)%len(same)],o[FEED.index(k)%len(o)]])+'</div></section>'
        b=f'<div class="top"><div class="wrap head"><div><h1>{p["title"]}</h1>{lead}</div>{im}</div></div><article class="wrap">{p["body"].replace("DCLOCK",DC[l])}{vid}{src}</article>'+(nx+m.ASK if k!='legal' else '<div style="height:50px"></div>')
    foot=NOTICE[l]
    f=f'<footer><div class="wrap"><p>{foot}</p><p><a href="{link(l,"legal")}">{N["legaltitle"]}</a> &nbsp; <a href="{N["channel"][1]}">{N["channel"][0]}</a></p><p>{N["rights"]}</p></div></footer>'
    x=top+'<main>'+b+'</main>'+f
    keys='|'.join(sorted(m.N['files'],key=len,reverse=True))
    x=re.sub(rf'@({keys})(~\w+)?(?=")',lambda g:link(l,g[1])+(('#' if docs and g[2] else '')+(g[2] or '')),x)
    x=ads(l,x)
    return x.replace('ASSETS',A)
# GitHub Pages
SITE='https://canned-stew-wifi.github.io/'
url=lambda l,k:SITE+('de/' if l=='de' else '')+('' if k=='home' else M[l].N['files'][k])
S=R/'docs';shutil.rmtree(S,ignore_errors=True);shutil.copytree('src/assets',S/'assets');(S/'de').mkdir()
(S/'.nojekyll').write_text('');(S/'assets/style.css').write_text(css.replace('ASSETS/',''));(S/'assets/site.js').write_text('{'+js+'}')
for l,m in M.items():
    up='' if l=='en' else '../'
    def link(L,k,l=l,up=up): return (up if L=='en' else ('de/' if l=='en' else ''))+M[L].N['files'][k]
    for k,p in m.P.items():
        t=p['title'] if k=='home' else p['title']+' | '+m.N['name']
        d=f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(p["desc"])}"><link rel="canonical" href="{url(l,k)}"><link rel="alternate" hreflang="en" href="{url("en",k)}"><link rel="alternate" hreflang="de" href="{url("de",k)}"><meta property="og:title" content="{E(p["title"])}"><meta property="og:description" content="{E(p["desc"])}"><meta property="og:image" content="{SITE}assets/{p.get("img","can")}-{l}.webp"><link rel="icon" href="{up}assets/can-{l}.webp"><link rel="stylesheet" href="{up}assets/style.css"></head><body>{SPRITE if k=="kit" else ""}{page(m,k,link,up+"assets",True)}<script src="{up}assets/site.js"></script></body></html>'
        ((S/'de' if l=='de' else S)/m.N['files'][k]).write_text(d)
# preview: one page, views by hash (#en-kit~home = kit with the first answer given)
V=R/'preview';shutil.rmtree(V,ignore_errors=True);shutil.copytree('src/assets',V/'assets')
hl=lambda L,k:f'#{L}-{k}'
v=''.join(f'<div class="view" id="v-{l}-{k}" lang="{l}"{"" if (l,k)==("en","home") else " hidden"}>{page(m,k,hl,"assets",False)}</div>' for l,m in M.items() for k in m.P)
nav="const show=()=>{const e=document.getElementById('v-'+location.hash.slice(1).split('~')[0])||document.getElementById('v-en-home');document.querySelectorAll('.view').forEach(x=>x.hidden=x!==e);document.documentElement.lang=e.lang;scrollTo(0,0)};addEventListener('hashchange',show);show();"
(V/'index.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Canned Stew &amp; Wi-Fi</title><meta name="claude:search" content="Draft of a two-language article website, English and German, for a YouTube channel about off-grid radio, being prepared and odd true stories. Orange front page with a feed of articles, plus an interactive kit builder where a stew can fills up as you answer four questions."><style>{css.replace("ASSETS","assets")}</style></head><body>{SPRITE}{v}<script>{{{js}{nav}}}</script></body></html>')
