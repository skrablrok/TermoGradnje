import re,sys
f=sys.argv[1]
s=open(f,encoding='utf-8').read()

# ---------- 1. markup ----------
a=s.index('<section class="scene light" id="izdelki"')
b=s.index('</section>',a)+len('</section>')
brick=''
markup='''<section class="scene light" id="izdelki" data-scene="products" data-name="Izdelki">
  <div class="stage">
    <div class="wrap fw">
      <div class="fw-head">
        <div>
          <span class="kicker">Izdelki · prerez stene peči</span>
          <h2 class="disp">Material za vsak sloj, <em>od plamena do plašča</em></h2>
        </div>
        <div class="fw-side">
          <p>Peč ne potrebuje enega materiala, ampak <b>pravo zaporedje slojev</b>. Za vsakega imamo preverjene izdelke.</p>
          <div class="fw-legend"><span>1800 °C</span><i></i><span>60 °C</span></div>
        </div>
      </div>

      <div class="fw-wall">
        <div class="fw-fire" aria-hidden="true"><div class="fw-ft">Plamen<b>1800 °C</b></div><span class="fw-fl">Notranjost peči</span></div>
        <a class="fw-l fw-l1" href="trgovina.html">
          <span class="fw-no" aria-hidden="true">01</span>
          <span class="fw-role">Vroča obloga · do 1800&nbsp;°C</span>
          <h3>Opeke, keramika in prefabrikati</h3>
          <p>Šamotne in visokoglinične opeke, tehnična keramika in prefabricirani elementi po meri.</p>
          <span class="fw-go">Poglej izdelke <i>→</i></span>
        </a>
        <a class="fw-l fw-l2" href="trgovina.html">
          <span class="fw-no" aria-hidden="true">02</span>
          <span class="fw-role">Delovni sloj · do 1600&nbsp;°C</span>
          <h3>Betoni, malte in cementi</h3>
          <p>Ognjevzdržni betoni, malte, kiti in cementi za monolitne obloge in vezanje opeke.</p>
          <span class="fw-go">Poglej izdelke <i>→</i></span>
        </a>
        <a class="fw-l fw-l3" href="trgovina.html">
          <span class="fw-no" aria-hidden="true">03</span>
          <span class="fw-role">Izolacija · do 1260&nbsp;°C</span>
          <h3>Izolacijski materiali in plošče</h3>
          <p>Keramična vlakna, kalcij-silikatne in vermikulitne plošče, ki zadržijo toploto v peči.</p>
          <span class="fw-go">Poglej izdelke <i>→</i></span>
        </a>
        <a class="fw-l fw-l4" href="trgovina.html">
          <span class="fw-no" aria-hidden="true">04</span>
          <span class="fw-role">Plašč · okolica</span>
          <h3>Peči, oprema in orodje</h3>
          <p>Industrijske peči, gorilniki, merilna oprema in orodje za vgradnjo in vzdrževanje.</p>
          <span class="fw-go">Poglej izdelke <i>→</i></span>
        </a>
        <svg class="fw-curve" viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true">
          <defs><linearGradient id="fwg" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#ffd36b"/><stop offset=".62" stop-color="#e05b1f"/><stop offset="1" stop-color="#8b96a5"/></linearGradient></defs>
          <path class="fw-dots" d="M0 150 C 180 152, 250 166, 420 190 S 600 250, 710 300 S 870 328, 1000 332"/>
          <path class="fw-line" d="M0 150 C 180 152, 250 166, 420 190 S 600 250, 710 300 S 870 328, 1000 332"/>
        </svg>
      </div>
      <div class="fw-ruler" aria-hidden="true"><span>← Vroča stran</span><span>Prerez stene peči</span><span>Hladna stran →</span></div>
      <div class="fw-more">
        <p>Ne veste, kateri sloj potrebujete? <em>Izberemo ga skupaj.</em></p>
        <a class="btn btn-primary" href="trgovina.html">Poglej vse izdelke</a>
      </div>
    </div>
  </div>
</section>'''
s=s[:a]+markup+s[b:]

# ---------- 2. css ----------
css=r'''
  /* =========== IZDELKI · prerez stene peči =========== */
  #izdelki .stage > .wrap.fw{display:flex;flex-direction:column;height:100%;padding-block:clamp(18px,3.4vh,40px) clamp(14px,2.6vh,30px);max-width:min(1500px,100%)}
  .fw-head{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-bottom:clamp(14px,2.8vh,34px)}
  .fw-head h2{font-size:clamp(2.2rem,min(4.6vw,8.4vh),5.4rem);line-height:1.04;max-width:none}
  .fw-head h2 em{font-style:normal;color:var(--accent);display:block}
  .fw-side{max-width:400px;flex:none}
  .fw-side p{font-size:1rem;line-height:1.6;color:var(--ink-soft)}
  .fw-side b{color:var(--ink);font-weight:600}
  .fw-legend{display:flex;align-items:center;gap:12px;margin-top:14px;font-family:var(--f-num,var(--f-mono));font-size:.72rem;letter-spacing:.1em;color:var(--ink)}
  .fw-legend i{width:150px;height:7px;background:linear-gradient(90deg,#fff6d8,#ffb13b 18%,#e05b1f 42%,#7a2a10 70%,#2a3340)}

  .fw-wall{position:relative;flex:1;min-height:300px;display:flex;overflow:hidden;background:#1b2430}
  .fw-fire{flex:0 0 14%;position:relative;overflow:hidden;
    background:radial-gradient(130% 70% at 0% 58%,#fffbe8 0%,#ffd36b 18%,#ff8a2a 38%,#e05b1f 56%,#7a2a10 80%,#2b1209 100%)}
  .fw-fire::after{content:"";position:absolute;inset:-20px;background:repeating-linear-gradient(100deg,transparent 0 22px,rgba(255,240,200,.2) 22px 24px);mix-blend-mode:screen;filter:blur(3px);animation:fwHeat 6s linear infinite}
  @keyframes fwHeat{to{transform:translateY(-48px)}}
  .fw-ft{position:absolute;right:16px;bottom:34%;text-align:right;white-space:nowrap;font-family:var(--f-num,var(--f-mono));font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;color:#3a1608;z-index:1}
  .fw-ft b{display:block;font-family:var(--f-display);font-weight:900;font-size:clamp(1.6rem,2.3vw,2.8rem);letter-spacing:0;line-height:1;color:#fffaf0;text-shadow:0 2px 26px rgba(120,30,0,.6);margin-top:4px}
  .fw-fl{position:absolute;right:14px;bottom:18px;font-family:var(--f-num,var(--f-mono));font-size:.66rem;letter-spacing:.16em;text-transform:uppercase;color:#fff3dc;writing-mode:vertical-rl;transform:rotate(180deg);z-index:1}

  .fw-l{position:relative;flex:1 1 0;min-width:0;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:0 clamp(16px,1.8vw,30px) clamp(16px,3vh,30px);overflow:hidden;
    transition:flex-grow .6s cubic-bezier(.7,0,.2,1);border-left:2px solid rgba(19,26,36,.7)}
  .fw-l::before{content:"";position:absolute;inset:0;z-index:0;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
  .fw-l::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(14,18,25,.95) 0%,rgba(14,18,25,.74) 40%,rgba(14,18,25,0) 70%);transition:.5s}
  .fw-l > *{position:relative;z-index:2}
  .fw-l1{flex-grow:1.3}.fw-l2{flex-grow:1}.fw-l3{flex-grow:1.15}.fw-l4{flex-grow:.8}
  .fw-l1::before{background-color:#c9652e;background-image:linear-gradient(90deg,rgba(255,220,160,.55),rgba(255,160,70,.15) 45%,transparent),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='56'%3E%3Cg fill='none' stroke='%23ecd2b4' stroke-width='3'%3E%3Cpath d='M0 1.5H120M0 29.5H120M1.5 0V28M61.5 28V56'/%3E%3C/g%3E%3C/svg%3E");background-size:100% 100%,120px 56px}
  .fw-l2::before{background-color:#9c8f80;background-image:linear-gradient(90deg,rgba(224,91,31,.35),transparent 80%),radial-gradient(circle at 20% 30%,rgba(255,255,255,.35) 1.5px,transparent 2px),radial-gradient(circle at 70% 60%,rgba(40,30,20,.45) 2px,transparent 2.6px),radial-gradient(circle at 40% 80%,rgba(255,255,255,.25) 1px,transparent 1.6px),radial-gradient(circle at 85% 15%,rgba(40,30,20,.35) 3px,transparent 3.6px);background-size:100% 100%,23px 23px,31px 31px,17px 17px,47px 47px}
  .fw-l3::before{background-color:#e9e4d8;background-image:linear-gradient(90deg,rgba(224,91,31,.12),transparent 60%),repeating-linear-gradient(8deg,transparent 0 6px,rgba(150,140,120,.35) 6px 7px),repeating-linear-gradient(-14deg,transparent 0 9px,rgba(255,255,255,.8) 9px 10px),repeating-linear-gradient(3deg,transparent 0 13px,rgba(120,110,95,.25) 13px 14px)}
  .fw-l4::before{background-color:#36404d;background-image:radial-gradient(circle,#8b96a5 0 3px,#1d242e 3.6px,transparent 4.5px),linear-gradient(90deg,rgba(255,255,255,.08),rgba(0,0,0,.25)),repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 1px,transparent 1px 4px);background-size:56px 70px,100% 100%,100% 100%;background-position:28px 30px,0 0,0 0}
  .fw-no{position:absolute;top:13%;left:clamp(16px,1.8vw,30px);font-family:var(--f-display);font-weight:900;font-size:clamp(4rem,min(7vw,13vh),8rem);line-height:1;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.55);transition:-webkit-text-stroke-color .3s}
  .fw-l3 .fw-no{-webkit-text-stroke-color:rgba(19,26,36,.4)}
  .fw-role{font-family:var(--f-num,var(--f-mono));font-size:.7rem;letter-spacing:.15em;text-transform:uppercase;color:#ffb27f;margin-bottom:8px}
  .fw-l h3{font-family:var(--f-display);font-weight:800;text-transform:uppercase;font-size:clamp(1.5rem,min(2.1vw,4.4vh),2.4rem);line-height:1.06;margin-bottom:10px;max-width:12ch}
  .fw-l p{font-size:.88rem;line-height:1.5;color:#cdd4dc;max-width:34ch;margin-bottom:14px}
  .fw-go{align-self:flex-start;display:inline-flex;gap:10px;font-weight:600;font-size:.88rem;border-bottom:1px solid rgba(255,255,255,.35);padding-bottom:5px;transition:border-color .3s}
  .fw-go i{font-style:normal;color:var(--accent);transition:transform .3s}
  @media (hover:hover) and (min-width:961px){
    .fw-wall:hover .fw-l{flex-grow:.85}
    .fw-wall .fw-l:hover{flex-grow:1.7}
  }
  .fw-l:hover::before{transform:scale(1.04)}
  .fw-l:hover .fw-no{-webkit-text-stroke-color:var(--accent)}
  .fw-l:hover .fw-go{border-color:var(--accent)}
  .fw-l:hover .fw-go i{transform:translateX(4px)}
  .fw-l:focus-visible{outline:3px solid var(--accent);outline-offset:-3px}

  .fw-curve{position:absolute;inset:0;width:100%;height:100%;z-index:3;pointer-events:none}
  .fw-curve path{fill:none;vector-effect:non-scaling-stroke}
  .fw-line{stroke:url(#fwg);stroke-width:3}
  .fw-dots{stroke:rgba(255,255,255,.4);stroke-width:8;stroke-dasharray:1 14;stroke-linecap:round}
  .fw-read{position:absolute;z-index:4;font-family:var(--f-num,var(--f-mono));font-size:.7rem;letter-spacing:.08em;color:var(--ink);background:#f6f3ee;padding:4px 8px;transform:translate(-50%,-150%);white-space:nowrap;pointer-events:none}
  .fw-read::after{content:"";position:absolute;left:50%;bottom:-6px;width:1px;height:6px;background:var(--ink)}
  .fw-ruler{display:flex;justify-content:space-between;padding-top:10px;font-family:var(--f-num,var(--f-mono));font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft)}
  .fw-more{display:flex;justify-content:space-between;align-items:center;gap:24px;margin-top:clamp(10px,2vh,22px)}
  .fw-more p{font-family:var(--f-display);font-weight:800;text-transform:uppercase;font-size:clamp(1.2rem,1.8vw,1.9rem);line-height:1.1;color:var(--ink)}
  .fw-more em{font-style:normal;color:var(--accent)}
  @media (max-height:820px) and (min-width:961px){.fw-l p{display:none}.fw-side p{font-size:.92rem}}
  @media (max-height:700px) and (min-width:961px){.fw-ruler{display:none}.fw-legend{display:none}}

  /* tablet & phone: layers stacked top→bottom, fire on top */
  @media (max-width:960px){
    .fw-head{flex-direction:column;align-items:flex-start;gap:10px}
    .fw-side p{display:none}.fw-legend{margin-top:0}
    .fw-wall{flex-direction:column}
    .fw-fire{flex:0 0 46px}
    .fw-ft{bottom:auto;top:50%;transform:translateY(-50%);right:auto;left:16px;display:flex;align-items:baseline;gap:10px}
    .fw-ft b{font-size:1.5rem;margin:0}
    .fw-fl{display:none}
    .fw-l{flex:1 1 0;border-left:0;border-top:2px solid rgba(19,26,36,.7);padding:10px 16px;justify-content:center}
    .fw-l::after{background:linear-gradient(90deg,rgba(14,18,25,.92) 0%,rgba(14,18,25,.7) 60%,rgba(14,18,25,.35) 100%)}
    .fw-no{top:50%;left:auto;right:14px;transform:translateY(-50%);font-size:2.6rem}
    .fw-l3 .fw-no{-webkit-text-stroke-color:rgba(19,26,36,.4)}
  .fw-role{font-size:.6rem;margin-bottom:4px}
    .fw-l h3{font-size:1.15rem;margin-bottom:4px;max-width:none}
    .fw-l p,.fw-go,.fw-curve,.fw-read,.fw-ruler{display:none}
    .fw-more p{display:none}.fw-more{justify-content:flex-start}
  }
  @media (min-width:600px) and (max-width:960px){
    .fw-l{padding:14px 24px}.fw-role{font-size:.68rem}.fw-l h3{font-size:1.6rem}
    .fw-l p{display:block;margin:4px 0 0;font-size:.9rem;max-width:46ch}
    .fw-no{font-size:4rem}.fw-fire{flex-basis:56px}
  }
  .rm #izdelki .fw-l,.rm #izdelki .fw-head,.rm #izdelki .fw-more,.rm #izdelki .fw-read{clip-path:none!important;opacity:1!important;transform:none!important}
  .rm #izdelki .fw-line{clip-path:none!important}
  .rm .fw-wall{min-height:560px}
  @media (max-width:960px){.rm .fw-wall{min-height:420px}}
'''
i=s.index('</style>',s.index('/* šumniki'))
s=s[:i]+css+s[i:]

# ---------- 3. js ----------
a=s.index('  /* 4 · PRODUCTS')
b=s.index('  /* 8 · MISSION')
js='''  /* 4 · PRODUCTS — a furnace wall in section: layers fill in from the flame outwards, the temperature curve draws across */
  (function(){
    var st=document.querySelector('#izdelki .stage'),head=document.querySelector('.fw-head'),more=document.querySelector('.fw-more'),
        wall=document.querySelector('.fw-wall'),layers=[].slice.call(document.querySelectorAll('.fw-l')),
        line=document.querySelector('.fw-line'),temps=['1750 °C','1580 °C','1150 °C','280 °C'],reads=[],L=1;
    try{L=line.getTotalLength()}catch(e){}
    var dots=document.querySelector('.fw-dots');
    layers.forEach(function(l,k){var r=document.createElement('span');r.className='fw-read';r.textContent=temps[k];wall.appendChild(r);reads.push(r)});
    /* sample the curve once (viewBox units) so readings can sit on it at any size */
    var samp=[];for(var k=0;k<=200;k++){var pt=line.getPointAtLength(L*k/200);samp.push([pt.x,pt.y])}
    function yAt(x){for(var k=1;k<samp.length;k++){if(samp[k][0]>=x){var a=samp[k-1],b=samp[k],t=(x-a[0])/Math.max(.001,b[0]-a[0]);return a[1]+(b[1]-a[1])*t}}return samp[samp.length-1][1]}
    var lastW=0,lastH=0,lastSig='';
    function place(){
      var W=wall.clientWidth,H=wall.clientHeight,sig=layers.map(function(l){return l.offsetLeft}).join(',');
      if(W===lastW&&H===lastH&&sig===lastSig)return;lastW=W;lastH=H;lastSig=sig;
      layers.forEach(function(l,k){var x=l.offsetLeft+46;reads[k].style.left=x+'px';reads[k].style.top=(yAt(x/W*1000)/1000*H)+'px'});
    }
    addEventListener('resize',function(){lastW=0});
    wall.addEventListener('transitionend',function(){lastW=0;place()});
    /* follow the readings while the hovered layer widens */
    var follow=0;function loop(){lastW=0;place();if(performance.now()<follow)requestAnimationFrame(loop)}
    wall.addEventListener('mouseover',function(){var go=performance.now()>=follow;follow=performance.now()+750;if(go)requestAnimationFrame(loop)});
    wall.addEventListener('mouseleave',function(){var go=performance.now()>=follow;follow=performance.now()+750;if(go)requestAnimationFrame(loop)});
    S.products={run:function(p){
      var iris=eio(seg(p,0,.12));st.style.setProperty('--iris',(iris*150).toFixed(2)+'%');
      var h=eo(seg(p,.04,.18));head.style.opacity=h;head.style.transform='translate3d(0,'+((1-h)*50).toFixed(1)+'px,0)';
      layers.forEach(function(l,k){
        var e=eio(seg(p,.12+k*.07,.34+k*.07));
        l.style.clipPath='inset(0 '+((1-e)*100).toFixed(2)+'% 0 0)';
        var t=eo(seg(p,.22+k*.07,.4+k*.07));
        [].forEach.call(l.children,function(c){c.style.opacity=t;c.style.transform='translate3d(0,'+((1-t)*24).toFixed(1)+'px,0)'});
      });
      var c=eio(seg(p,.3,.62));line.style.clipPath='inset(0 '+((1-c)*100).toFixed(2)+'% 0 0)';dots.style.opacity=c.toFixed(3);
      place();
      reads.forEach(function(r,k){var q=eo(seg(p,.32+k*.08,.4+k*.08));r.style.opacity=q});
      var m=eo(seg(p,.56,.7));more.style.opacity=m;more.style.transform='translate3d(0,'+((1-m)*20).toFixed(1)+'px,0)';
    }};
  })();

'''
s=s[:a]+js+s[b:]
open(f,'w',encoding='utf-8').write(s)
print('patched',f)
