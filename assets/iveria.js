/* Iveria Immobilien — gemeinsames Skript für alle Seiten */
(function(){
  "use strict";
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function(s, r){ return (r||document).querySelector(s); };
  var $$ = function(s, r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
  var page = document.body.getAttribute('data-page') || '';
  var header = $('#siteHeader');
  var wa = $('.wa');

  /* ---------- Aktiver Menüpunkt ---------- */
  $$('.nav [data-page]').forEach(function(a){ if(a.getAttribute('data-page') === page) a.classList.add('active'); });

  /* ---------- Mobiles Menü ---------- */
  var mb = $('#menuBtn'), nav = $('#nav');
  if(mb && nav){
    mb.addEventListener('click', function(){
      var o = nav.classList.toggle('open');
      mb.setAttribute('aria-expanded', o); mb.textContent = o ? (mb.dataset.close || 'Schließen') : (mb.dataset.open || 'Menü');
      header.classList.toggle('menu-open', o);
      document.documentElement.classList.toggle('nav-lock', o);
      $$('.nav-extra a', nav).forEach(function(x){ x.tabIndex = o ? 0 : -1; }); $$('.nav-extra', nav).forEach(function(x){ x.setAttribute('aria-hidden', o ? 'false' : 'true'); });
      if(o) header.classList.add('on-dark'); else syncHeader();
    });
    $$('a', nav).forEach(function(a){ a.addEventListener('click', function(){ nav.classList.remove('open'); mb.setAttribute('aria-expanded', false); mb.textContent = mb.dataset.open || 'Menü'; header.classList.remove('menu-open'); document.documentElement.classList.remove('nav-lock'); }); });
  }

  /* ---------- Cookie-Hinweis ---------- */
  var cb = $('#cookie-banner');
  if(cb){
    var seen = null; try { seen = localStorage.getItem('hi-cookie-consent'); } catch(e){}
    if(!seen) window.__cookieShow = function(ms){ setTimeout(function(){ cb.classList.add('show'); }, ms); };
    var set = function(v){ try { localStorage.setItem('hi-cookie-consent', v); } catch(e){} cb.classList.remove('show'); };
    var ab = $('#cookie-accept'), db = $('#cookie-decline');
    if(ab) ab.addEventListener('click', function(){ set('accepted'); });
    if(db) db.addEventListener('click', function(){ set('declined'); });
  }

  /* ---------- Gründungs-Hinweis (einmal, dann 7 Tage Ruhe) ---------- */
  var lnEl = $('#launch-notice'), lnShown = false;
  if(lnEl){
    var last = 0; try { last = +localStorage.getItem('hi-launch-seen') || 0; } catch(e){}
    if(Date.now() - last > 7 * 864e5){
      lnShown = true;
      var prev = null;
      var close = function(){
        try { localStorage.setItem('hi-launch-seen', String(Date.now())); } catch(e){}
        lnEl.classList.remove('show'); document.documentElement.classList.remove('launch-lock');
        if(lenis) lenis.start();
        document.removeEventListener('keydown', key);
        setTimeout(function(){ lnEl.hidden = true; }, reduce ? 0 : 450);
        if(prev && prev.focus) prev.focus({preventScroll:true});
        if(window.__cookieShow) window.__cookieShow(1200);
      };
      var key = function(e){
        if(e.key === 'Escape') close();
        if(e.key === 'Tab'){ var f = $$('button,a', lnEl), a = f[0], z = f[f.length - 1];
          if(e.shiftKey && document.activeElement === a){ e.preventDefault(); z.focus(); }
          else if(!e.shiftKey && document.activeElement === z){ e.preventDefault(); a.focus(); } }
      };
      $$('[data-close]', lnEl).forEach(function(b){ b.addEventListener('click', close); });
      setTimeout(function(){
        prev = document.activeElement; lnEl.hidden = false;
        document.documentElement.classList.add('launch-lock'); if(lenis) lenis.stop();
        requestAnimationFrame(function(){ requestAnimationFrame(function(){ lnEl.classList.add('show'); }); });
        lnEl.querySelector('.launch-card').focus({preventScroll:true});
        document.addEventListener('keydown', key);
      }, 900);
    }
  }
  if(!lnShown && window.__cookieShow) window.__cookieShow(4000);

  /* ---------- Formulare: Rückmeldung beim Absenden ---------- */
  $$('form[data-form]').forEach(function(f){
    f.addEventListener('submit', function(){ var b = $("button[type='submit']", f); if(b){ b.disabled = true; b.textContent = 'wird gesendet …'; } });
  });

  /* ---------- Bewertungs-Assistent (mehrstufig) ---------- */
  (function(){
    var f = $('form.bw'); if(!f) return;
    var panel = f.parentNode, prog = $('.bw-progress', panel), done = $('.bw-done', panel);
    var steps = $$('.bw-step', f), back = $('.bw-back', f), next = $('.bw-next', f), sub = $('.bw-submit', f), status = $('.bw-status', f);
    var cur = 0, far = 0, side = $('.bw-steps'), sum = $('.bw-sum', prog);
    f.classList.add('js-on'); prog.hidden = false; if(side) side.hidden = false;
    function val(n){ var el = $('[name="' + n + '"]:checked:not(:disabled)', f) || $('input[name="' + n + '"]:not([type=radio]):not(:disabled)', f); return el && el.value ? el.value : ''; }
    function summary(){
      var a = val('Objektart'), o = val('Bezirk_Ort'), m = val('Wohnflaeche_m2') || val('Nutzflaeche_m2') || val('Grundstuecksflaeche_m2');
      var parts = [a, o, m ? m + ' m²' : ''].filter(Boolean);
      sum.innerHTML = cur > 0 ? parts.map(function(p){ var d = document.createElement('span'); d.textContent = p; return d.outerHTML; }).join('') : '';
    }
    if(side) side.addEventListener('click', function(e){
      var li = e.target.closest('li'); if(!li || li.querySelector('button').disabled) return;
      var i = active().indexOf($('.bw-step[data-step="' + li.getAttribute('data-key') + '"]', f));
      if(i > -1 && i < cur) show(i, -1);
    });
    steps.forEach(function(s){ var h = $('.bw-h', s); if(h) h.setAttribute('tabindex', '-1'); });
    function art(){ var r = $('input[name="Objektart"]:checked', f); return r ? r.value : ''; }
    function setOff(box, off){ $$('input,textarea,select', box).forEach(function(el){ el.disabled = off; }); }
    function apply(){
      var a = art();
      setOff(f, false);
      $$('.bw-grp', f).forEach(function(g){ var on = !a || g.getAttribute('data-for').split('|').indexOf(a) > -1; g.hidden = !on; if(!on) setOff(g, true); });
      steps.forEach(function(s){ var off = !!a && s.getAttribute('data-skip') === a; s.dataset.off = off ? '1' : ''; if(off) setOff(s, true); });
    }
    function active(){ return steps.filter(function(s){ return !s.dataset.off; }); }
    function show(i, dir){
      var list = active(); cur = Math.max(0, Math.min(i, list.length - 1));
      steps.forEach(function(s){ s.classList.remove('on'); });
      var s = list[cur]; s.classList.add('on');
      $('.bw-cur', prog).textContent = 'Schritt ' + (cur + 1);
      $('.bw-tot', prog).textContent = list.length;
      $('.bw-name', prog).textContent = s.getAttribute('data-step');
      $('.bw-bar i', prog).style.setProperty('--p', (cur + 1) / list.length);
      far = Math.max(far, cur);
      if(side) $$('li', side).forEach(function(li){
        var st = $('.bw-step[data-step="' + li.getAttribute('data-key') + '"]', f), k = list.indexOf(st);
        li.hidden = k < 0; li.className = k === cur ? 'on' : (k > -1 && k < cur ? 'ok' : '');
        if(k === cur) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
        $('button', li).disabled = !(k > -1 && k < cur);
        $('.bw-sn', li).textContent = ('0' + (k + 1)).slice(-2);
      });
      $('.bw-n', s).textContent = ('0' + (cur + 1)).slice(-2);
      summary();
      back.hidden = cur === 0; next.hidden = cur === list.length - 1; sub.hidden = !next.hidden;
      if(dir){
        if(window.gsap && !reduce) gsap.fromTo(s, {opacity:0, x:18 * dir}, {opacity:1, x:0, duration:.5, ease:'power3.out', clearProps:'transform,opacity'});
        var top = panel.getBoundingClientRect().top;
        if(top < 60 || top > innerHeight * .4) window.scrollTo({top: scrollY + top - 84, behavior: reduce ? 'auto' : 'smooth'});
        var h = $('.bw-h', s); if(h) h.focus({preventScroll:true});
      }
    }
    function msg(el){
      var v = el.validity;
      if(el.type === 'checkbox') return 'Bitte bestätigen Sie die Einwilligung, damit wir Ihre Anfrage bearbeiten dürfen.';
      if(el.type === 'radio') return 'Bitte wählen Sie eine Option.';
      if(v.valueMissing) return 'Bitte ausfüllen.';
      if(el.type === 'email') return 'Bitte eine gültige E-Mail-Adresse angeben, z. B. name@beispiel.at.';
      if(el.type === 'number') return v.rangeUnderflow ? 'Bitte eine positive Zahl angeben.' : 'Bitte nur eine Zahl angeben.';
      if(el.name === 'PLZ') return 'Bitte eine vierstellige PLZ angeben.';
      return 'Bitte prüfen Sie diese Angabe.';
    }
    function errBox(el){ var q = el.closest('.bw-q') || el.closest('.bw-f'); return q ? $('.bw-err', q) : null; }
    function mark(el, text){
      var q = el.closest('.bw-q'), e = errBox(el);
      var els = q ? $$('input', q) : [el];
      els.forEach(function(x){ if(text) x.setAttribute('aria-invalid', 'true'); else x.removeAttribute('aria-invalid'); });
      if(q) q.classList.toggle('bad', !!text);
      if(e){ e.textContent = text || ''; e.hidden = !text; }
    }
    function check(step){
      var first = null;
      $$('.bw-q[data-req], .bw-f[data-req]', step).forEach(function(box){ var x = $('input,textarea', box); if(x && !x.disabled) $$('input,textarea', box).forEach(function(el){ el.required = true; }); });
      var seen = {};
      $$('input:not([type=hidden]):not([name="bot-field"]),textarea', step).forEach(function(el){
        if(el.disabled || el.closest('[hidden]')) return;
        if(el.type === 'radio'){ if(seen[el.name]) return; seen[el.name] = 1; }
        var bad = el.type === 'radio' ? (el.required && !$('input[name="' + el.name + '"]:checked:not(:disabled)', el.closest('.bw-q'))) : !el.checkValidity();
        mark(el, bad ? msg(el) : '');
        if(bad && !first) first = el;
      });
      return first;
    }
    function go(dir){
      if(dir > 0){ var bad = check(active()[cur]); if(bad){ bad.focus(); return; } }
      show(cur + dir, dir);
    }
    next.addEventListener('click', function(){ go(1); });
    back.addEventListener('click', function(){ go(-1); });
    f.addEventListener('input', function(e){ if(e.target.getAttribute('aria-invalid')) mark(e.target, e.target.type === 'radio' || e.target.checkValidity() ? '' : msg(e.target)); });
    f.addEventListener('change', function(e){
      var t = e.target;
      if(t.getAttribute('aria-invalid')) mark(t, '');
      if(t.name === 'Objektart'){ apply(); show(cur); setTimeout(function(){ if(cur === 0) go(1); }, reduce ? 0 : 260); }
    });
    f.addEventListener('keydown', function(e){
      if(e.key === 'Enter' && e.target.tagName === 'INPUT' && e.target.type !== 'checkbox' && !next.hidden){ e.preventDefault(); go(1); }
    });
    function finish(preview){
      f.hidden = true; prog.hidden = true; done.hidden = false; if(side) $$('li', side).forEach(function(li){ if(!li.hidden) { li.className = 'ok'; $('button', li).disabled = true; } });
      $('.bw-done-vorschau', done).hidden = !preview;
      if(window.gsap && !reduce) gsap.from(done, {opacity:0, y:14, duration:.7, ease:'power3.out', clearProps:'transform,opacity'});
      done.focus();
    }
    f.addEventListener('submit', function(e){
      e.preventDefault();
      if(!next.hidden){ go(1); return; }
      var list = active();
      for(var i = 0; i < list.length; i++){ var bad = check(list[i]); if(bad){ if(i !== cur) show(i, i < cur ? -1 : 1); bad.focus(); return; } }
      if(f.getAttribute('data-live') !== '1'){ finish(true); return; }
      var label = sub.innerHTML; sub.disabled = true; sub.textContent = 'wird gesendet …'; status.hidden = true;
      fetch('/', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'}, body:new URLSearchParams(new FormData(f)).toString()})
        .then(function(r){ if(!r.ok) throw new Error(r.status); finish(false); })
        .catch(function(){
          sub.disabled = false; sub.innerHTML = label; var m = f.getAttribute('data-mail');
          status.innerHTML = 'Das hat leider nicht geklappt. Bitte versuchen Sie es noch einmal' + (m ? ' oder schreiben Sie uns an <a href="mailto:' + m + '">' + m + '</a>.' : '.');
          status.hidden = false;
        });
    });
    apply(); show(0);
  })();

  /* ---------- FAQ weich öffnen ---------- */
  $$('.faq details').forEach(function(d){
    var s = $('summary', d), a = $('.ans', d);
    if(!s || !a) return;
    s.addEventListener('click', function(e){
      if(reduce || !window.gsap) return;
      e.preventDefault();
      if(d.open){ gsap.to(a, {height:0, duration:.45, ease:'power3.inOut', onComplete:function(){ d.open = false; a.style.height = ''; }}); }
      else { d.open = true; gsap.fromTo(a, {height:0}, {height:a.scrollHeight, duration:.6, ease:'expo.out', onComplete:function(){ a.style.height = ''; }}); }
    });
  });

  /* ---------- Cursor und magnetische Knöpfe ---------- */
  var cur = $('#cursor');
  if(cur && fine && !reduce){
    var x=0,y=0,cx=0,cy=0;
    addEventListener('pointermove', function(e){ x=e.clientX; y=e.clientY; }, {passive:true});
    (function loop(){ cx+=(x-cx)*.2; cy+=(y-cy)*.2; cur.style.transform = 'translate('+cx+'px,'+cy+'px) scale('+(cur.classList.contains('on')?1:0)+')'; requestAnimationFrame(loop); })();
    $$('[data-cursor]').forEach(function(el){
      el.addEventListener('pointerenter', function(){ cur.textContent = el.getAttribute('data-cursor'); cur.classList.add('on'); });
      el.addEventListener('pointerleave', function(){ cur.classList.remove('on'); });
    });
  }
  if(fine && !reduce){
    $$('.magnetic').forEach(function(b){
      // Ausgangsposition ohne Verschiebung merken, sonst schaukelt sich der Effekt auf (Button springt hin und her)
      var base = null, clamp = function(v, m){ return Math.max(-m, Math.min(m, v)); };
      b.addEventListener('pointerenter', function(){ var t = b.style.translate; b.style.translate = '0 0'; base = b.getBoundingClientRect(); b.style.translate = t; });
      b.addEventListener('pointermove', function(e){ if(!base) return; b.style.translate = clamp((e.clientX - base.left - base.width/2) * .12, 8) + 'px ' + clamp((e.clientY - base.top - base.height/2) * .3, 6) + 'px'; });
      b.addEventListener('pointerleave', function(){ base = null; b.style.transition='translate 600ms cubic-bezier(0.23,1,0.32,1), color 450ms, transform 160ms'; b.style.translate='0 0'; setTimeout(function(){ b.style.transition=''; }, 600); });
    });
  }

  /* ---------- Kopfzeile über dunklen Flächen ---------- */
  var darkAreas = [];
  function syncHeader(){
    if(header.classList.contains('menu-open')) return;
    var y = 40, on = false;
    darkAreas.forEach(function(el){ var r = el.getBoundingClientRect(); if(r.top <= y && r.bottom >= y) on = true; });
    if(header.dataset.forceDark === '1') on = true;
    header.classList.toggle('on-dark', on);
  }
  function syncSolid(){
    var hero = $('.hero, .phero, .ehead');
    var limit = hero ? Math.max(80, hero.getBoundingClientRect().bottom + window.scrollY - 90) : 80;
    if(!header.dataset.lockSolid) header.classList.toggle('solid', window.scrollY > (page==='index' ? limit : 60));
  }
  darkAreas = $$('.dark, .card:nth-child(2)');
  addEventListener('scroll', function(){ syncHeader(); syncSolid(); }, {passive:true});
  syncHeader(); syncSolid();

  /* Gestapelte Karten: Höhe richtet sich nach dem Inhalt. Ist eine Karte höher als der Platz,
     klebt sie weiter oben, damit ihr unteres Ende (Liste, Link) sichtbar bleibt. */
  function fitCards(){
    $$('.card').forEach(function(c){
      var t = Math.max(84, innerHeight*.11), h = c.offsetHeight;
      c.style.top = Math.min(t, innerHeight - h - 16) + 'px';
    });
  }
  fitCards();
  addEventListener('resize', fitCards);
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(fitCards);

  /* ---------- Ohne Animation: alles sichtbar ---------- */
  var intro = $('#intro');
  if(reduce || !window.gsap || !window.ScrollTrigger){
    if(intro) intro.remove();
    document.documentElement.classList.add('ready');
    var hc = $('#hCopy'); if(hc){ hc.style.opacity = 1; hc.classList.add('on'); }
    if(wa) wa.classList.remove('wait');
    $$('.phero').forEach(function(p){ p.classList.add('inverted'); });
    return;
  }
  gsap.registerPlugin(ScrollTrigger);
  // Startanimationen erst abspielen, wenn die Schriften da sind; dann Hero freigeben
  var startTls = [];
  function whenReady(tl){ tl.pause(); startTls.push(tl); }
  (function(){
    var done = false;
    function go(){ if(done) return; done = true; document.documentElement.classList.add('ready'); startTls.forEach(function(t){ t.play(); }); }
    var fr = document.fonts && document.fonts.ready;
    if(fr) fr.then(function(){ requestAnimationFrame(go); }); else requestAnimationFrame(go);
    setTimeout(go, 1500);
  })();
  // Adressleiste am Handy soll keine Neuberechnung auslösen
  ScrollTrigger.config({ignoreMobileResize:true});

  // Bild in eine eigene Ebene legen: Intro animiert die Ebene, Scrollen das Fenster.
  // So greifen nie zwei Animationen auf dasselbe Element zu.
  function revealLayer(win){ var img = $('img', win); if(!img) return null; var r = document.createElement('div'); r.className = 'reveal-layer'; r.style.cssText = 'position:absolute;inset:0;overflow:hidden'; img.parentNode.insertBefore(r, img); r.appendChild(img); return r; }

  /* ---------- Weiches Scrollen ---------- */
  var lenis = null;
  if(window.Lenis){
    try {
      lenis = new Lenis({lerp:.085});
      lenis.on('scroll', function(){ ScrollTrigger.update(); syncHeader(); syncSolid(); });
      gsap.ticker.add(function(t){ lenis.raf(t*1000); }); gsap.ticker.lagSmoothing(0);
      $$('a[href^="#"]').forEach(function(a){ a.addEventListener('click', function(e){ var id=a.getAttribute('href'); if(id.length<2) return; var el=$(id); if(el){ e.preventDefault(); lenis.scrollTo(el, {duration:1.6}); } }); });
    } catch(e){ lenis = null; }
  }

  /* ---------- Wörter in Zeilenmasken teilen ---------- */
  function split(el){
    if(el.dataset.splitDone) return; el.dataset.splitDone = '1';
    el.innerHTML = el.innerHTML.replace(/(<em>)?([^<\s]+)(<\/em>)?([^<\s]*)/g, function(m,a,w,b,c){
      return '<span style="display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em"><span class="wd" style="display:inline-block">'+(a||'')+w+(b||'')+(c||'')+'</span></span>';
    });
  }
  var mobile = matchMedia('(max-width:600px)').matches;
  var tablet = matchMedia('(max-width:980px)').matches;

  /* ================= Startseite ================= */
  var hero = $('#hero');
  if(hero){
    $$('.h-line .in').forEach(split);
    var firstVisit = true; try { firstVisit = localStorage.getItem('hi-intro-seen') !== 'yes'; localStorage.setItem('hi-intro-seen','yes'); } catch(e){}
    if(lenis) lenis.stop();
    var tl = gsap.timeline({onComplete:function(){ if(intro) intro.remove(); if(lenis) lenis.start(); }});
    whenReady(tl);
    if(intro && firstVisit){
      var arch = $('#introArch'), il = $('#introI'), L = arch.getTotalLength();
      gsap.set(arch, {strokeDasharray:L, strokeDashoffset:L}); gsap.set(il, {strokeDasharray:40, strokeDashoffset:40});
      var skip = $('#introSkip');
      if(skip) skip.addEventListener('click', function(){ tl.progress(.62); });
      tl.to(arch, {strokeDashoffset:0, duration:1.2, ease:'power2.inOut'}, .3)
        .to(il, {strokeDashoffset:0, duration:.5, ease:'power2.out'}, '-=.25')
        .from('#introName', {opacity:0, y:8, duration:.6, ease:'power2.out'}, '-=.2')
        .to('#intro > div', {scale:.6, opacity:0, duration:.6, ease:'power2.in'}, '+=.3')
        .to(intro, {opacity:0, duration:.5, ease:'power1.out'}, '-=.15');
    } else if(intro){ intro.remove(); intro = null; }
    var hRev = revealLayer($('#hWin'));
    tl.from(hRev, {clipPath:'inset(100% 0% 0% 0%)', duration:1.5, ease:'expo.inOut'}, intro ? '-=.55' : 0)
      .from(hRev, {scale:1.14, duration:2.2, ease:'expo.out'}, '<')
      .from('.h-line .wd', {yPercent:110, duration:1.3, ease:'expo.out', stagger:.06}, '-=1.1')
      .from(['.site-header','.h-meta'], {opacity:0, y:-10, duration:.9, ease:'power2.out', clearProps:'transform'}, '-=.8');

    var startClip = mobile ? 'inset(33% 12% 21% 12% round 50vw 50vw 0vw 0vw)' : 'inset(29% 34% 17% 34% round 50vw 50vw 0vw 0vw)';
    var ht = gsap.timeline({scrollTrigger:{trigger:hero, start:'top top', end:'+=130%', pin:true, scrub:1,
      onUpdate:function(s){ header.dataset.forceDark = (s.progress>.35 && s.progress<1) ? '1' : ''; syncHeader(); $('#hCopy').classList.toggle('on', s.progress>.75); },
      onLeave:function(){ header.dataset.forceDark=''; header.classList.add('solid'); if(wa) wa.classList.remove('wait'); syncHeader(); },
      onEnterBack:function(){ header.classList.remove('solid'); if(wa) wa.classList.add('wait'); }}});
    ht.fromTo('#hWin', {clipPath:startClip}, {clipPath:'inset(0% 0% 0% 0% round 0vw 0vw 0vw 0vw)', ease:'power2.inOut', duration:1, immediateRender:false}, 0)
      .fromTo('#hWin img', {scale:1.05}, {scale:1, ease:'power2.inOut', duration:1, immediateRender:false}, 0)
      .to('#hWin', {'--shade':1, duration:.6}, .3)
      .to('.h-line', {color:'#FAFAF7', duration:.4, ease:'none'}, .3)
      .to('.h-l1', {y:function(){ return innerHeight*.06; }, duration:1, ease:'power2.inOut'}, 0)
      // eigene Elemente (Kinder), damit sich Intro und Scroll nicht in die Quere kommen; bleibt die ersten ~13 % sichtbar
      .fromTo('.h-meta > span', {opacity:1}, {opacity:0, duration:.2, ease:'none', immediateRender:false}, .1)
      .fromTo('#hCopy', {opacity:0, y:30}, {opacity:1, y:0, duration:.35}, .75);
    if(mobile) ht.to('.h-l2', {opacity:0, duration:.3}, .55);
  }

  /* Vier Wände zeichnen das Logo */
  var house = $('#house');
  if(house){
    var ws = $$('.house .w'), ar = $('.house .arch'), ln = $('.house .iline');
    ws.concat([ar, ln]).forEach(function(el){ var L = el.getTotalLength(); gsap.set(el, {strokeDasharray:L, strokeDashoffset:L}); });
    gsap.set('.house .lbl', {opacity:0});
    // Am Handy und Tablet: kein Festhalten, die Zeichnung entsteht beim normalen Scrollen
    var wt = tablet
      ? gsap.timeline({scrollTrigger:{trigger:'#house', start:'top 85%', end:'bottom 45%', scrub:1}})
      : gsap.timeline({scrollTrigger:{trigger:'#walls', start:'center center', end:'+=160%', pin:true, scrub:1}});
    if(!tablet) wt.from('#walls .grid > div:first-child > *', {opacity:0, y:30, stagger:.1, duration:.5});
    else gsap.from('#walls .grid > div:first-child > *', {opacity:0, y:30, stagger:.1, duration:1, ease:'expo.out', scrollTrigger:{trigger:'#walls', start:'top 80%'}});
    wt.to(ws[0], {strokeDashoffset:0, duration:.6}).to('.house .l1', {opacity:1, duration:.3}, '<.2')
      .to(ws[1], {strokeDashoffset:0, duration:.6}).to('.house .l2', {opacity:1, duration:.3}, '<.2')
      .to(ws[2], {strokeDashoffset:0, duration:.6}).to('.house .l3', {opacity:1, duration:.3}, '<.2')
      .to(ar, {strokeDashoffset:0, duration:.8}).to('.house .l4', {opacity:1, duration:.3}, '<.3')
      .to(ln, {strokeDashoffset:0, duration:.5})
      .to('.house .w, .house .arch', {strokeWidth:1.1, duration:.4}, '<');
  }

  /* ================= Unterseiten-Hero ================= */
  $$('.phero').forEach(function(ph){
    var win = $('.ph-window', ph), img = $('img', win), txt = $('.ph-text', ph);
    var h1 = $('h1', ph); if(h1) split(h1);
    var cs = getComputedStyle(win).clipPath;
    var rev = revealLayer(win);
    var ptl = gsap.timeline({defaults:{ease:'expo.out'}}); whenReady(ptl);
    ptl.from(rev, {clipPath:'inset(100% 0% 0% 0%)', duration:1.5, ease:'expo.inOut'})
      .from(rev, {scale:1.2, duration:2.2}, '<')
      .from($$('.wd', ph), {yPercent:110, duration:1.2, stagger:.05}, '-=1.3')
      .from([$('.eyebrow', ph), $('.ph-text p', ph)], {opacity:0, y:16, duration:1, stagger:.1}, '-=1');
    var pt = gsap.timeline({scrollTrigger:{trigger:ph, start:'top top', end:tablet ? '+=60%' : '+=80%', pin:true, scrub:1,
      onUpdate:function(s){ ph.classList.toggle('inverted', s.progress > .78); header.dataset.forceDark = (s.progress>.6 && s.progress<1) ? '1' : ''; syncHeader(); },
      onLeave:function(){ header.dataset.forceDark=''; syncHeader(); }}});
    pt.fromTo(win, {clipPath:cs}, {clipPath:'inset(0% 0% 0% 0% round 0vw 0vw 0vw 0vw)', ease:'power2.inOut', duration:1, immediateRender:false}, 0)
      .fromTo(img, {scale:1.04}, {scale:1, ease:'power2.inOut', duration:1, immediateRender:false}, 0)
      .to(win, {'--shade':1, duration:.4}, .45);
  });

  /* ================= Allgemeine Reveals ================= */
  $$('[data-split]').forEach(function(h){
    split(h);
    gsap.from($$('.wd', h), {yPercent:110, duration:1.2, ease:'expo.out', stagger:.04, scrollTrigger:{trigger:h, start:'top 86%'}});
  });
  $$('[data-rise]').forEach(function(el){
    gsap.from(el, {opacity:0, y:30, duration:1.1, ease:'expo.out', scrollTrigger:{trigger:el, start:'top 88%'}});
  });

  // Bilder öffnen sich von unten, leichte Parallaxe
  $$('.ed-img, .prop .ph').forEach(function(box){
    var img = $('img', box);
    gsap.from(box, {clipPath:'inset(100% 0 0 0)', duration:1.6, ease:'expo.inOut', scrollTrigger:{trigger:box, start:'top 88%'}});
    gsap.from(img, {scale:1.3, duration:2, ease:'expo.out', scrollTrigger:{trigger:box, start:'top 88%'}});
    gsap.fromTo(img, {yPercent:-5}, {yPercent:5, ease:'none', scrollTrigger:{trigger:box, start:'top bottom', end:'bottom top', scrub:true}});
  });
  $$('.prop').forEach(function(p){
    gsap.from($$('.meta, h3, .row, .info', p), {opacity:0, y:20, stagger:.08, duration:1, ease:'expo.out', scrollTrigger:{trigger:p, start:'top 75%'}});
  });

  // Gestapelte Karten
  var cards = $$('.card');
  cards.forEach(function(c, i){
    gsap.fromTo($('.img img', c), {scale:1.25}, {scale:1, ease:'none', scrollTrigger:{trigger:c, start:'top bottom', end:'top 11%', scrub:true}});
    if(i < cards.length-1) gsap.to(c, {scale:.92, opacity:.4, ease:'none', scrollTrigger:{trigger:cards[i+1], start:'top bottom', end:'top 11%', scrub:true}});
  });

  // Zahlen zählen
  $$('.stat b[data-to]').forEach(function(b){
    var to = +b.getAttribute('data-to'), suf = b.getAttribute('data-suf') || '', o = {v:0};
    b.innerHTML = '0' + suf;
    ScrollTrigger.create({trigger:b, start:'top 85%', once:true, onEnter:function(){ gsap.to(o, {v:to, duration:2, ease:'expo.out', onUpdate:function(){ b.innerHTML = Math.round(o.v) + suf; }}); }});
  });
  $$('.sgrid').forEach(function(g){ gsap.from($$('.stat', g), {opacity:0, y:40, stagger:.1, duration:1.2, ease:'expo.out', scrollTrigger:{trigger:g, start:'top 85%'}}); });
  var rs = $$('#regions span');
  if(rs.length) ScrollTrigger.create({trigger:'#regions', start:'top 85%', end:'bottom 45%', scrub:true, onUpdate:function(s){ rs.forEach(function(r,i){ r.classList.toggle('on', s.progress >= i/rs.length + .05); }); }});

  // Ablauf: Linie zeichnet sich
  $$('.steps').forEach(function(st){
    var bar = $('.bar', st);
    if(bar) gsap.fromTo(bar, {scaleX:0}, {scaleX:1, ease:'none', scrollTrigger:{trigger:st, start:'top 80%', end:'bottom 55%', scrub:true}});
    gsap.from($$('li', st), {opacity:0, y:30, stagger:.12, duration:1.1, ease:'expo.out', scrollTrigger:{trigger:st, start:'top 82%'}});
  });
  // Leistungsliste, Werte
  $$('.feats, .vals, .blist').forEach(function(l){ gsap.from(l.children, {opacity:0, y:26, stagger:.08, duration:1, ease:'expo.out', scrollTrigger:{trigger:l, start:'top 82%'}}); });

  // Zitat Wort für Wort
  $$('.quote blockquote, .quote .tagline').forEach(function(q){
    q.innerHTML = q.textContent.trim().split(/\s+/).map(function(w){ return '<span class="w">'+w+'</span>'; }).join(' ');
    gsap.fromTo($$('.w', q), {opacity:.15}, {opacity:1, stagger:.1, ease:'none', scrollTrigger:{trigger:q, start:'top 78%', end:'bottom 45%', scrub:true}});
  });

  // Bogenlinien zeichnen sich
  $$('.arch-line path').forEach(function(p){ var L = p.getTotalLength(); gsap.fromTo(p, {strokeDasharray:L, strokeDashoffset:L}, {strokeDashoffset:0, duration:1.8, ease:'power2.inOut', scrollTrigger:{trigger:p, start:'top 90%'}}); });

  // Bogentür
  $$('.door').forEach(function(d){
    gsap.from(d, {clipPath:'inset(100% 0 0 0)', duration:1.8, ease:'expo.inOut', scrollTrigger:{trigger:d, start:'top 80%'}});
    gsap.fromTo($('img', d), {yPercent:-6, scale:1.2}, {yPercent:6, scale:1, ease:'none', scrollTrigger:{trigger:d, start:'top bottom', end:'bottom top', scrub:true}});
  });

  // Wortmarke im Fuß
  var wm = $('#wordmark');
  if(wm) gsap.from($$('span', wm), {yPercent:100, opacity:0, stagger:.06, duration:1.4, ease:'expo.out', scrollTrigger:{trigger:wm, start:'top 92%'}});

  addEventListener('load', function(){ ScrollTrigger.refresh(); });
})();
