"""Sapit come applicazione: menu delle sezioni (News, Laboratorio, Glossario, Progettazione esame), stato di accesso
e pagina di atterraggio. Inserito da inject.py in tutte le pagine; la landing solo in index.html.

- Menu delle sezioni: nella barra in alto, accanto al logo (sul telefono in una riga sotto). La voce attiva ha aria-current.
- Accesso: lo stesso profilo della classifica online (nome + password -> codice RA1 nel browser, tools/cloud.py).
  Lo stato e' in localStorage 'radar-me' ({n, s, on}). Pagina: accedi.html (tools/app_pages.py).
- Landing: in index.html, a chi non ha fatto l'accesso (e non ha scelto "Leggi senza account" in questa sessione)
  si mostra la pagina di atterraggio al posto dell'archivio. I contenuti restano pubblici: l'accesso per ora
  serve a ritrovare progressi e classifica (decisione sul blocco dei contenuti rimandata).
  Il ciclo quotidiano che aggiorna index.html (elenco ED, edx.py) non cambia.
"""
import html, json, os

SECTIONS = [  # (pagina, etichetta lunga, etichetta corta, pagine che appartengono alla sezione)
    ('index.html', 'News', 'News', ['index.html', 'edizioni/', 'argomenti.html', 'tema-']),
    ('azure-laboratorio.html', 'Laboratorio', 'Lab', ['azure-laboratorio.html', 'lab-']),
    ('glossario.html', 'Glossario', 'Glossario', ['glossario.html']),
    ('esame.html', 'Progettazione esame', 'Esame', ['esame.html', 'azure.html', 'azure-esercizi.html', 'squadre.html']),
]

HEAD = r"""<script id="app-head">(function(){try{var p=location.pathname,idx=/\/$|\/index\.html$/.test(p)&&!/\/edizioni\//.test(p);
if(!idx)return;var m=JSON.parse(localStorage.getItem('radar-me')||'{}')||{},on=!!(m.on&&m.s&&m.n);
if(/[?&]news\b/.test(location.search)){try{sessionStorage.setItem('sapit-ospite','1')}catch(e){}}
var g='';try{g=sessionStorage.getItem('sapit-ospite')||''}catch(e){}
if(!on&&!g&&!location.hash)document.documentElement.classList.add('landing-on')}catch(e){}})();</script>"""

CSS = r"""<style id="app-css">
/* menu delle sezioni */
.app-tabs{display:flex;gap:.25rem;align-items:center;flex:1;justify-content:center;min-width:0}
.app-tabs a{display:inline-flex;align-items:center;min-height:36px;padding:.3rem .85rem;border-radius:999px;color:var(--ink);text-decoration:none;font:700 .9rem var(--head,system-ui);white-space:nowrap}
.app-tabs a:hover{background:var(--soft)}
.app-tabs a[aria-current="page"]{background:var(--violet-soft);color:var(--violet-ink);box-shadow:inset 0 0 0 1.5px var(--violet)}
.app-tabs .s{display:none}
.app-acc{display:inline-flex;align-items:center;gap:.35rem;min-height:36px;padding:.3rem .8rem;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink);text-decoration:none;font:700 .82rem var(--head,system-ui);white-space:nowrap;max-width:12rem;overflow:hidden;text-overflow:ellipsis}
.app-acc:hover{border-color:var(--violet)}
.app-acc .av{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:50%;background:var(--accent);color:var(--on-accent);font-size:.75rem;flex:none}
@media (max-width:900px){.nav-top{flex-wrap:wrap}.app-tabs{order:3;flex-basis:100%;justify-content:flex-start;overflow-x:auto;padding:.15rem 0 .1rem;scrollbar-width:none}.app-tabs::-webkit-scrollbar{display:none}}
@media (max-width:520px){.app-tabs .l{display:none}.app-tabs .s{display:inline}.app-tabs a{padding:.3rem .7rem}.app-acc .nm{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
/* landing */
.landing{display:none}
html.landing-on .landing{display:block}
html.landing-on #contenuto,html.landing-on .hero,html.landing-on header.hero,html.landing-on .nav .links-row,html.landing-on .nav .links{display:none!important}
.landing .lwrap{max-width:72rem;margin:0 auto;padding:2.4rem 1.2rem 3rem}
.landing .lhero{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:2rem;align-items:center}
.landing h1{font-size:clamp(2.1rem,5.2vw,3.6rem);line-height:1.05;margin:.6rem 0 1rem;letter-spacing:-.02em}
.landing .lead{font-size:1.15rem;line-height:1.6;color:var(--muted);max-width:36rem;margin:0}
.landing .cta{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.6rem}
.landing .cta a{display:inline-flex;align-items:center;min-height:48px;padding:.55rem 1.4rem;border-radius:999px;font:700 1rem var(--head,system-ui);text-decoration:none}
.landing .cta .pri{background:var(--violet);color:var(--on-violet)!important}
.landing .cta .sec{border:1.5px solid var(--ink);color:var(--ink)}
.landing .cta a:hover{filter:brightness(1.08)}
.landing .lart{display:flex;justify-content:center}.landing .lart svg{width:min(100%,22rem);height:auto}
.landing .kick{display:inline-flex;gap:.4rem;flex-wrap:wrap}
.landing .lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,15.5rem),1fr));gap:1rem;margin-top:2.6rem}
.landing .lcard{display:flex;flex-direction:column;gap:.35rem;padding:1.2rem 1.2rem 1.1rem;border:1px solid var(--line);border-radius:18px;background:var(--surface);color:var(--ink);text-decoration:none}
.landing a.lcard:hover{border-color:var(--violet)}
.landing .lcard .ic{font-size:1.6rem;line-height:1}.landing .lcard h2{font-size:1.15rem;margin:.2rem 0 0}.landing .lcard p{margin:0;color:var(--muted);font-size:.95rem;line-height:1.5}
.landing .lcard .n{margin-top:auto;padding-top:.4rem;font-weight:700;font-size:.85rem;color:var(--violet-ink)}
.landing .lplus{margin-top:2.4rem;padding:1.2rem 1.3rem;border-radius:18px;background:var(--violet-soft)}
.landing .lplus h2{font-size:1.1rem;margin:0 0 .4rem}.landing .lplus ul{margin:0;padding-left:1.2rem;line-height:1.7}
@media (max-width:820px){.landing .lhero{grid-template-columns:1fr}.landing .lart{display:none}}
</style>"""

JS = r"""<script id="app-js">(function(){
var SEC=__SEC__,base=(window.RADAR_MENU&&RADAR_MENU.base)||'./';
function me(){try{return JSON.parse(localStorage.getItem('radar-me')||'{}')||{}}catch(e){return {}}}
function on(){var m=me();return !!(m.on&&m.s&&m.n)}
function rel(){var p=location.pathname,i=p.indexOf('/edizioni/');return i>=0?'edizioni/'+p.slice(i+10):(p.replace(/.*\//,'')||'index.html')}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function build(){var top=document.querySelector('.nav-top');if(!top||top.querySelector('.app-tabs'))return false;
  var r=rel(),land=document.documentElement.classList.contains('landing-on'),nav=document.createElement('nav');nav.className='app-tabs';nav.setAttribute('aria-label','Sezioni di Sapit');
  nav.innerHTML=SEC.map(function(s){var cur=!land&&s[3].some(function(k){return k.slice(-1)==='/'||k.slice(-1)==='-'?r.indexOf(k)===0:r===k});
    return '<a href="'+base+s[0]+(s[0]==='index.html'&&!on()?'?news':'')+'"'+(cur?' aria-current="page"':'')+'><span class="l">'+esc(s[1])+'</span><span class="s" aria-hidden="true">'+esc(s[2])+'</span>'+(s[1]!==s[2]?'':'')+'</a>'}).join('');
  nav.querySelectorAll('a').forEach(function(a,i){var s=SEC[i];if(s[1]!==s[2]){a.setAttribute('aria-label',s[1])}});
  var act=top.querySelector('.nav-actions');top.insertBefore(nav,act);
  var m=me(),acc=document.createElement('a');acc.className='app-acc';acc.href=base+'accedi.html'+(on()?'':'?next='+encodeURIComponent(r));
  if(on()){acc.innerHTML='<span class="av" aria-hidden="true">'+esc((m.n||'?').charAt(0).toUpperCase())+'</span><span class="nm">'+esc(m.n)+'</span>';acc.setAttribute('aria-label','Il tuo profilo: '+m.n)}
  else acc.innerHTML='<span class="av" aria-hidden="true">👤</span><span class="nm">Accedi</span>';
  if(act)act.insertBefore(acc,act.firstChild);return true}
function go(){if(!build()){var n=0,t=setInterval(function(){if(build()||++n>40)clearInterval(t)},50)}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>"""


def js():
    return JS.replace('__SEC__', json.dumps(SECTIONS, ensure_ascii=False))


def landing(root):
    import logo
    mp = os.path.join(root, 'tools', 'topics_menu.json')
    M = {i['u']: i for i in json.load(open(mp, encoding='utf-8'))} if os.path.exists(mp) else {}
    last = [u for u in M if u.startswith('edizioni/')]
    last = last[0] if last else 'index.html?news'
    neds = len([f for f in os.listdir(os.path.join(root, 'edizioni')) if f.endswith('.html')])
    def n(u, fb=''):
        return html.escape(M.get(u, {}).get('n') or fb)
    cards = [
        ('index.html?news', '📰', 'News', 'Ogni mattina le novità sull\'intelligenza artificiale, spiegate in italiano semplice, con mappa, audio e quiz.', '%d edizioni' % neds),
        ('azure-laboratorio.html', '🧪', 'Laboratorio', 'Sfide pratiche ogni giorno: estrai, trasforma e confronta documenti veri come in un progetto di lavoro.', n('azure-laboratorio.html', 'sfide ogni giorno')),
        ('glossario.html', '📖', 'Glossario', 'Le parole dell\'AI spiegate in una riga, con esempi e collegamenti alle notizie in cui compaiono.', n('glossario.html', 'voci')),
        ('esame.html', '🎯', 'Progettazione esame', 'Un percorso per prepararti: studia la guida, allenati in Palestra, mettiti alla prova nel Laboratorio.', n('azure-esercizi.html', 'esercizi')),
    ]
    c = ''.join('<a class="lcard" href="%s"><span class="ic" aria-hidden="true">%s</span><h2>%s</h2><p>%s</p><span class="n">%s</span></a>' % (u, i, t, d, k) for u, i, t, d, k in cards)
    return ('<section class="landing" aria-labelledby="l-title"><div class="lwrap"><div class="lhero"><div>'
            '<div class="kick"><span class="chip date">Ogni giorno alle 9</span><span class="chip">Gratis, in italiano</span></div>'
            '<h1 id="l-title">L\'intelligenza artificiale, capita davvero.</h1>'
            '<p class="lead">Sapit ti porta le notizie sull\'AI di ogni giorno e ti allena a usarla: lettura facilitata, mappe che crescono mentre leggi, esercizi e sfide pratiche. Con Sapio, il gufo che ti guida.</p>'
            '<div class="cta"><a class="pri" href="accedi.html?next=index.html">Accedi o crea il profilo</a><a class="sec" href="index.html?news">Leggi senza account</a></div>'
            '<p style="margin:.9rem 0 0;font-size:.92rem;color:var(--muted)">Ultima edizione: <a href="%s">apri la più recente</a>. Il profilo serve a ritrovare progressi e classifica su ogni dispositivo.</p>'
            '</div><div class="lart" aria-hidden="true"><svg viewBox="0 0 400 400">%s</svg></div></div>'
            '<div class="lgrid">%s</div>'
            '<div class="lplus"><h2>Pensata per leggere bene</h2><ul><li>Guida riga per riga, righe corte, testo più comodo e lettura ad alta voce.</li><li>Accessibile secondo le WCAG 2.2 AA, in chiaro e in scuro.</li><li>Tutto funziona nel browser: niente da installare.</li></ul></div>'
            '</div></section>') % (last, logo.HERO_G, c)
