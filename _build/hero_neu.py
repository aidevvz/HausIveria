# Vorschau: neuer Start-Hero im Neubau-Stil (Ebenen: Himmel, Text, Gebäude, Dunst).
# Route /vorschau-start.html, noindex, nicht in der Sitemap. Die echte Startseite bleibt unverändert.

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
    <div class="hn-name" id="hnName" aria-hidden="true">
      <svg viewBox="0 0 1000 300"><defs><pattern id="hnPat" patternUnits="userSpaceOnUse" x="0" y="0" width="1000" height="300"><image href="Images/neubau-fassade.webp" x="0" y="-20" width="1000" height="340" preserveAspectRatio="xMidYMid slice"/></pattern></defs>
        <text class="f" x="517" y="245" text-anchor="middle" fill="url(#hnPat)">IVERIA</text>
        <text class="o" x="517" y="245" text-anchor="middle">IVERIA</text>
      </svg>
      <p class="hn-name-sub">Immobilien</p>
    </div>
    <div class="hn-mist" aria-hidden="true"><i></i><i></i><i></i></div>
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
  var name=document.getElementById('hnName'), outl=name.querySelector('.o'), fill=name.querySelector('.f'), nsub=name.querySelector('.hn-name-sub'), mist=hn.querySelector('.hn-mist'), fade=hn.querySelector('.hn-fade');
  function seg(p,a,b){ return Math.min(1,Math.max(0,(p-a)/(b-a))); }
  function upd(){
    ticking=false;
    var r=hn.getBoundingClientRect(), span=hn.offsetHeight-innerHeight, p=Math.min(1,Math.max(0,-r.top/Math.max(span,1)));
    var rise=seg(p,0,.32), draw=seg(p,.22,.5), swap=seg(p,.45,.66), cloud=seg(p,.66,1);
    house.style.transform='translate3d(-50%,'+(-rise*38)+'vh,0) scale('+(1+rise*.06)+')';
    house.style.opacity=String(1-swap);
    copy.style.transform='translate3d(0,'+(-rise*8)+'vh,0)';
    copy.style.opacity=String(Math.max(0,1-rise*2.2));
    sky.style.transform='translate3d(0,'+(p*6)+'vh,0) scale(1.06)';
    name.style.opacity=String(draw>0?1:0);
    outl.style.strokeDashoffset=String(1600*(1-draw));
    outl.style.opacity=String(1-swap*.9);
    fill.style.opacity=String(swap);
    nsub.style.opacity=String(swap); nsub.style.transform='translate3d(0,'+((1-swap)*20)+'px,0)';
    name.style.transform='translate3d(-50%,'+(-cloud*6)+'vh,0)';
    mist.style.transform='translate3d(0,'+(-cloud*30)+'vh,0) scale('+(1+cloud*.6)+')';
    mist.style.opacity=String(.75+cloud*.25);
    fade.style.opacity=String(seg(p,.8,1));
  }
  addEventListener('scroll',function(){ if(!ticking){ ticking=true; requestAnimationFrame(upd); } },{passive:true});
  addEventListener('resize',upd); upd();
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
     '<svg class="wv-plan" viewBox="0 0 640 440" role="img" aria-label="Grundriss einer Wohnung, jeder Raum steht für einen unserer Werte"><rect class="rm rm-arch" x="20" y="20" width="360" height="280"/><rect class="rm rm-w1" x="380" y="20" width="240" height="220"/><rect class="rm rm-w3" x="380" y="240" width="240" height="180"/><path class="ln wall" pathLength="1" d="M20 20H80"/><path class="ln wall" pathLength="1" d="M200 20H430"/><path class="ln wall" pathLength="1" d="M560 20H620V290"/><path class="ln wall" pathLength="1" d="M620 380V420H140"/><path class="ln wall" pathLength="1" d="M80 420H20V210"/><path class="ln wall" pathLength="1" d="M20 110V20"/><path class="ln win" pathLength="1" d="M80 17H200M80 23H200"/><path class="ln win" pathLength="1" d="M430 17H560M430 23H560"/><path class="ln win" pathLength="1" d="M17 110V210M23 110V210"/><path class="ln win" pathLength="1" d="M617 290V380M623 290V380"/><path class="ln iw" pathLength="1" d="M380 20V150"/><path class="ln iw" pathLength="1" d="M380 200V300"/><path class="ln iw" pathLength="1" d="M380 350V420"/><path class="ln iw" pathLength="1" d="M380 240H620"/><path class="ln iw" pathLength="1" d="M20 300H220"/><path class="ln iw" pathLength="1" d="M280 300H380"/><path class="ln sw" pathLength="1" d="M380.0 150.0A50 50 0 0 1 423.3 175.0"/><path class="ln leaf" pathLength="1" d="M380 200L423.3 175.0"/><path class="ln sw" pathLength="1" d="M380.0 300.0A50 50 0 0 1 423.3 325.0"/><path class="ln leaf" pathLength="1" d="M380 350L423.3 325.0"/><path class="ln sw br" pathLength="1" d="M80.0 420.0A60 60 0 0 1 105.6 370.9"/><path class="ln leaf br" pathLength="1" d="M140 420L105.6 370.9"/><text class="lb lb-arch" x="200" y="168" text-anchor="middle">Erfahrung</text><text class="lb lb-w1" x="500" y="138" text-anchor="middle">Sorgfalt</text><text class="lb lb-w3" x="500" y="338" text-anchor="middle">Transparenz</text></svg>'),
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

def harmonize(h):
    for old, new in HARMONIZE:
        assert h.count(old) == 1, old[:60]
        h = h.replace(old, new)
    h = h.replace(' style="color:rgba(250,250,247,.6)"', ' class="muted"')
    return h.replace('</body>', HARMONIZE_JS + '\n</body>', 1)

def build_hero_neu():
    orte = '<datalist id="hn-orte">' + ''.join(f'<option value="{o}">' for o in BW_ORTE) + '</datalist>'
    rest = index_main[index_main.index('</section>') + len('</section>'):]   # alles nach dem alten Hero
    main = HERO_NEU.replace('</form>', orte + '</form>') + copy_neu(rest) + HERO_NEU_JS
    page("vorschau-start.html", "index", "Vorschau Startseite · Iveria Immobilien", "Vorschau des neuen Startbereichs.", main,
         preload="Images/himmel.webp", noindex=True,
         extra_head='<script>document.documentElement.classList.add("tn");if(/serif/.test(location.search))document.documentElement.classList.add("tn-serif")</script>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&display=swap">\n<link rel="stylesheet" href="/assets/theme-neu.css?v=' + V + '">')
    f = os.path.join(OUT, 'vorschau-start.html'); h = open(f, encoding='utf-8').read()
    h = re.sub(r'(<a href="[^"]*index\.html" class="brand"[^>]*>).*?(</a>)', lambda m: m.group(1) + LOGO_NEU + '<img class="logo-alt" src="Images/logo/iveria-logo-ohne-zusatz-dunkel.svg" alt="Iveria" width="396" height="64">' + m.group(2), h, flags=re.S)
    h = h.replace('Wo aus vier Wänden Zuhause wird.', 'Mehr als vier Wände.')
    h = h.replace('</body>', LOGO_JS + '\n</body>', 1)
    h = harmonize(h)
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
