# Vorschau: neuer Start-Hero im Neubau-Stil (Ebenen: Himmel, Text, Gebäude, Dunst).
# Route /vorschau-start.html, noindex, nicht in der Sitemap. Die echte Startseite bleibt unverändert.

HERO_NEU = '''<section class="hn" id="hn" aria-labelledby="hn-h">
  <div class="hn-stage">
    <picture class="hn-sky"><source media="(max-width:700px)" srcset="Images/himmel-m.webp"><img src="Images/himmel.webp" alt="" fetchpriority="high"></picture>
    <div class="hn-copy" id="hnCopy">
      <h1 id="hn-h" class="hn-h">Wo aus vier Wänden Zuhause&nbsp;wird.</h1>
      <p class="hn-sub" id="hnSub">Neubau, Bewertung und Projektmarketing. Ein Ansprechpartner für Wien und Niederösterreich.</p>
      <form class="hn-form" id="hnForm" action="bewertung-anfragen.html" method="get" novalidate>
        <label class="sr" for="hn-ort">Bezirk oder Ort Ihrer Immobilie</label>
        <input id="hn-ort" type="text" autocomplete="off" placeholder="Bezirk oder Ort, z. B. Wien 12" list="hn-orte">
        <button type="submit">Wert ermitteln <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
      </form>
      <p class="hn-trust">Kostenlos und unverbindlich. Persönlich geprüft.</p>
    </div>
    <picture class="hn-house" id="hnHouse"><source media="(max-width:700px)" srcset="Images/neubau-haus-m.webp"><img src="Images/neubau-haus.webp" alt="Moderner Wohnneubau in der Abenddämmerung"></picture>
    <div class="hn-mist" aria-hidden="true"><i></i><i></i><i></i></div>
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
  function upd(){
    ticking=false;
    var r=hn.getBoundingClientRect(), span=hn.offsetHeight-innerHeight, p=Math.min(1,Math.max(0,-r.top/Math.max(span,1)));
    house.style.transform='translate3d(-50%,'+(-p*38)+'vh,0) scale('+(1+p*.06)+')';
    copy.style.transform='translate3d(0,'+(-p*8)+'vh,0)';
    copy.style.opacity=String(Math.max(0,1-p*1.5));
    sky.style.transform='translate3d(0,'+(p*6)+'vh,0) scale(1.06)';
  }
  addEventListener('scroll',function(){ if(!ticking){ ticking=true; requestAnimationFrame(upd); } },{passive:true});
  addEventListener('resize',upd); upd();
})();
</script>
'''

def build_hero_neu():
    orte = '<datalist id="hn-orte">' + ''.join(f'<option value="{o}">' for o in BW_ORTE) + '</datalist>'
    main = HERO_NEU.replace('</form>', orte + '</form>') + '''
<section class="pad" style="min-height:60vh"><div class="wrap"><p class="eyebrow">Vorschau</p><h2 class="h-l">Hier geht die Seite weiter.</h2><p class="lead">Dieser Bereich zeigt nur, wie der neue Startbereich in die Seite übergeht. Die restlichen Abschnitte ziehen wir im gleichen Stil nach.</p></div></section>
''' + HERO_NEU_JS
    page("vorschau-start.html", "index", "Vorschau Startseite · Iveria Immobilien", "Vorschau des neuen Startbereichs.", main,
         preload="Images/himmel.webp", noindex=True,
         extra_head='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700&display=swap">\n<link rel="stylesheet" href="/assets/hero-neu.css?v=' + V + '">')
