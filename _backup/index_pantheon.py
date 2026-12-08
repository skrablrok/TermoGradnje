import sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
links={'fw-l1':'Opeke,Keramika,Prefabrikati','fw-l2':'Betoni,Malte%20in%20kiti,Cementi','fw-l3':'Izolacijski%20materiali,Plo%C5%A1%C4%8De%20in%20moduli,Tesnila%20in%20tkanine','fw-l4':'Pe%C4%8Di%20in%20oprema,Orodje'}
for c,k in links.items():
    a=f'<a class="fw-l {c}" href="trgovina.html">'
    assert s.count(a)==1,a
    s=s.replace(a,f'<a class="fw-l {c}" href="trgovina.html?kat={k}">')
js='''<script>
/* "Povprašajte za ta izdelek" na strani Izdelki → izdelek se vpiše v sporočilo */
(function(){try{var q=new URLSearchParams(location.search).get('izdelek'),t=document.getElementById('f-sporocilo');
if(q&&t&&!t.value)t.value='Pozdravljeni, zanima me izdelek: '+q.slice(0,120)+'\\n\\n';}catch(e){}})();
</script>
</body>'''
assert s.count('</body>')==1
s=s.replace('</body>',js)
open(f,'w',encoding='utf-8').write(s); print('ok',f)
