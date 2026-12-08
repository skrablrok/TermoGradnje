import sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
reps=[
# css: collision helpers
("  .fw-curve{position:absolute;",
 "  .fw-no.off{display:none}\n  .fw-wall.tight .fw-l p{display:none}\n  .fw-wall.short .fw-fl{display:none}\n  .fw-curve{position:absolute;"),
# phones / tablets: keep text clear of the number on the right
("    .fw-no{top:50%;left:auto;right:14px;transform:translateY(-50%);font-size:2.6rem}",
 "    .fw-l{padding-right:72px}\n    .fw-no{top:50%!important;left:auto;right:14px;transform:translateY(-50%);font-size:2.6rem!important}"),
("    .fw-no{font-size:4rem}.fw-fire{flex-basis:56px}",
 "    .fw-l{padding-right:112px}\n    .fw-no{font-size:4rem!important}.fw-fire{flex-basis:56px}"),
# js: keep numbers, readings and text in separate bands
("""      layers.forEach(function(l,k){var x=l.offsetLeft+46;reads[k].style.left=x+'px';reads[k].style.top=(yAt(x/W*1000)/1000*H)+'px'});
    }""",
"""      layers.forEach(function(l,k){var x=l.offsetLeft+46;reads[k].style.left=x+'px';reads[k].style.top=(yAt(x/W*1000)/1000*H)+'px'});
      if(matchMedia('(max-width:960px)').matches){nums.forEach(function(n){n.classList.remove('off');n.style.top='';n.style.fontSize=''});return}
      /* bands, top to bottom: temperature curve → big number → text. Never let two of them overlap. */
      function band(){
        var worst=1e9;
        layers.forEach(function(l,k){
          var x0=l.offsetLeft,x1=x0+l.offsetWidth,
              curveBottom=Math.max(yAt(x0/W*1000),yAt(x1/W*1000))/1000*H+10,
              textTop=l.querySelector('.fw-role').offsetTop,
              gap=textTop-12-(curveBottom+10),n=nums[k];
          worst=Math.min(worst,textTop-curveBottom);
          var fs=Math.min(128,W*.07,gap/0.92);
          if(fs<44){n.classList.add('off')}else{n.classList.remove('off');n.style.fontSize=fs.toFixed(0)+'px';n.style.top=(curveBottom+10).toFixed(0)+'px'}
        });
        return worst;
      }
      wall.classList.remove('tight');
      if(band()<70){wall.classList.add('tight');band()}
      /* fire panel: drop the vertical label if it would touch the temperature */
      var ft=wall.querySelector('.fw-ft'),fl=wall.querySelector('.fw-fl');wall.classList.remove('short');
      if(ft.offsetTop+ft.offsetHeight+16>fl.offsetTop)wall.classList.add('short');
    }"""),
("        line=document.querySelector('.fw-line'),",
 "        line=document.querySelector('.fw-line'),nums=[].slice.call(document.querySelectorAll('.fw-no')),"),
("    addEventListener('resize',function(){lastW=0});\n    wall.addEventListener('transitionend'",
 "    addEventListener('resize',function(){lastW=0});\n    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){lastW=0;place()});\n    wall.addEventListener('transitionend'"),
]
for a,b in reps:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(f,'w',encoding='utf-8').write(s); print('fixed',f)
