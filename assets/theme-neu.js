/* Neues Design als Vorschau auf allen Seiten (nur aktiv, wenn html.tn gesetzt ist) */
(function(){
var d=document;
var LOGO='<svg class="logo-mark" aria-hidden="true" width="24" height="18" viewBox="0 0 24 18"><path class="lm-a" d="M0.5 18V6.07Q12 -5.07 23.5 6.07V18" fill="none" stroke="currentColor" stroke-width="1"/><path class="lm-b" d="M12 3V18" stroke="#B08D57" stroke-width="2"/></svg><span class="logo-word">IVERIA</span>';
var SKY='<div class="skyfig cta-sky"><img class="sf-sky" src="/Images/himmel.webp" alt="" loading="lazy"><img class="sf-house" src="/Images/neubau-haus.webp" alt="" loading="lazy"><i class="sf-mist" aria-hidden="true"></i></div>';
/* Neue helle Bilder (nur Vorschau) */
var NEU={'hero-kaufen':['kaufen-hero','Paar am Fenster einer hellen, leeren Wohnung'],'hero-kontakt':['kontakt-hero','Makler telefoniert am Fenster'],
 'hero-bewertung':['bewertung-hero','Grundriss auf dem Tablet in einer hellen Altbauwohnung'],'hero-ueber-uns':['ueberuns-hero','Schreibtisch mit Plänen, Schlüsseln und Kaffee'],
 'hero-bautraeger':['bautraeger-hero','Neues Wohnhaus an einem hellen Tag'],'ansatz-bautraeger':['bautraeger-modell','Architekturmodell eines Wohnbaus auf Plänen'],
 'bewertung-vor-ort':['bewertung-vorort','Eigentümer in ihrer hellen Küche'],'leistungen-verkaufen':['verkaufen-foto','Fotograf in einer hellen Wohnung'],
 'qualifikation-ueberuns':['ueberuns-vertrag','Unterschrift unter einem Vertrag am Holztisch'],
 'bewertung-online':['bewertung-online','Frau am Laptop am Küchentisch'],'hero-verkaufen':['verkaufen-hero','Helles Wohnzimmer mit Blick über Wien']};
d.querySelectorAll('img').forEach(function(i){var m=(i.getAttribute('src')||'').match(/Images\/([a-z-]+)\.webp$/);var n=m&&NEU[m[1]];
  if(n){i.src='/Images/neu/'+n[0]+'.webp';i.alt=n[1];var h=/hero/.test(n[0]);var op={'kaufen-hero':'55% 50%','kontakt-hero':'52% 50%','bewertung-hero':'45% 50%','ueberuns-hero':'50% 50%','bautraeger-hero':'45% 50%','verkaufen-hero':'50% 50%'}[n[0]];if(op)i.style.objectPosition=op;i.width=h?2560:960;i.height=h?1435:1200;}});
function ready(f){ if(d.readyState!=='loading') f(); else d.addEventListener('DOMContentLoaded',f); }
function quoteFill(q){ if(!q) return; if(matchMedia('(prefers-reduced-motion: reduce)').matches){q.style.setProperty('--q','100%');return}
  var t=0;function f(){t=0;var r=q.getBoundingClientRect(),h=innerHeight,p=(h*.85-r.top)/(h*.55);p=Math.max(0,Math.min(1,p));q.style.setProperty('--q',(p*100).toFixed(1)+'%')}
  addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(f)},{passive:true});addEventListener('resize',f);f(); }
ready(function(){
  var home=!!d.getElementById('hn');
  var hd=d.querySelector('.site-header'); if(hd){ hd.classList.remove('on-dark'); new MutationObserver(function(){ if(hd.classList.contains('on-dark')) hd.classList.remove('on-dark'); }).observe(hd,{attributes:true,attributeFilter:['class']}); }
  if(home) return;
  d.querySelectorAll('a.brand').forEach(function(a){ if(!a.querySelector('.logo-mark')) a.innerHTML=LOGO; });
  d.querySelectorAll('.site-footer.dark').forEach(function(f){ f.classList.remove('dark'); f.classList.add('tn-foot');
    f.querySelectorAll('[style*="250,250,247"]').forEach(function(e){ e.removeAttribute('style'); e.classList.add('muted'); }); });
  d.querySelectorAll('main section.dark').forEach(function(sec){
    sec.classList.remove('dark');
    if(sec.classList.contains('cta')){ sec.classList.add('tn-cta'); sec.insertAdjacentHTML('afterbegin',SKY); sec.querySelectorAll('.door,.arch-line').forEach(function(e){e.remove();}); }
    else if(sec.classList.contains('quote')){ sec.classList.add('tn-quote'); quoteFill(sec.querySelector('.tagline')); }
    else sec.classList.add('tn-light');
  });
  // Alter Seitenkopf: das Anhalten mit Bild-Zoom passt nicht mehr (Bild bleibt ein Rechteck), deshalb abschalten
  addEventListener('load',function(){ setTimeout(function(){ if(!window.ScrollTrigger) return;
    ScrollTrigger.getAll().forEach(function(t){ if(t.trigger && t.trigger.classList && t.trigger.classList.contains('phero')) t.kill(true); });
    var h=d.querySelector('.site-header'); if(h) h.dataset.forceDark='';
    d.querySelectorAll('.phero').forEach(function(p){ p.classList.remove('inverted'); });
    ScrollTrigger.refresh(); },60); });
  (function(){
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
draw();if(document.fonts)document.fonts.ready.then(draw);addEventListener('resize',draw);addEventListener('load',draw);})();
});
})();
