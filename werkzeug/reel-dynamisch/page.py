import base64
F="/mnt/skills/examples/canvas-design/canvas-fonts/"
b=lambda p: base64.b64encode(open(p,'rb').read()).decode()
BERG="data:image/png;base64,"+b("/home/claude/social-media-dateien-/logo/berg_creme.png")
D=32.5
HTML=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Lora;src:url(data:font/ttf;base64,{b(F+'Lora-Bold.ttf')});font-weight:700}}
@font-face{{font-family:WS;src:url(data:font/ttf;base64,{b(F+'WorkSans-Regular.ttf')});font-weight:400}}
@font-face{{font-family:WS;src:url(data:font/ttf;base64,{b(F+'WorkSans-Bold.ttf')});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#112337}}
#st{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#112337;color:#F5E7CA;font-family:WS}}
#glow{{position:absolute;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(201,164,106,.16),rgba(201,164,106,0) 62%);left:-160px;top:200px}}
#bigberg{{position:absolute;width:1500px;left:-210px;top:1250px;opacity:.07}}
#logo{{position:absolute;top:210px;left:50%;width:150px;margin-left:-75px}}
#bar{{position:absolute;top:150px;left:96px;width:888px;height:6px;background:rgba(245,231,202,.15);border-radius:3px}}
#bar i{{display:block;height:100%;width:0;background:#C9A46A;border-radius:3px}}
.sc{{position:absolute;left:0;top:0;width:1080px;height:1920px;padding:560px 96px 0;opacity:0}}
.a{{opacity:0;will-change:transform}}
.k{{font-size:30px;letter-spacing:6px;text-transform:uppercase;color:#C9A46A;font-weight:700;margin-bottom:38px}}
h2{{font-family:Lora;font-size:88px;line-height:1.14;font-weight:700}}
.g{{color:#C9A46A}}
.hl{{background-image:linear-gradient(rgba(201,164,106,.30),rgba(201,164,106,.30));background-repeat:no-repeat;background-position:0 88%;background-size:0% 42%;padding:0 6px;margin:0 -6px}}
p{{font-size:46px;line-height:1.45;margin-top:44px}}
.row{{display:flex;justify-content:space-between;align-items:center;font-size:46px;padding:30px 34px;border-radius:16px;margin-top:22px;background:rgba(245,231,202,.06);position:relative;overflow:hidden}}
.row .m{{position:absolute;left:0;top:0;bottom:0;width:0;background:rgba(201,164,106,.28)}}
.row span{{position:relative}} .row b{{position:relative;color:#C9A46A}}
.doc{{font-size:28px;letter-spacing:4px;color:rgba(245,231,202,.6);text-transform:uppercase;margin-top:60px}}
.chips{{display:flex;gap:18px;margin-top:56px;flex-wrap:wrap}}
.chip{{font-size:34px;font-weight:700;padding:16px 26px;border:3px solid #C9A46A;border-radius:40px;color:#C9A46A}}
.gauge{{margin-top:70px}} .gl{{display:flex;justify-content:space-between;font-size:32px;color:rgba(245,231,202,.7);margin-bottom:16px}}
.gt{{height:34px;border-radius:17px;background:rgba(245,231,202,.12);overflow:hidden}} .gf{{height:100%;width:86%;border-radius:17px;background:#C9A46A}}
.cta{{display:inline-block;margin-top:70px;font-size:48px;font-weight:700;background:#C9A46A;color:#112337;padding:30px 50px;border-radius:60px}}
svg.ck{{width:150px;height:150px;margin-bottom:40px}}
</style></head><body><div id=st>
<div id=glow></div><img id=bigberg src="{BERG}"><div id=bar><i></i></div><img id=logo src="{BERG}">

<div class=sc data-s="0" data-e="5.2">
 <div class="k a" data-t="0.35">Bevor Sie anfragen</div>
 <h2><span class=a data-t="0.45" style="display:block">Die Bank sieht mehr,</span>
 <span class="a g" data-t="2.95" style="display:block"><span class=hl data-h="3.5">als viele denken.</span></span></h2>
</div>

<div class=sc data-s="5.2" data-e="12.8">
 <div class="k a" data-t="5.35">Kontoauszüge</div>
 <div class="row a" data-t="5.45"><div class=m data-m="5.8"></div><span>Ratenkredit</span><b>– 289 €</b></div>
 <div class="row a" data-t="7.45"><div class=m data-m="7.8"></div><span>Dispo</span><b>– 1.240 €</b></div>
 <div class="row a" data-t="8.95"><div class=m data-m="9.2"></div><span>Handy-Rate</span><b>– 39 €</b></div>
 <h2 class=a data-t="10.3" style="font-size:72px;margin-top:70px">Jede Rate <span class="g hl" data-h="10.8">zählt mit.</span></h2>
 <div class="doc a" data-t="5.6">Beispielwerte</div>
</div>

<div class=sc data-s="12.8" data-e="21.2">
 <div class="k a" data-t="13.0">Schufa</div>
 <h2><span class=a data-t="13.1" style="display:block">Viele Kreditanfragen</span>
 <span class="a g" data-t="14.6" style="display:block">können den Score drücken.</span></h2>
 <div class=chips><div class="chip a" data-p="15.6">Anfrage 1</div><div class="chip a" data-p="16.2">Anfrage 2</div><div class="chip a" data-p="16.8">Anfrage 3</div><div class="chip a" data-p="17.4">Anfrage 4</div></div>
 <div class="gauge a" data-t="15.2"><div class=gl><span>Score</span><span>schematisch</span></div><div class=gt><div class=gf id=gf></div></div></div>
 <p class=a data-t="19.5">Zum Beispiel über Vergleichsportale.</p>
</div>

<div class=sc data-s="21.2" data-e="26.6">
 <svg class="ck a" data-p="21.5" viewBox="0 0 100 100"><circle cx=50 cy=50 r=44 fill=none stroke="#C9A46A" stroke-width=6 id=cc stroke-dasharray="277" stroke-dashoffset="277"/><path d="M30 52 L45 66 L71 38" fill=none stroke="#C9A46A" stroke-width=7 stroke-linecap=round stroke-linejoin=round id=cp stroke-dasharray="60" stroke-dashoffset="60"/></svg>
 <div class="k a" data-t="21.6">Mein Tipp</div>
 <h2 class=a data-t="22.6">Vorher selbst <span class="g hl" data-h="23.4">in die Schufa schauen.</span></h2>
 <p class=a data-t="24.6">Zum Beispiel kostenlos mit der App <b class=g>Bonify</b>.</p>
</div>

<div class=sc data-s="26.6" data-e="99">
 <div class="k a" data-t="26.8">Erst sprechen, dann zur Bank</div>
 <h2><span class=a data-t="27.35" style="display:block">Wir gehen Ihre Unterlagen</span>
 <span class="a g" data-t="28.95" style="display:block"><span class=hl data-h="29.4">in Ruhe durch.</span></span></h2>
 <p class=a data-t="30.2">Kostenloses Erstgespräch</p>
 <div class="cta a" data-p="31.0" id=cta>Link im Profil</div>
</div>
</div>
<script>
const D={D};
const cl=(x)=>Math.max(0,Math.min(1,x));
const eo=(x)=>1-Math.pow(1-x,3);
const back=(x)=>{{const c=1.7;x=x-1;return 1+(c+1)*x*x*x+c*x*x}};
window.R=function(t){{
 document.querySelector('#bar i').style.width=(cl(t/D)*100)+'%';
 const g=document.getElementById('glow');g.style.transform=`translate(${{Math.sin(t*0.25)*120}}px,${{Math.cos(t*0.19)*160}}px)`;
 const bb=document.getElementById('bigberg');bb.style.transform=`scale(${{1+t*0.004}}) translateX(${{-t*3}}px)`;
 document.querySelectorAll('.sc').forEach(s=>{{
  const a=+s.dataset.s,e=+s.dataset.e;
  const i=eo(cl((t-a)/0.45)), o=cl((t-(e-0.35))/0.35);
  s.style.opacity=(i*(1-o)).toFixed(3);
  s.style.transform=`translateY(${{(1-i)*90-eo(o)*120}}px)`;
 }});
 document.querySelectorAll('[data-t]').forEach(el=>{{
  const x=eo(cl((t-(+el.dataset.t))/0.55));
  el.style.opacity=x; el.style.transform=`translateY(${{(1-x)*50}}px)`; el.style.filter=`blur(${{(1-x)*8}}px)`;
 }});
 document.querySelectorAll('[data-p]').forEach(el=>{{
  const r=cl((t-(+el.dataset.p))/0.45); const x=r>0?back(r):0;
  el.style.opacity=cl(r*2.5); el.style.transform=`scale(${{0.4+0.6*x}})`;
 }});
 document.querySelectorAll('[data-h]').forEach(el=>{{
  el.style.backgroundSize=(eo(cl((t-(+el.dataset.h))/0.6))*100)+'% 42%';
 }});
 document.querySelectorAll('[data-m]').forEach(el=>{{
  el.style.width=(eo(cl((t-(+el.dataset.m))/0.6))*100)+'%';
 }});
 const gs=eo(cl((t-15.8)/2.6)); document.getElementById('gf').style.width=(86-gs*44)+'%';
 document.getElementById('gf').style.background=gs>0.5?'#C98A5A':'#C9A46A';
 document.getElementById('cc').style.strokeDashoffset=277*(1-eo(cl((t-21.6)/0.7)));
 document.getElementById('cp').style.strokeDashoffset=60*(1-eo(cl((t-22.2)/0.4)));
 if(t>31.5){{document.getElementById('cta').style.transform=`scale(${{1+0.035*Math.sin((t-31.5)*5)}})`;}}
}};
</script></body></html>"""
open("/home/claude/dyn/reel.html","w").write(HTML)
