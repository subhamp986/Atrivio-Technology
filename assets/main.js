(function(){
  /* mobile menu */
  var burger=document.querySelector('.burger');
  if(burger){burger.addEventListener('click',function(){
    var n=document.querySelector('nav');var o=n.classList.toggle('open');
    this.setAttribute('aria-expanded',o);});}

  /* contact form: saves each enquiry to your Google Sheet (falls back to email until the sheet URL is set) */
  var f=document.getElementById('contact-form');
  if(f){
    var started=Date.now(),sent=document.getElementById('sent'),ok=document.getElementById('success'),btn=f.querySelector('button[type=submit]');
    var pre=new URLSearchParams(window.location.search).get('service');
    if(pre){[].slice.call(f.elements.service.options).forEach(function(o){if(o.value===pre){f.elements.service.value=pre;}});}
    f.elements.source.value=(window.location.pathname.split('/').pop()||'index.html');
    var showMsg=function(t,err){sent.textContent=t;sent.style.display='block';sent.classList.toggle('err',!!err);};
    f.elements.phone.addEventListener('input',function(){this.setCustomValidity('');});
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var digits=f.elements.phone.value.replace(/\D/g,'');
      if(digits.length<7||digits.length>15){f.elements.phone.setCustomValidity('Please enter a valid phone number');}
      if(!f.checkValidity()){f.reportValidity();return;}
      var d=new FormData(f);
      var finish=function(){f.hidden=true;ok.hidden=false;ok.scrollIntoView({behavior:'smooth',block:'center'});};
      if(d.get('website')||Date.now()-started<2500){finish();return;}        /* spam bots: pretend success, store nothing */
      var endpoint=f.getAttribute('data-endpoint');
      if(!endpoint){                                                          /* no sheet connected yet: email fallback */
        var body='Name: '+d.get('name')+'\nPhone: '+d.get('phone')+'\nEmail: '+d.get('email')+'\nService: '+d.get('service')+'\n\n'+(d.get('message')||'');
        window.location.href='mailto:info@atriviotechnologies.com?subject='+encodeURIComponent('Website enquiry: '+d.get('service'))+'&body='+encodeURIComponent(body);
        showMsg('Your email app should open with the message ready to send.');return;
      }
      var old=btn.textContent;btn.disabled=true;btn.textContent='Sending...';
      var ctl=window.AbortController?new AbortController():null,timer=setTimeout(function(){if(ctl)ctl.abort();},15000);
      fetch(endpoint,{method:'POST',mode:'no-cors',body:new URLSearchParams(d),signal:ctl?ctl.signal:undefined})
        .then(function(){clearTimeout(timer);btn.disabled=false;btn.textContent=old;finish();})
        .catch(function(){clearTimeout(timer);btn.disabled=false;btn.textContent=old;
          showMsg('Sorry, we could not send that just now. Please try again, or email us at info@atriviotechnologies.com.',true);});
    });
    var again=document.getElementById('again');
    if(again){again.addEventListener('click',function(){f.reset();f.hidden=false;ok.hidden=true;sent.style.display='none';started=Date.now();});}
  }

  /* header shadow + scroll progress bar */
  var header=document.querySelector('header.site'),bar=document.querySelector('.progress');
  function onScroll(){
    var y=window.pageYOffset||document.documentElement.scrollTop;
    if(header){header.classList.toggle('scrolled',y>8);}
    if(bar){var h=document.documentElement.scrollHeight-window.innerHeight;bar.style.width=(h>0?y/h*100:0)+'%';}
  }
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  /* reveal-on-scroll (skipped for people who prefer reduced motion) */
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce||!('IntersectionObserver' in window))return;
  var sel='.head,.rowhead,.card,.pcard,.steps>div,.stats>div,.split>div,.collage .ph,details,.cta .wrap';
  var items=[].slice.call(document.querySelectorAll(sel)).filter(function(el){
    return !el.parentElement.closest('.reveal')&&!el.closest('.hero2');});
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(!en.isIntersecting)return;
      var el=en.target;el.classList.add('in');io.unobserve(el);
      setTimeout(function(){el.classList.remove('reveal','in');el.style.transitionDelay='';},1300);
    });},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  items.forEach(function(el){
    var i=[].indexOf.call(el.parentNode.children,el);
    el.style.transitionDelay=(Math.min(i,5)*90)+'ms';
    el.classList.add('reveal');io.observe(el);});
})();

/* ===== EXTRA EFFECTS (paste at the very END of assets/main.js, after the last line) ===== */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 1. count-up numbers in the stats rows ("100%", "4", "1 day") */
  if(!reduce&&'IntersectionObserver' in window){
    var nums=[].slice.call(document.querySelectorAll('.stats b')).filter(function(b){return /^\d+/.test(b.textContent.trim());});
    var cio=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;cio.unobserve(e.target);
      var b=e.target,m=b.textContent.trim().match(/^(\d+)(.*)$/),end=parseInt(m[1],10),tail=m[2],t0=null;
      function step(t){if(!t0)t0=t;var p=Math.min((t-t0)/1400,1),v=Math.round(end*(1-Math.pow(1-p,3)));
        b.textContent=v+tail;if(p<1)requestAnimationFrame(step);}
      requestAnimationFrame(step);});},{threshold:.6});
    nums.forEach(function(b){cio.observe(b);});
  }

  /* 3. back-to-top button */
  var up=document.createElement('button');up.className='totop';up.type='button';
  up.setAttribute('aria-label','Back to top');up.innerHTML='&#8593;';
  document.body.appendChild(up);
  up.addEventListener('click',function(){window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});});
  window.addEventListener('scroll',function(){up.classList.toggle('show',(window.pageYOffset||0)>500);},{passive:true});

  /* 4. 3D tilt on cards (mouse devices only) */
  if(!reduce&&window.matchMedia&&window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    document.querySelectorAll('.grid .card,.pcard').forEach(function(c){
      c.classList.add('tilt');
      c.addEventListener('mousemove',function(e){
        var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        c.style.transform='perspective(800px) rotateX('+(-y*6).toFixed(2)+'deg) rotateY('+(x*6).toFixed(2)+'deg) translateY(-5px)';});
      c.addEventListener('mouseleave',function(){c.style.transform='';});
    });
  }

  /* 5. gentle parallax on the home hero image */
  var hv=document.querySelector('.hvis');
  if(hv&&!reduce){window.addEventListener('scroll',function(){
    var y=window.pageYOffset||0;if(y<900){hv.style.transform='translateY('+(y*0.06).toFixed(1)+'px)';}},{passive:true});}

  /* 6. fade out before moving to another page of the site */
  if(!reduce){
    document.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('a[href]');
      if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.button!==0)return;
      var h=a.getAttribute('href');
      if(a.target==='_blank'||!h||h.charAt(0)==='#'||/^(https?:|mailto:|tel:)/i.test(h)||h.indexOf('.html')===-1)return;
      e.preventDefault();document.body.classList.add('leaving');
      setTimeout(function(){window.location.href=a.href;},230);
    });
    window.addEventListener('pageshow',function(){document.body.classList.remove('leaving');});
  }
})();

/* ===== MORE EFFECTS (batch 2) ===== */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 1. typing line in the home hero */
  var hc=document.querySelector('.hero2 .hcopy h1');
  if(hc){
    var line=document.createElement('div');line.className='typed-line';
    line.innerHTML='We take care of <span class="typed"></span><span class="caret"></span>';
    hc.parentNode.insertBefore(line,hc.nextSibling);
    var el=line.querySelector('.typed'),words=['your hiring and recruitment','your medical and dental billing','your software projects','your accounting and books'],w=0,c=0,del=false;
    if(reduce){el.textContent=words[0];}
    else{(function tick(){
      var word=words[w];
      el.textContent=word.slice(0,c);
      if(!del&&c<word.length){c++;setTimeout(tick,70);}
      else if(!del){del=true;setTimeout(tick,1600);}
      else if(c>0){c--;setTimeout(tick,35);}
      else{del=false;w=(w+1)%words.length;setTimeout(tick,300);}
    })();}
  }

  /* 2. word-by-word reveal of the page title on inner pages */
  var h=document.querySelector('.page-hero h1');
  if(h&&!reduce){
    var txt=h.textContent.trim();h.setAttribute('aria-label',txt);
    h.innerHTML=txt.split(/\s+/).map(function(word,i){
      return '<span class="w" aria-hidden="true"><span style="--i:'+i+'">'+word+'</span></span>';}).join(' ');
  }

  /* 3. mouse spotlight on dark areas (mouse devices only) */
  if(!reduce&&window.matchMedia&&window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    document.querySelectorAll('.hero2,.page-hero,section.dark,.cta').forEach(function(box){
      var s=document.createElement('div');s.className='spot';s.setAttribute('aria-hidden','true');box.insertBefore(s,box.firstChild);
      box.addEventListener('mousemove',function(e){
        var r=box.getBoundingClientRect();
        s.style.setProperty('--mx',(e.clientX-r.left)+'px');s.style.setProperty('--my',(e.clientY-r.top)+'px');});
    });
  }

  /* 4. photo curtain wipe */
  if(!reduce&&'IntersectionObserver' in window){
    var pio=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;var p=e.target;pio.unobserve(p);p.classList.add('show');
      setTimeout(function(){p.classList.remove('curtain','show');},1300);});},{threshold:.25});
    document.querySelectorAll('.stack .ph').forEach(function(p){p.classList.add('curtain');pio.observe(p);});
  }

  /* 5. click ripple on buttons */
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.btn,.fbtn');if(!b||reduce)return;
    var r=b.getBoundingClientRect(),d=Math.max(r.width,r.height),s=document.createElement('span');
    s.className='ripple';s.style.width=s.style.height=d+'px';
    s.style.left=(e.clientX-r.left-d/2)+'px';s.style.top=(e.clientY-r.top-d/2)+'px';
    b.appendChild(s);setTimeout(function(){s.remove();},650);
  });

})();


/* ===== SERVICE DETAIL PAGES (batch 3) ===== */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO='IntersectionObserver' in window;

  /* highlight the current section in the sticky in-page menu */
  var links=[].slice.call(document.querySelectorAll('.subnav a'));
  if(links.length&&hasIO){
    var map={};
    links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
    var spy=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;
      links.forEach(function(a){a.classList.remove('active');});
      var a=map[e.target.id];
      if(a){a.classList.add('active');
        var box=a.parentNode;box.scrollTo?box.scrollTo({left:a.offsetLeft-20,behavior:'smooth'}):0;}
    });},{rootMargin:'-30% 0px -60% 0px'});
    links.forEach(function(a){var s=document.getElementById(a.getAttribute('href').slice(1));if(s)spy.observe(s);});
  }

  /* staggered pop-in for check marks, chips, process steps and challenge rows */
  var groups=[].slice.call(document.querySelectorAll('.ticks,.flow,.pills,.ps'));
  groups.forEach(function(g){
    [].slice.call(g.children).forEach(function(c,i){c.style.setProperty('--i',i);});
  });
  if(reduce||!hasIO){groups.forEach(function(g){g.classList.add('seen');});}
  else{
    var sio=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('seen');sio.unobserve(e.target);}});},{threshold:.25});
    groups.forEach(function(g){sio.observe(g);});
  }
})();


/* ===== TABS (medical / dental) ===== */
(function(){
  document.querySelectorAll('.tabs').forEach(function(bar){
    var wrap=bar.parentNode,btns=[].slice.call(bar.querySelectorAll('.tabbtn')),panels=[].slice.call(wrap.querySelectorAll('.tabpanel'));
    function show(i){
      btns.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');});
      panels.forEach(function(p,k){p.hidden=(k!==i);});
    }
    btns.forEach(function(b,i){b.addEventListener('click',function(){show(i);});});
    show(0);
  });
})();


/* ===== TESTIMONIALS (batch 4) ===== */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var preview=/[?&]preview=reviews/.test(window.location.search);
  var SAMPLE=[
    {s:'Recruitment & Staffing',q:'Preview only: a client’s own words about your recruitment work will appear here.',n:'Client name',r:'Company'},
    {s:'Medical & Dental Billing',q:'Preview only: a client’s own words about your billing work will appear here.',n:'Client name',r:'Company'},
    {s:'Software Development',q:'Preview only: a client’s own words about your software work will appear here.',n:'Client name',r:'Company'},
    {s:'Accounting & Bookkeeping',q:'Preview only: a client’s own words about your accounting work will appear here.',n:'Client name',r:'Company'}
  ];
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function initials(n){var p=n.split(/\s+/).filter(Boolean);return ((p[0]||'')[0]+((p.length>1?p[p.length-1][0]:'')||'')).toUpperCase();}

  /* green band under the home hero: client testimonials, or the service names until you add some */
  var hero=document.querySelector('.hero2');
  if(hero){
    var items=[],raw=document.getElementById('reviews-data');
    try{items=JSON.parse(raw?raw.textContent:'[]');}catch(e){items=[];}
    if(preview){items=SAMPLE;}
    var t=document.createElement('div'),one='';t.className='ticker';
    if(items.length){
      t.classList.add('reviews');if(preview){t.classList.add('preview');}
      one=items.map(function(r){
        var q=r.q.length>170?r.q.slice(0,167).replace(/\s+\S*$/,'')+'...':r.q;
        return '<span class="rv"><q>'+esc(q)+'</q><b>'+esc(r.n)+(r.r?', '+esc(r.r):'')+'</b></span>';}).join('');
      var total=items.reduce(function(a,r){return a+Math.min(r.q.length,170);},0);
      t.style.setProperty('--dur',Math.max(30,Math.round(total*.3))+'s');
    }else{
      t.setAttribute('aria-hidden','true');
      ['Recruitment & Staffing','Medical & Dental Billing','Software Development','Accounting & Bookkeeping'].forEach(function(w){one+='<span>'+w+'</span>';});
    }
    var run=reduce?one:one+one;
    t.innerHTML='<div class="ticker-track">'+run+run+'</div>';
    hero.parentNode.insertBefore(t,hero.nextSibling);
  }

  /* portfolio page: fill the empty testimonials block when previewing */
  var sec=document.getElementById('testimonials');
  if(sec&&preview&&sec.hidden){
    sec.querySelector('.tgrid').innerHTML=SAMPLE.map(function(r){
      return '<figure class="tcard"><span class="tq" aria-hidden="true">&ldquo;</span><blockquote>'+esc(r.q)+'</blockquote><figcaption><span class="av">'+initials(r.n)+'</span><span><b>'+esc(r.n)+'</b><em>'+esc(r.r)+'</em></span><span class="tsvc">'+esc(r.s)+'</span></figcaption></figure>';}).join('');
    sec.hidden=false;
  }
})();
/* ===== PHOTO FIX (keep at the very end) ===== */
(function(){
  var photos=document.querySelectorAll('.stack .ph.curtain');
  if(!photos.length||!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(!en.isIntersecting)return;
      io.unobserve(en.target);
      var p=en.target.querySelector('.ph.curtain');
      if(!p)return;
      p.classList.add('show');
      setTimeout(function(){p.classList.remove('curtain','show');},1300);
    });
  },{threshold:.15});
  photos.forEach(function(p){io.observe(p.parentNode);});
})();