/* PODSTRANI — navbar state + live numbers in the subpage heroes */
(function(){
  var h=document.querySelector('header');
  function upd(){if(h)h.classList.toggle('scrolled',scrollY>40||(document.querySelector('.mobile-menu.open')!==null))}
  upd();addEventListener('scroll',upd,{passive:true});
  var t=document.querySelector('.nav-toggle');if(t)t.addEventListener('click',function(){setTimeout(upd,0)});

  /* Galerija: photo count */
  var c=document.querySelector('[data-sp="gal-count"]');
  if(c&&window.GALERIJA){var n=window.GALERIJA.length;c.textContent=(n<10?'0':'')+n}

  /* Izdelki: product range with counts, straight from data/products.js */
  var list=document.querySelector('[data-sp="cats"]');
  if(list&&window.TG_DATA&&TG_DATA.products){
    var m={},order=[];TG_DATA.products.forEach(function(p){if(p.hidden)return;if(!(p.cat in m)){m[p.cat]=0;order.push(p.cat)}m[p.cat]++});
    list.innerHTML=order.map(function(k){var e=document.createElement('span');e.textContent=k;return '<li><span>'+e.innerHTML+'</span><span class="sp-mono">'+(m[k]<10?'0':'')+m[k]+'</span></li>'}).join('');
  }
})();
