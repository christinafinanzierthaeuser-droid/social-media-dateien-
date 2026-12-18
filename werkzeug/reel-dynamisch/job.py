from lib import make
css=""".tl{position:relative;padding-left:70px}
.tl .ln{position:absolute;left:14px;top:40px;width:4px;height:0;background:#C9A46A;border-radius:2px}
.tl .it{position:relative;font-family:Lora;font-weight:700;font-size:84px;line-height:1.1;margin-bottom:46px}
.tl .it:before{content:'';position:absolute;left:-70px;top:30px;width:32px;height:32px;border-radius:50%;background:#C9A46A}
.q{font-family:Lora;font-weight:700;font-size:92px;line-height:1.14;min-height:320px}
.bk{display:flex;gap:20px;margin-top:22px}
.bk span{font-size:32px;font-weight:700;padding:12px 22px;border-radius:30px}
.y{background:rgba(201,164,106,.22);color:#E8C98F}.n{background:rgba(245,231,202,.08);color:rgba(245,231,202,.55)}
.big{font-family:Lora;font-weight:700;font-size:260px;line-height:1;color:#C9A46A}
.gl{display:flex;justify-content:space-between;font-size:28px;color:rgba(245,231,202,.6);margin-top:14px}
"""
sc="""
<div class=sc data-s="0" data-e="8.5">
 <div class="k a" data-t="0.2">Job · Kinder · Haus</div>
 <div class=tl><div class=ln id=ln></div>
  <div class="it a" data-x="0.3">Neuer Job.</div>
  <div class="it a" data-x="1.6">Zweites Kind.</div>
  <div class="it a g" data-x="4.1"><span class=hl data-h="4.7">Und dann das Haus.</span></div>
 </div>
 <p class=a data-t="6.3">Alles gleichzeitig.</p>
</div>

<div class=sc data-s="8.5" data-e="15.0">
 <div class="k a" data-t="8.75">Falscher Moment?</div>
 <div class=q data-type="10.7,12.9">„Die Bank sagt bestimmt nein.“</div>
</div>

<div class=sc data-s="15.0" data-e="18.2">
 <h2 class="a g" data-p="15.25" style="font-size:110px;margin-top:80px">Das kommt <span class=hl data-h="16.5">auf die Bank an.</span></h2>
</div>

<div class=sc data-s="18.2" data-e="24.8">
 <div class="k a" data-t="18.3">Banken rechnen unterschiedlich</div>
 <div class="box a" data-x="18.4"><b>Probezeit</b>Manche finanzieren, andere nicht.
  <div class=bk><span class="y a" data-p="19.6">Bank A: ja</span><span class="n a" data-p="20.1">Bank B: nein</span></div></div>
 <div class="box a" data-x="21.45"><b>Elternzeit</b>Oft zählt das Gehalt nach der Rückkehr.</div>
</div>

<div class=sc data-s="24.8" data-e="28.6">
 <div class="k a" data-t="24.9">Was zählt als Einkommen?</div>
 <div class="box a" data-x="25.0"><b>Kindergeld</b>Zählt bei vielen Banken mit.<div class=gt><div class=gf data-fill="25.5,1.0,100"></div></div></div>
 <div class="box a" data-x="26.9"><b>Elterngeld</b>Oft nur eingeschränkt.<div class=gt><div class=gf data-fill="27.4,1.0,45"></div></div></div>
 <div class="gl a" data-t="25.6"><span></span><span>schematisch</span></div>
</div>

<div class=sc data-s="28.6" data-e="33.7">
 <div class="k a" data-t="28.8">Unabhängig</div>
 <div class="a" data-t="29.1"><span class=big><span data-count="29.2,31.4,500">0</span>+</span></div>
 <h2 class=a data-t="29.4" style="font-size:72px">Banken im Vergleich.</h2>
 <p class=a data-t="32.4">Ich suche die, <b class="g hl" data-h="32.9">die zu Ihrem Leben passt.</b></p>
</div>

<div class=sc data-s="33.7" data-e="99">
 <div class="k a" data-t="33.8">Neu-Anspach · Hochtaunus</div>
 <h2 class=a data-t="33.9">Schreiben Sie mir.</h2>
 <p class=a data-t="34.95">Kostenloses Erstgespräch</p>
 <div class="cta a" data-p="35.3" data-pulse="35.8">Link im Profil</div>
</div>
"""
js="""window.X=function(t){const h=Math.min(1,Math.max(0,(t-0.3)/4.6));document.getElementById('ln').style.height=(1-Math.pow(1-h,3))*290+'px';};"""
make(36.5,sc,"/home/claude/dyn/job.html",css,js)
