import sys,re,html,shutil,pathlib
sys.path.insert(0,'src'); import en,de
R=pathlib.Path('.');css=open('src/style.css').read();js=open('src/lab.js').read()
W='<svg viewBox="0 0 758 920" fill="none" stroke="#fff" stroke-width="9" aria-hidden="true">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" opacity="{o}"/>' for x,y in((42,40),(718,52)) for r,o in((62,.85),(112,.5),(165,.25)))+'</svg>'
E=html.escape
def page(m,k,link,A):
    N,p=m.N,m.P[k]
    nav=''.join(f'<a class="p" href="{link(N["lang"],i)}"{" aria-current=page" if i==k else ""}>{t}</a>' for i,t in N['nav'].items())
    sw='<span class="sw">'+''.join(f'<b lang="{l}">{l.upper()}</b>' if l==N['lang'] else f'<a href="{link(l,k)}" hreflang="{l}" lang="{l}" aria-label="{M[l].N["name"]}, {"English" if l=="en" else "Deutsch"}">{l.upper()}</a>' for l in M)+'</span>'
    top=f'<div class="top"><nav class="wrap"><a class="logo" href="{link(N["lang"],"home")}">{E(N["name"])}</a>{nav}{sw}</nav></div>'
    b=p['body']
    if k!='home':
        im=f'<img src="ASSETS/{p["img"]}-{N["lang"]}.webp" alt="{p["alt"]}">' if 'img' in p else ''
        lead=f'<p>{p["lead"]}</p>' if 'lead' in p else ''
        src=''
        if p['src']: src=f'<div class="src"><h2>{"Sources" if N["lang"]=="en" else "Quellen"}</h2><ul>'+''.join(f'<li><a href="{E(u)}">{t}</a></li>' for t,u in p['src'])+'</ul></div>'
        b=f'<div class="top"><div class="wrap head"><div><h1>{p["title"]}</h1>{lead}</div>{im}</div></div><article class="wrap">{b}{src}</article>'+(m.ASK if k!='legal' else '<div style="height:50px"></div>')
    f=f'<footer><div class="wrap"><p>{N["foot"]}</p><p><a href="{link(N["lang"],"legal")}">{N["legaltitle"]}</a> &nbsp; <a href="{N["channel"][1]}">{N["channel"][0]}</a></p><p>{N["rights"]}</p></div></footer>'
    x=top+'<main>'+b.replace('WAVES',W)+'</main>'+f
    x=re.sub(r'@(buy|setup|cb|legal)\b',lambda g:link(N['lang'],g[1]) if True else '',x)
    return x.replace('ASSETS',A)
M={'en':en,'de':de}
# GitHub Pages
S=R/'docs';shutil.rmtree(S,ignore_errors=True);shutil.copytree('src/assets',S/'assets');(S/'de').mkdir()
(S/'.nojekyll').write_text('');(S/'assets/style.css').write_text(css.replace('ASSETS/',''));(S/'assets/lab.js').write_text('{'+js+'}')
for l,m in M.items():
    up='' if l=='en' else '../'
    def link(L,k,l=l,up=up): return (up if L=='en' else ('de/' if l=='en' else ''))+M[L].N['files'][k]
    for k,p in m.P.items():
        t=p['title'] if k=='home' else p['title']+' | '+m.N['name']
        d=f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(p["desc"])}"><meta name="robots" content="noindex"><link rel="alternate" hreflang="{m.N["other"]}" href="{link(m.N["other"],k)}"><link rel="icon" href="{up}assets/can-{l}.webp"><link rel="stylesheet" href="{up}assets/style.css"></head><body>{page(m,k,link,up+"assets")}<script src="{up}assets/lab.js"></script></body></html>'
        ((S/'de' if l=='de' else S)/m.N['files'][k]).write_text(d)
# preview: one page, views by hash
V=R/'preview';shutil.rmtree(V,ignore_errors=True);shutil.copytree('src/assets',V/'assets')
hl=lambda L,k:f'#{L}-{k}'
v=''.join(f'<div class="view" id="v-{l}-{k}" lang="{l}"{"" if (l,k)==("en","home") else " hidden"}>{page(m,k,hl,"assets")}</div>' for l,m in M.items() for k in m.P)
nav="const show=()=>{const e=document.getElementById('v-'+location.hash.slice(1))||document.getElementById('v-en-home');document.querySelectorAll('.view').forEach(x=>x.hidden=x!==e);document.documentElement.lang=e.lang;scrollTo(0,0)};addEventListener('hashchange',show);show();"
(V/'index.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Canned Stew &amp; Wi-Fi guides</title><meta name="claude:search" content="Draft of a two-language guide website, English and German, about off-grid mesh radios: what to buy, how to set up Meshtastic, and CB radio versus mesh. Orange pages with a stew can and antennas; includes a small tester that shows whether two nodes hear each other."><style>{css.replace("ASSETS","assets")}</style></head><body>{v}<script>{{{js}{nav}}}</script></body></html>')
