(function(){
  /* mobile menu */
  var burger=document.querySelector('.burger');
  if(burger){burger.addEventListener('click',function(){
    var n=document.querySelector('nav');var o=n.classList.toggle('open');
    this.setAttribute('aria-expanded',o);});}

  /* contact form -> opens visitor's email app */
  var f=document.getElementById('contact-form');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();
    var d=new FormData(f);
    var body='Name: '+d.get('name')+'\nCompany: '+d.get('company')+'\nPhone: '+d.get('phone')+'\nService: '+d.get('service')+'\n\n'+d.get('message');
    window.location.href='mailto:info@atriviotechnologies.com?subject='+encodeURIComponent('Website enquiry: '+d.get('service'))+'&body='+encodeURIComponent(body);
    document.getElementById('sent').style.display='block';
  });}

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

/* ===== EXTRA EFFECTS ===== */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* count-up numbers */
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

  /* services ticker under the home hero */
  var hero=document.querySelector('.hero2');
  if(hero){
    var words=['Staffing Solutions','Cloud Solutions','Medical Billing','Accounting & Bookkeeping'];
    var html='';for(var i=0;i<2;i++){words.forEach(function(w){html+='<span>'+w+'</span>';});}
    var t=document.createElement('div');t.className='ticker';t.setAttribute('aria-hidden','true');
    t.innerHTML='<div class="ticker-track">'+html+html+'</div>';
    hero.parentNode.insertBefore(t,hero.nextSibling);
  }

  /* back-to-top button */
  var up=document.createElement('button');up.className='totop';up.type='button';
  up.setAttribute('aria-label','Back to top');up.innerHTML='&#8593;';
  document.body.appendChild(up);
  up.addEventListener('click',function(){window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});});
  window.addEventListener('scroll',function(){up.classList.toggle('show',(window.pageYOffset||0)>500);},{passive:true});

  /* 3D tilt on cards (mouse devices only) */
  if(!reduce&&window.matchMedia&&window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    document.querySelectorAll('.grid .card,.pcard').forEach(function(c){
      c.classList.add('tilt');
      c.addEventListener('mousemove',function(e){
        var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        c.style.transform='perspective(800px) rotateX('+(-y*6).toFixed(2)+'deg) rotateY('+(x*6).toFixed(2)+'deg) translateY(-5px)';});
      c.addEventListener('mouseleave',function(){c.style.transform='';});
    });
  }

  /* gentle parallax on the home hero image */
  var hv=document.querySelector('.hvis');
  if(hv&&!reduce){window.addEventListener('scroll',function(){
    var y=window.pageYOffset||0;if(y<900){hv.style.transform='translateY('+(y*0.06).toFixed(1)+'px)';}},{passive:true});}

  /* fade out before moving to another page */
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

  /* typing line in the home hero */
  var hc=document.querySelector('.hero2 .hcopy h1');
  if(hc){
    var line=document.createElement('div');line.className='typed-line';
    line.innerHTML='We take care of <span class="typed"></span><span class="caret"></span>';
    hc.parentNode.insertBefore(line,hc.nextSibling);
    var el=line.querySelector('.typed'),words=['your hiring and staffing','your cloud systems','your medical billing','your accounting and books'],w=0,c=0,del=false;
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

  /* word-by-word reveal of the page title */
  var h=document.querySelector('.page-hero h1');
  if(h&&!reduce){
    var txt=h.textContent.trim();h.setAttribute('aria-label',txt);
    h.innerHTML=txt.split(/\s+/).map(function(word,i){
      return '<span class="w" aria-hidden="true"><span style="--i:'+i+'">'+word+'</span></span>';}).join(' ');
  }

  /* mouse spotlight on dark areas */
  if(!reduce&&window.matchMedia&&window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    document.querySelectorAll('.hero2,.page-hero,section.dark,.cta').forEach(function(box){
      var s=document.createElement('div');s.className='spot';s.setAttribute('aria-hidden','true');box.insertBefore(s,box.firstChild);
      box.addEventListener('mousemove',function(e){
        var r=box.getBoundingClientRect();
        s.style.setProperty('--mx',(e.clientX-r.left)+'px');s.style.setProperty('--my',(e.clientY-r.top)+'px');});
    });
  }

  /* photo curtain wipe */
  if(!reduce&&'IntersectionObserver' in window){
    var pio=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;var p=e.target;pio.unobserve(p);p.classList.add('show');
      setTimeout(function(){p.classList.remove('curtain','show');},1300);});},{threshold:.25});
    document.querySelectorAll('.stack .ph').forEach(function(p){p.classList.add('curtain');pio.observe(p);});
  }

  /* click ripple on buttons */
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.btn,.fbtn');if(!b||reduce)return;
    var r=b.getBoundingClientRect(),d=Math.max(r.width,r.height),s=document.createElement('span');
    s.className='ripple';s.style.width=s.style.height=d+'px';
    s.style.left=(e.clientX-r.left-d/2)+'px';s.style.top=(e.clientY-r.top-d/2)+'px';
    b.appendChild(s);setTimeout(function(){s.remove();},650);
  });

  /* contact form button feedback */
  var f=document.getElementById('contact-form');
  if(f){f.addEventListener('submit',function(){
    var bt=f.querySelector('button[type=submit]');if(!bt)return;
    var old=bt.textContent;bt.textContent='Opening your email app...';bt.disabled=true;
    setTimeout(function(){bt.textContent=old;bt.disabled=false;},3500);});}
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