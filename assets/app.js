// WeFight.AI — shared interactions
(function(){
  // nav scroll state
  var nav=document.querySelector('.nav');
  var onScroll=function(){ if(nav){ nav.classList.toggle('scrolled', window.scrollY>20);} };
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  // mobile menu
  var burger=document.querySelector('.burger'), menu=document.querySelector('.menu');
  if(burger&&menu){
    burger.addEventListener('click',function(){ menu.classList.toggle('open'); });
    menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){menu.classList.remove('open');});});
  }

  // scroll reveal
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} });
  },{threshold:0.12,rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('[data-reveal]').forEach(function(el){io.observe(el);});

  // card glow follows cursor
  document.querySelectorAll('.card').forEach(function(c){
    c.addEventListener('pointermove',function(e){
      var r=c.getBoundingClientRect();
      c.style.setProperty('--mx',(e.clientX-r.left)+'px');
      c.style.setProperty('--my',(e.clientY-r.top)+'px');
    });
  });
})();
