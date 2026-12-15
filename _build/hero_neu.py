# Vorschau: neuer Start-Hero im Neubau-Stil (Ebenen: Himmel, Text, Gebäude, Dunst).
# Startseite im neuen Design (seit Dezember 2026 live).

HERO_NEU = '''<section class="hn" id="hn" aria-labelledby="hn-h">
  <div class="hn-stage">
    <picture class="hn-sky"><source media="(max-width:700px)" srcset="Images/himmel-m.webp"><img src="Images/himmel.webp" alt="" fetchpriority="high"></picture>
    <div class="hn-copy" id="hnCopy">
      <h1 id="hn-h" class="hn-h">Mehr als vier&nbsp;Wände.</h1>
      <p class="hn-sub" id="hnSub">Immobilienmakler für Wien und Niederösterreich. Verkaufen, kaufen, Projekte vermarkten, mit einem festen Ansprechpartner.</p>
      <form class="hn-form" id="hnForm" action="bewertung-anfragen.html" method="get" novalidate>
        <label class="sr" for="hn-ort">Bezirk oder Ort Ihrer Immobilie</label>
        <input id="hn-ort" type="text" autocomplete="off" placeholder="Bezirk oder Ort, z. B. Wien 12" list="hn-orte">
        <button type="submit">Wert ermitteln <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
      </form>
      <p class="hn-trust">Kostenlos und unverbindlich. Persönlich geprüft.</p>
    </div>
    <picture class="hn-house" id="hnHouse"><source media="(max-width:700px)" srcset="Images/neubau-haus-m.webp"><img src="Images/neubau-haus.webp" alt="Moderner Wohnneubau in der Abenddämmerung"></picture>
    <div class="hn-fill" id="hnFill" aria-hidden="true"></div>
    <div class="hn-name" id="hnName" aria-hidden="true">
      <svg viewBox="0 0 1000 300"><defs><pattern id="hnPat" patternUnits="userSpaceOnUse" x="0" y="0" width="1000" height="2000"><image id="hnPatImg" href="Images/neubau-haus.webp" x="-60" y="-40" width="1120" height="791" preserveAspectRatio="xMidYMid meet"/></pattern></defs>
        <g class="o"><path pathLength="1" d="M86.1162109375 55.83984375V245.0H51.8388671875V55.83984375Z"/><path pathLength="1" d="M172.9287109375 55.83984375 222.0595703125 204.62890625H224.0908203125L273.2216796875 55.83984375H310.7998046875L244.1494140625 245.0H202.0009765625L135.2236328125 55.83984375Z"/><path pathLength="1" d="M359.9072265625 245.0V55.83984375H483.0517578125V84.53125H394.1845703125V135.3125H476.4501953125V163.623046875H394.1845703125V216.30859375H483.5595703125V245.0Z"/><path pathLength="1" d="M542.0615234375 245.0V55.83984375H613.0283203125Q634.8642578125 55.83984375 649.654296875 63.45703125Q664.4443359375 71.07421875 672.0615234375 84.7216796875Q679.6787109375 98.369140625 679.6787109375 116.396484375Q679.6787109375 134.55078125 671.998046875 147.880859375Q664.3173828125 161.2109375 649.3369140625 168.447265625Q634.3564453125 175.68359375 612.5205078125 175.68359375H562.1201171875V147.373046875H607.8232421875Q620.6455078125 147.373046875 628.833984375 143.818359375Q637.0224609375 140.263671875 640.89453125 133.3447265625Q644.7666015625 126.42578125 644.7666015625 116.396484375Q644.7666015625 106.3671875 640.8310546875 99.1943359375Q636.8955078125 92.021484375 628.7705078125 88.2763671875Q620.6455078125 84.53125 607.6962890625 84.53125H576.3388671875V245.0ZM648.3212890625 245.0 602.4912109375 159.1796875H639.8154296875L686.6611328125 245.0Z"/><path pathLength="1" d="M769.7919921875 55.83984375V245.0H735.5146484375V55.83984375Z"/><path pathLength="1" d="M855.5888671875 245.0H818.8994140625L885.6767578125 55.83984375H927.8251953125L994.4755859375 245.0H957.9130859375L907.3857421875 94.6875H905.8623046875ZM856.8583984375 170.859375H956.5166015625V198.28125H856.8583984375Z"/></g>
      </svg>
      <p class="hn-name-sub">Immobilien</p>
    </div>
    <picture class="hn-clouds" aria-hidden="true"><source media="(max-width:700px)" srcset="Images/wolken-m.webp"><img src="Images/wolken.webp" alt=""></picture>
    <div class="hn-fade" aria-hidden="true"></div>
  </div>
</section>
'''

HERO_NEU_JS = '''<script>
(function(){
  var hn=document.getElementById('hn'); if(!hn) return;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sub=document.getElementById('hnSub');
  // Untertitel: Wörter hellen nacheinander auf
  sub.innerHTML=sub.textContent.trim().split(/\\s+/).map(function(w,i){return '<span style="--i:'+i+'">'+w+'</span>';}).join(' ');
  requestAnimationFrame(function(){ hn.classList.add('in'); });
  // Eingabe an den Bewertungs-Assistenten übergeben (ohne Daten in der URL)
  document.getElementById('hnForm').addEventListener('submit',function(e){
    e.preventDefault(); var v=document.getElementById('hn-ort').value.trim();
    try{ if(v) sessionStorage.setItem('bw-ort',v); }catch(_){}
    location.href='bewertung-anfragen.html';
  });
  if(reduce) return;
  var house=document.getElementById('hnHouse'), copy=document.getElementById('hnCopy'), sky=hn.querySelector('.hn-sky img'), ticking=false;
  var name=document.getElementById('hnName'), nsvg=name.querySelector('svg'), outl=name.querySelector('.o'), letters=[].slice.call(outl.querySelectorAll('path')), nsub=name.querySelector('.hn-name-sub'), clouds=hn.querySelector('.hn-clouds'), fade=hn.querySelector('.hn-fade'), stage=hn.querySelector('.hn-stage');
  // Füllung = dasselbe Haus, durch die Buchstaben ausgeschnitten, damit innen und außen exakt synchron laufen
  var fillL=document.getElementById('hnFill'), twin=house.cloneNode(true); twin.removeAttribute('id'); twin.querySelector('img').alt=''; fillL.appendChild(twin);
  var svgMask='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300">'+letters.map(function(l){return '<path d="'+l.getAttribute('d')+'"/>';}).join('')+'</svg>';
  var maskUrl='url("data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svgMask)+'")';
  fillL.style.webkitMaskImage=maskUrl; fillL.style.maskImage=maskUrl;
  function seg(p,a,b){ return Math.min(1,Math.max(0,(p-a)/(b-a))); }
  function po(t){ return 1-(1-t)*(1-t); }   // wie GSAP-Standard (power1.out)
  function upd(){
    ticking=false;
    // Eine Zeitachse über den ganzen Abschnitt, bis sein Ende oben aus dem Bild ist (wie FIND: start top top, end bottom top).
    var r=hn.getBoundingClientRect(), p=Math.min(1,Math.max(0,-r.top/hn.offsetHeight)), H=stage.clientHeight;
    // Durchgehend: Haus steigt und wächst, Wolken steigen, Himmel driftet. Nie Stillstand.
    var g=po(p), up=g*58, sc=1+g*.3;
    var tf='translate3d(-50%,'+(-up)+'%,0) scale('+sc+')';
    house.style.transform=tf; twin.style.transform=tf;
    sky.style.transform='translate3d(0,'+(p*8)+'vh,0) scale(1.06)';
    // Überschrift: verblasst in den ersten 15 %, rutscht über die ganze Zeit leicht weg
    var out=po(seg(p,0,.15));
    copy.style.opacity=String(1-out); copy.style.visibility=out>=1?'hidden':'visible';
    copy.style.transform='translate3d(0,'+(g*20)+'%,0) scale('+(1-g*.1)+')';
    // Name: zeichnet sich von 7 bis 49 % (bekommt den größten Teil der Strecke), Buchstabe für Buchstabe leicht versetzt
    var draw=seg(p,.07,.49);
    name.style.opacity=String(p>=.07?1:0);
    letters.forEach(function(l,i){ var t=seg(draw,i*.08,i*.08+.6); l.style.strokeDashoffset=String(1-po(t)); });
    outl.style.opacity=String(1-po(seg(p,.33,.55)));
    // Füllung: das Haus erscheint in den Buchstaben (33 bis 46 %), außen verschwindet es
    var fillA=po(seg(p,.33,.46));
    fillL.style.opacity=String(fillA); house.style.opacity=String(1-fillA);
    nsub.style.opacity=String(po(seg(p,.4,.54))); nsub.style.transform='translate3d(0,'+((1-po(seg(p,.4,.54)))*20)+'px,0)';
    var b=nsvg.getBoundingClientRect(), so=stage.getBoundingClientRect();
    var mp=(b.left-so.left)+'px '+(b.top-so.top)+'px', ms=b.width+'px '+b.height+'px';
    fillL.style.webkitMaskPosition=mp; fillL.style.maskPosition=mp; fillL.style.webkitMaskSize=ms; fillL.style.maskSize=ms;
    // Wolken: liegen über dem Hausfuß, steigen dann gleichmäßig auf und decken unten ab, wenn der nächste Abschnitt kommt
    var hr=house.getBoundingClientRect(), bankH=clouds.offsetHeight;
    var foot=hr.top-so.top+hr.height*.8, yT=Math.max(H*.45, Math.min(H-bankH*.62, foot-bankH*.5));
    var k=seg(p,.28,.78), y=yT*(1-k)+(H*.3)*k;
    clouds.style.transform='translate3d('+(-p*7)+'%,'+y+'px,0)';
  }
  // Im selben Takt wie das weiche Scrollen (Lenis über GSAP) rechnen, sonst läuft der Hero ein Bild hinterher
  var last=-1, onTicker=false;
  function tick(){ var y=window.scrollY; if(y!==last){ last=y; upd(); } }
  addEventListener('scroll',function(){ if(!onTicker && !ticking){ ticking=true; requestAnimationFrame(upd); } },{passive:true});
  addEventListener('load',function(){ if(window.gsap && gsap.ticker){ gsap.ticker.add(tick); onTicker=true; } upd(); });
  addEventListener('resize',function(){ last=-1; upd(); }); upd();
})();
</script>
'''

# Kopf/Fuß: Zeichen als SVG, Schriftzug als echter Text (wird vom Browser scharf gerendert, auch auf Bildschirmen mit niedriger Auflösung)
LOGO_NEU = ('<svg class="logo-mark" aria-hidden="true" width="24" height="18" viewBox="0 0 24 18">'
            '<path class="lm-a" d="M0.5 18V6.07Q12 -5.07 23.5 6.07V18" fill="none" stroke="currentColor" stroke-width="1"/>'
            '<path class="lm-b" d="M12 3V18" stroke="#B08D57" stroke-width="2"/></svg>'
            '<span class="logo-word">IVERIA</span>')

# Zeichnet das Zeichen für die tatsächliche Pixeldichte des Bildschirms neu: Position, Strichstärken und alle
# waagrechten/senkrechten Kanten liegen exakt auf Gerätepixeln, damit der Bogen bei 100/125/150 % und Retina scharf ist.
LOGO_JS = r"""<script>(function(){
function draw(){var d=window.devicePixelRatio||1,P=function(v){return Math.round(v*d)};
document.querySelectorAll('.brand .logo-mark').forEach(function(g){
 g.style.left=g.style.top=g.style.width=g.style.height='';g.style.position='relative';
 var r=g.getBoundingClientRect(),W=P(r.width),H=P(r.height);g.style.width=W/d+'px';g.style.height=H/d+'px';
 r=g.getBoundingClientRect();g.style.left=(P(r.left)/d-r.left)+'px';g.style.top=(P(r.top)/d-r.top)+'px';
 var k=H/(18*d),s=Math.max(1,Math.round(1.5*k*d)),b=Math.max(1,Math.round(2.4*k*d));
 var wc=(H-s/2)*56/44,L=Math.round((W-wc-s)/2),R=L+Math.round(wc+s);if((L+R-b)%2)R+=1;
 var xl=L+s/2,xr=R-s/2,ys=s/2+(H-s/2)*14/44,yc=s-ys,bl=(L+R-b)/2,yi=Math.round(s+2.4*k*d);
 g.setAttribute('viewBox','0 0 '+W+' '+H);
 var a=g.querySelector('.lm-a'),c=g.querySelector('.lm-b');
 a.setAttribute('d','M'+xl+' '+H+'V'+ys.toFixed(3)+'Q'+((xl+xr)/2)+' '+yc.toFixed(3)+' '+xr+' '+ys.toFixed(3)+'V'+H);a.style.strokeWidth=s;
 c.setAttribute('d','M'+(bl+b/2)+' '+yi+'V'+H);c.style.strokeWidth=b;});}
draw();if(document.fonts)document.fonts.ready.then(draw);addEventListener('resize',draw);addEventListener('load',draw);})();</script>"""


# Rest der Vorschau an die Hero-Sprache angleichen: helle Tagesbilder, kühles Himmelsweiß statt Schwarz,
# Himmel + Neubau als wiederkehrende Figur, Umrissschrift als Motiv.
SKYFIG = ('<div class="skyfig{cls}"><img class="sf-sky" src="Images/himmel.webp" alt="" loading="lazy">'
          '<img class="sf-house" src="Images/neubau-haus.webp" alt="{alt}" loading="lazy"><i class="sf-mist" aria-hidden="true"></i></div>')
HARMONIZE = [
    ('<div class="img"><img width="2560" height="1435" src="Images/hero-bautraeger.webp" alt="Neues Wohnprojekt in der Abenddämmerung" loading="lazy"></div>',
     '<div class="img">' + SKYFIG.format(cls='', alt='Neues Wohnhaus vor hellem Himmel') + '</div>'),
    ('src="Images/hero-bewertung.webp" alt="Gründerzeitfassade mit schmiedeeisernem Balkon"',
     'src="Images/eigentuemer-index.webp" alt="Helles Wohnzimmer in einer Neubauwohnung"'),
    ('<section class="dark pad quote">', '<section class="pad quote tn-quote" id="versprechen">'),
    ('<section class="cta dark pad">', '<section class="cta pad tn-cta">' + SKYFIG.format(cls=' cta-sky', alt='')),
    ('<div class="door"><img width="2560" height="1435" src="Images/hero-kontakt.webp" alt="Eingangsportal mit Bogentür am Abend" loading="lazy"></div>', ''),
    ('<svg class="wv-svg" viewBox="12 24 76 62" aria-hidden="true">\n        <path class="seg w1" d="M 22 80 L 22 50"/><path class="seg w3" d="M 78 80 L 78 50"/><path class="seg arch" d="M 22 50 Q 50 22 78 50"/>\n        <line class="mid" x1="50" y1="38" x2="50" y2="78"/>\n      </svg>',
     '<div class="wv-media"><img data-k="arch" src="Images/neu/ueberuns-vertrag-2.webp" alt="Handschlag nach der Vertragsunterzeichnung" loading="lazy"><img data-k="w1" src="Images/neu/verkaufen-foto-2.webp" alt="Fotografin in einer hellen Wohnung" loading="lazy"><img data-k="w3" src="Images/neu/bewertung-vorort-2.webp" alt="Maklerin mit Eigentümern in ihrer hellen Küche" loading="lazy"></div>'),
    ('<footer class="site-footer dark">', '<footer class="site-footer tn-foot">'),
]
HARMONIZE_JS = r"""<script>(function(){
var hd=document.querySelector('.site-header');if(hd)new MutationObserver(function(){if(hd.classList.contains('on-dark'))hd.classList.remove('on-dark')}).observe(hd,{attributes:true,attributeFilter:['class']});
var pl=document.querySelector('.wv-plan');if(pl){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){pl.classList.add('drawn');io.disconnect()}},{threshold:.35});io.observe(pl);
[['rm-arch','arch'],['rm-w1','w1'],['rm-w3','w3']].forEach(function(m){var r=pl.querySelector('.'+m[0]);if(r)r.addEventListener('click',function(){var b=document.querySelector('.wv-b[data-k="'+m[1]+'"]');if(b)b.click()})})}
var q=document.querySelector('#versprechen .tagline');if(!q)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches){q.style.setProperty('--q','100%');return}
var t=0;function f(){t=0;var r=q.getBoundingClientRect(),h=innerHeight,p=(h*.85-r.top)/(h*.55);p=Math.max(0,Math.min(1,p));q.style.setProperty('--q',(p*100).toFixed(1)+'%')}
addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(f)},{passive:true});addEventListener('resize',f);f();})();</script>"""

# Neue helle Bilder (Midjourney) – nur in der Vorschau
NEU_IMG = {'hero-kaufen': 'kaufen-hero-2', 'hero-kontakt': 'kontakt-hero-2', 'hero-bewertung': 'bewertung-hero-2',
           'hero-ueber-uns': 'ueberuns-hero-2', 'hero-bautraeger': 'bautraeger-hero-2', 'ansatz-bautraeger': 'bautraeger-modell-2',
           'bewertung-vor-ort': 'bewertung-vorort-2', 'leistungen-verkaufen': 'verkaufen-foto-2', 'qualifikation-ueberuns': 'ueberuns-vertrag-2',
           'bewertung-online': 'bewertung-online-2', 'hero-verkaufen': 'verkaufen-hero-2'}

def harmonize(h):
    for old, new in HARMONIZE:
        assert h.count(old) == 1, old[:60]
        h = h.replace(old, new)
    h = h.replace(' style="color:rgba(250,250,247,.6)"', ' class="muted"')
    for a, b in NEU_IMG.items():
        h = h.replace('src="Images/%s.webp"' % a, 'src="Images/neu/%s.webp"' % b)
    return h.replace('</body>', HARMONIZE_JS + '\n</body>', 1)


# Neue Bilder fest im HTML (statt erst per Skript): Datei, Alt-Text je Sprache, Bildausschnitt
NEU_ALT = {
 'kaufen-hero-2': ('Paar besichtigt eine helle, sonnige Wohnung', 'Couple viewing a bright, sunny flat', 'Пара осматривает светлую солнечную квартиру', '50% 50%'),
 'kontakt-hero-2': ('Makler telefoniert lächelnd am Fenster', 'Smiling agent on the phone by the window', 'Улыбающийся маклер говорит по телефону у окна', '50% 50%'),
 'bewertung-hero-2': ('Grundriss auf dem Tablet in einer sonnigen Altbauwohnung', 'Floor plan on a tablet in a sunny period flat', 'Планировка на планшете в солнечной квартире', '70% 50%'),
 'ueberuns-hero-2': ('Sonniger Schreibtisch mit Grundriss, Schlüsseln und Kaffee', 'Sunny desk with floor plan, keys and coffee', 'Солнечный стол с планировкой, ключами и кофе', '50% 50%'),
 'bautraeger-hero-2': ('Neues Wohnhaus im Grünen an einem sonnigen Tag', 'New residential building surrounded by greenery on a sunny day', 'Новый жилой дом среди зелени в солнечный день', '55% 50%'),
 'verkaufen-hero-2': ('Helles Wohnzimmer mit Blick über Wien', 'Bright living room overlooking Vienna', 'Светлая гостиная с видом на Вену', '50% 50%'),
 'bautraeger-modell-2': ('Architekturmodell eines Wohnbaus auf Plänen', 'Architectural model of a residential building on plans', 'Архитектурный макет жилого дома на чертежах', ''),
 'bewertung-vorort-2': ('Maklerin mit Eigentümern in ihrer hellen Küche', 'Agent with owners in their bright kitchen', 'Маклер с владельцами на их светлой кухне', ''),
 'verkaufen-foto-2': ('Fotografin in einer hellen Wohnung', 'Photographer in a bright flat', 'Фотограф в светлой квартире', ''),
 'ueberuns-vertrag-2': ('Handschlag nach der Vertragsunterzeichnung', 'Handshake after signing the contract', 'Рукопожатие после подписания договора', ''),
 'bewertung-online-2': ('Frau am Laptop am Küchentisch', 'Woman at a laptop at the kitchen table', 'Женщина с ноутбуком за кухонным столом', ''),
}

def neu_static(h, lang='de'):
    li = {'de': 0, 'en': 1, 'ru': 2}.get(lang, 0)
    def img(m):
        tag = m.group(0)
        k = re.search(r'src="(/?)Images/([a-z-]+)\.webp"', tag)
        if not k or k.group(2) not in NEU_IMG: return tag
        n = NEU_IMG[k.group(2)]; a = NEU_ALT[n]
        tag = tag.replace(k.group(0), 'src="%sImages/neu/%s.webp"' % (k.group(1), n))
        tag = re.sub(r' alt="[^"]*"', ' alt="%s"' % a[li], tag)
        tag = re.sub(r' (width|height)="\d+"', '', tag)
        if a[3]: tag = tag.replace('<img ', '<img style="object-position:%s" ' % a[3], 1)
        return tag
    h = re.sub(r'<img [^>]*>', img, h)
    for o, n in NEU_IMG.items():   # Preload des Seitenbilds mitziehen
        h = re.sub(r'(<link rel="preload" as="image" href="/?)Images/%s\.webp"' % o, r'\1Images/neu/%s.webp"' % n, h)
    h = re.sub(r'(<a [^>]*class="brand"[^>]*>).*?(</a>)', lambda m: m.group(1) + LOGO_NEU + m.group(2), h, flags=re.S)
    if lang == 'de':
        i = h.index('<body')
        h = h[:i] + h[i:].replace('<em>Wo aus vier Wänden Zuhause wird.</em>', '<em>Mehr als vier Wände.</em>')
    return h

def build_hero_neu():
    """Startseite im neuen Design. Kopf (Titel, Beschreibung, Canonical, Schema, H1) bleibt wie bei der bisherigen Startseite."""
    global FAQ_CURRENT
    orte = '<datalist id="hn-orte">' + ''.join(f'<option value="{o}">' for o in BW_ORTE) + '</datalist>'
    rest = index_main[index_main.index('</section>') + len('</section>'):]   # alles nach dem alten Hero
    hero = HERO_NEU.replace('</form>', orte + '</form>')
    # Sichtbarer Slogan ist kein H1; die H1 der Startseite bleibt unverändert (nur für Suchmaschinen/Screenreader)
    hero = re.sub(r'<h1 id="hn-h" class="hn-h">(.*?)</h1>', r'<h1 class="sr">Wo aus vier Wänden Zuhause wird.</h1><p id="hn-h" class="hn-h">\1</p>', hero, flags=re.S)
    main = hero + copy_neu(rest) + HERO_NEU_JS
    # FAQ-Schema aus den sichtbaren (neuen) Antworten
    FAQ_CURRENT[:] = [(re.sub(r'<[^>]+>', '', q), a) for q, a in re.findall(r'<summary><span class="n">\d+</span><span>(.*?)</span>.*?<div class="ans"><p>(.*?)</p>', main, flags=re.S)]
    PAGES[:] = [x for x in PAGES if x[0] != 'index.html']
    page("index.html", "index", "Iveria Immobilien · Immobilienmakler in Wien",
         "Iveria Immobilien — persönliche Immobilienvermittlung und Projektvermarktung in Wien und Niederösterreich. Wo aus vier Wänden Zuhause wird.",
         main, preload="Images/himmel.webp", wa_wait=True,
         schema=[{"@context":"https://schema.org","@type":"WebSite","@id":f"{DOMAIN}/#website","url":DOMAIN+"/","name":cfg('markenname'),"inLanguage":"de-AT","publisher":{"@id":ORG_ID}}])
    f = os.path.join(OUT, 'index.html'); h = open(f, encoding='utf-8').read()
    h = h.replace('</body>', LOGO_JS + '\n</body>', 1)
    h = neu_static(harmonize(h))
    open(f, 'w', encoding='utf-8').write(h)

# Neue Texte für die Vorschau (Ton: modern, direkt, Sie-Form). Nur hier, die echte Startseite bleibt unverändert.
COPY_NEU = [
  ('<h2 class="h-l">Klassische Maklerei mit <em>persönlicher</em> Note.</h2>', '<h2 class="h-l">Ein Makler, der mehr macht als Inserate.</h2>'),
  ('<p class="lead">Über zehn Jahre Erfahrung im österreichischen Immobilienmarkt. Die Sorgfalt eines Familienunternehmens. Und das Verständnis, dass jede Immobilie eine Geschichte ist.</p>',
   '<p class="lead">Wir verbinden ehrliche Maklerarbeit mit modernem Marketing: gute Bilder, klare Texte, Videos und digitale Werkzeuge. Damit Ihre Immobilie gesehen wird, und zwar von den richtigen Leuten.</p>'),
  ('Worauf Sie sich verlassen können:', 'Darauf können Sie sich verlassen:'),
  ('Jedes Detail wird geprüft, bevor eine Immobilie öffentlich wird.', 'Jedes Foto, jeder Text, jedes Exposé wird geprüft, bevor es online geht.'),
  ('Ehrliche Einschätzungen und klare Kosten, von Anfang an.', 'Sie wissen jederzeit, was passiert, was es kostet und wer sich gemeldet hat.'),
  ('Elf Jahre am Markt in Wien und Niederösterreich. Das Dach über allem.', 'Wir kennen den Markt in Wien und Niederösterreich und sagen Ihnen ehrlich, was geht.'),
  ('<p class="eyebrow">Aktuelle Objekte</p><h2 class="h-xl" data-split>Eine Auswahl unserer <em>Vermittlungen</em>.</h2>', '<p class="eyebrow">Objekte</p><h2 class="h-xl" data-split>Ausgewählte Objekte.</h2>'),
  ('<h2 class="h-xl" data-split>Drei Wege, <em>ein</em> Ansprechpartner.</h2></div><p>Ob Sie verkaufen, ein Projekt vermarkten oder ein Zuhause suchen: Sie haben einen festen Ansprechpartner. Keine Hotline, kein Fallmanager.</p>',
   '<h2 class="h-xl" data-split>Drei Wege, ein Ansprechpartner.</h2></div><p>Ob Sie verkaufen, kaufen oder ein Projekt vermarkten: Sie sprechen immer mit derselben Person. Keine Hotline, kein Ticketsystem.</p>'),
  ('<h3>Verkaufen &amp; <em>Vermieten</em></h3><p>Vom Erstgespräch über Bewertung und Vermarktung bis zur Schlüsselübergabe. Volle Vermarktung ohne Aufpreis. Persönlich, sorgfältig und auf Erfolgsbasis.</p>\n          <ul><li>Marktwerteinschätzung</li><li>Exposé, Fotos und Vermarktung</li><li>Besichtigungen und Verhandlung</li></ul>',
   '<h3>Verkaufen &amp; Vermieten</h3><p>Wir bewerten realistisch, fotografieren professionell, schreiben das Exposé und verhandeln für Sie. Bis zur Schlüsselübergabe, und Sie zahlen nur bei Erfolg.</p>\n          <ul><li>Realistische Bewertung</li><li>Fotos, Video und Exposé</li><li>Besichtigungen und Verhandlung</li></ul>'),
  ('<h3>Projekte vermarkten, die <em>ankommen</em>.</h3><p>Von der Konzeptphase bis zur letzten Schlüsselübergabe. Wir vermarkten komplette Wohnprojekte mit der Sorgfalt, mit der sie geplant wurden.</p>\n          <ul><li>Begleitung ab der Konzeptphase</li><li>Vermarktung kompletter Wohnprojekte</li><li>Individuelle Konditionen</li></ul>',
   '<h3>Projekte, über die man spricht.</h3><p>Vom Rohbau zum Zuhause: Projektwebsite, Visualisierungen, Social Media und Vertrieb aus einer Hand. Wir begleiten Sie ab der Planung bis zur letzten Einheit.</p>\n          <ul><li>Projektwebsite und Wohnungsfinder</li><li>Bilder, Videos und Social Media</li><li>Vertrieb bis zur Übergabe</li></ul>'),
  ('<h3>Suchen &amp; <em>Kaufen</em></h3><p>Aktuelle Objekte in Wien und Niederösterreich. Kuratiert vermittelt. Auf Wunsch auch ein persönlicher Suchauftrag, bevor Objekte öffentlich werden.</p>\n          <ul><li>Kuratierte Objekte</li><li>Persönlicher Suchauftrag</li><li>Zugang vor der Veröffentlichung</li></ul>',
   '<h3>Suchen &amp; Kaufen</h3><p>Sagen Sie uns, was Sie suchen. Wir melden uns, sobald etwas passt, oft bevor es auf den Portalen steht.</p>\n          <ul><li>Persönlicher Suchauftrag</li><li>Ausgewählte Objekte</li><li>Früher Zugang zu neuen Angeboten</li></ul>'),
  ('<p class="eyebrow">Unser Prinzip</p>\n    <p class="tagline">Ein Ansprechpartner. Vom ersten Gespräch bis zur Schlüsselübergabe.</p>',
   '<p class="eyebrow">Unser Versprechen</p>\n    <p class="tagline">Eine Person, eine Nummer. Vom ersten Gespräch bis zur Schlüsselübergabe.</p>'),
  ('<h2 class="h-xl" data-split>So einfach geht es <em>los</em>.</h2></div><p>Drei Schritte, ein fester Ansprechpartner. Sie wissen jederzeit, wo Ihre Immobilie steht.</p>',
   '<h2 class="h-xl" data-split>So einfach geht es los.</h2></div><p>Drei Schritte. Sie wissen jederzeit, wo Ihre Immobilie steht.</p>'),
  ('Kostenfrei und unverbindlich. Sie erzählen, was Sie vorhaben, wir hören zu.', 'Kostenlos und unverbindlich. Sie erzählen, was Sie vorhaben. Wir hören zu.'),
  ('Ein realistischer Marktwert und eine klare Strategie, bevor irgendetwas veröffentlicht wird.', 'Ein ehrlicher Marktwert und ein klarer Plan, bevor irgendetwas online geht.'),
  ('Vermarktung, Besichtigungen und Verhandlung. Bis zum Notartermin und zur Schlüsselübergabe.', 'Fotos, Inserate, Besichtigungen, Verhandlung. Bis zum Notartermin und zur Schlüsselübergabe.'),
  ('<h2 class="h-l" data-split>Was Sie wissen <em>sollten</em>.</h2>', '<h2 class="h-l" data-split>Gute Fragen.</h2>'),
  ('Wir nehmen weniger Mandate an, dafür betreuen wir jedes persönlich. Sie haben einen festen Ansprechpartner. Keine Hotline, kein Fallmanager. Bei jedem Termin sind wir selbst vor Ort.',
   'Wir nehmen bewusst weniger Aufträge an und betreuen jeden selbst. Bei jedem Termin sind wir persönlich vor Ort, und Sie haben eine Nummer, unter der wirklich jemand abhebt.'),
  ('<h2 data-split>Bereit, ein Zuhause zu finden. Oder <em>loszulassen</em>.</h2>\n      <p class="lead">Schreiben Sie uns kurz, was Sie planen. Wir melden uns innerhalb von 24 Stunden.</p>',
   '<h2 data-split>Erzählen Sie uns, was Sie vorhaben.</h2>\n      <p class="lead">Verkaufen, kaufen oder ein Projekt planen: Schreiben Sie uns kurz, wir melden uns innerhalb von 24 Stunden.</p>'),
]

def copy_neu(html_):
    for a, b in COPY_NEU:
        assert html_.count(a) == 1, 'Text nicht gefunden: ' + a[:60]
        html_ = html_.replace(a, b)
    return re.sub(r'<section class="stats dark pad">.*?</section>\n', '', html_, count=1, flags=re.S)   # Zahlenblock raus, bis echte Zahlen da sind
