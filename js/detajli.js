/* DETAJLI — button markup, section indices and heading counts (see css/detajli.css) */
(function(){
  var ARROW='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 10 10 2M4 2h6v6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>';

  /* 1 · buttons and outlined links: rolling label + arrow module */
  var sel='.btn,.link-cta,.teaser-cta a,.prod-more a';
  [].forEach.call(document.querySelectorAll(sel),function(b){
    if(b.classList.contains('is-enh')||b.classList.contains('l-enh')||b.children.length||b.closest('.nav-toggle'))return;
    var txt=b.textContent.replace(/\s+/g,' ').trim();if(!txt)return;
    txt=txt.replace(/\s*[→›↗]$/,'');
    if(!b.getAttribute('aria-label'))b.setAttribute('aria-label',txt);
    b.textContent='';
    var lab=document.createElement('span');lab.className='b-lab';lab.setAttribute('aria-hidden','true');
    var roll=document.createElement('span');roll.className='b-roll';roll.textContent=txt;roll.setAttribute('data-t',txt);
    lab.appendChild(roll);b.appendChild(lab);
    var ic=document.createElement('span');ic.className='b-ic';ic.setAttribute('aria-hidden','true');ic.innerHTML=ARROW+ARROW;b.appendChild(ic);
    b.classList.add(b.classList.contains('btn')?'is-enh':'l-enh');
    if(!b.classList.contains('btn'))b.classList.add('is-enh-link');
  });
  /* the roll is driven by :hover on .is-enh; outlined links reuse it */
  [].forEach.call(document.querySelectorAll('.l-enh'),function(a){a.classList.add('is-enh')});
  /* …but they keep their own fill, not the button one */
  var st=document.createElement('style');st.textContent='.l-enh.is-enh::before{transform:scaleX(0)}.l-enh.is-enh:hover::before{transform:scaleX(1)}.l-enh.is-enh{padding:14px 22px!important;display:inline-flex;align-items:center}';
  document.head.appendChild(st);

  /* 2 · homepage: section indices (01)…(08) in document order */
  if(document.getElementById('izdelki')){
    var n=0;
    ['izdelki','storitve','sektorji','galerija','onas','poslanstvo','reference','kontakt'].forEach(function(id){
      var s=document.getElementById(id);if(!s)return;
      var k=s.querySelector('.kicker');if(!k)return;
      n++;k.setAttribute('data-idx',(n<10?'0':'')+n);
    });
  }

  /* 3 · counts next to headings */
  function count(h,c){if(!h||!c||h.querySelector('.h-cnt'))return;var s=document.createElement('sup');s.className='h-cnt';s.textContent='('+(c<10?'0':'')+c+')';h.appendChild(s)}
  function q(a){return document.querySelector(a)}function qa(a){return document.querySelectorAll(a).length}
  count(q('#izdelki .pr-head h2'),qa('#izdelki .pr-card'));
  count(q('#storitve h2'),qa('.svc-tab'));
  count(q('#sektorji h2'),qa('.sect-list li'));
  count(q('#galerija h2'),(window.GALERIJA||[]).length);
  count(q('#reference h2'),qa('.rf-card'));
  if(/galerija\.html/.test(location.pathname))count(q('.page-band h1'),(window.GALERIJA||[]).length);
})();
