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

LOGO_NEU = open(os.path.join(SRC, 'Images/logo/neu/iveria-logo-dunkel.svg'), encoding='utf-8').read().replace('#141414', 'currentColor').replace('<svg ', '<svg class="logo-neu" ')

def build_hero_neu():
    orte = '<datalist id="hn-orte">' + ''.join(f'<option value="{o}">' for o in BW_ORTE) + '</datalist>'
    rest = index_main[index_main.index('</section>') + len('</section>'):]   # alles nach dem alten Hero
    main = HERO_NEU.replace('</form>', orte + '</form>') + rest + HERO_NEU_JS
    page("vorschau-start.html", "index", "Vorschau Startseite · Iveria Immobilien", "Vorschau des neuen Startbereichs.", main,
         preload="Images/himmel.webp", noindex=True,
         extra_head='<script>document.documentElement.classList.add("tn")</script>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&display=swap">\n<link rel="stylesheet" href="/assets/theme-neu.css?v=' + V + '">')
    f = os.path.join(OUT, 'vorschau-start.html'); h = open(f, encoding='utf-8').read()
    h = re.sub(r'(<a href="[^"]*index\.html" class="brand"[^>]*>).*?(</a>)', lambda m: m.group(1) + LOGO_NEU + m.group(2), h, flags=re.S)
    open(f, 'w', encoding='utf-8').write(h)
