import base64
F="/mnt/skills/examples/canvas-design/canvas-fonts/"
b=lambda p: base64.b64encode(open(p,'rb').read()).decode()
BERG="data:image/png;base64,"+b("/home/claude/social-media-dateien-/logo/berg_creme.png")
FONTS=f"""@font-face{{font-family:Lora;src:url(data:font/ttf;base64,{b(F+'Lora-Bold.ttf')});font-weight:700}}
@font-face{{font-family:WS;src:url(data:font/ttf;base64,{b(F+'WorkSans-Regular.ttf')});font-weight:400}}
@font-face{{font-family:WS;src:url(data:font/ttf;base64,{b(F+'WorkSans-Bold.ttf')});font-weight:700}}"""
CSS="""*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#112337}
#st{position:relative;width:1080px;height:1920px;overflow:hidden;background:#112337;color:#F5E7CA;font-family:WS}
#glow{position:absolute;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(201,164,106,.16),rgba(201,164,106,0) 62%);left:-160px;top:200px}
#bigberg{position:absolute;width:1500px;left:-210px;top:1250px;opacity:.07}
#logo{position:absolute;top:210px;left:50%;width:150px;margin-left:-75px}
#bar{position:absolute;top:150px;left:96px;width:888px;height:6px;background:rgba(245,231,202,.15);border-radius:3px}
#bar i{display:block;height:100%;width:0;background:#C9A46A;border-radius:3px}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;padding:560px 96px 0;opacity:0}
.a{opacity:0}
.k{font-size:30px;letter-spacing:6px;text-transform:uppercase;color:#C9A46A;font-weight:700;margin-bottom:38px}
h2{font-family:Lora;font-size:88px;line-height:1.14;font-weight:700}
.g{color:#C9A46A}
.hl{background-image:linear-gradient(rgba(201,164,106,.30),rgba(201,164,106,.30));background-repeat:no-repeat;background-position:0 88%;background-size:0% 42%;padding:0 6px;margin:0 -6px}
p{font-size:46px;line-height:1.45;margin-top:44px}
.box{border:3px solid rgba(201,164,106,.7);border-radius:20px;padding:30px 36px;margin-top:30px;font-size:44px;line-height:1.38;background:rgba(17,35,55,.6)}
.box b{color:#C9A46A;display:block;font-size:30px;letter-spacing:4px;text-transform:uppercase;margin-bottom:8px}
.gt{height:26px;border-radius:13px;background:rgba(245,231,202,.12);overflow:hidden;margin-top:22px} .gf{height:100%;width:0;border-radius:13px;background:#C9A46A}
.cta{display:inline-block;margin-top:70px;font-size:48px;font-weight:700;background:#C9A46A;color:#112337;padding:30px 50px;border-radius:60px}
"""
JS="""const cl=(x)=>Math.max(0,Math.min(1,x));
const eo=(x)=>1-Math.pow(1-x,3);
const back=(x)=>{const c=1.7;x=x-1;return 1+(c+1)*x*x*x+c*x*x};
const Q=(s)=>document.querySelectorAll(s);
const nums=(el,k)=>el.dataset[k].split(',').map(Number);
window.R=function(t){
 document.querySelector('#bar i').style.width=(cl(t/D)*100)+'%';
 document.getElementById('glow').style.transform=`translate(${Math.sin(t*0.25)*120}px,${Math.cos(t*0.19)*160}px)`;
 document.getElementById('bigberg').style.transform=`scale(${1+t*0.004}) translateX(${-t*3}px)`;
 Q('.sc').forEach(s=>{const a=+s.dataset.s,e=+s.dataset.e;const i=eo(cl((t-a)/0.45)),o=cl((t-(e-0.35))/0.35);
  s.style.opacity=(i*(1-o)).toFixed(3);s.style.transform=`translateY(${(1-i)*90-eo(o)*120}px)`;});
 Q('[data-t]').forEach(el=>{const x=eo(cl((t-(+el.dataset.t))/0.55));el.style.opacity=x;el.style.transform=`translateY(${(1-x)*50}px)`;el.style.filter=`blur(${(1-x)*8}px)`;});
 Q('[data-x]').forEach(el=>{const x=eo(cl((t-(+el.dataset.x))/0.6));el.style.opacity=x;el.style.transform=`translateX(${(1-x)*260}px)`;});
 Q('[data-p]').forEach(el=>{const r=cl((t-(+el.dataset.p))/0.45);const x=r>0?back(r):0;el.style.opacity=cl(r*2.5);el.style.transform=`scale(${0.4+0.6*x})`;});
 Q('[data-h]').forEach(el=>{el.style.backgroundSize=(eo(cl((t-(+el.dataset.h))/0.6))*100)+'% 42%';});
 Q('[data-type]').forEach(el=>{const [a,e]=nums(el,'type');const full=el.dataset.full||(el.dataset.full=el.textContent);
  const n=Math.round(full.length*cl((t-a)/(e-a)));el.textContent=full.slice(0,n);el.style.opacity=t>=a?1:0;
  el.style.borderRight=(t>=a&&t<e+0.6&&Math.floor(t*3)%2==0)?'6px solid #C9A46A':'6px solid transparent';});
 Q('[data-count]').forEach(el=>{const [a,e,to]=nums(el,'count');el.textContent=Math.round(to*eo(cl((t-a)/(e-a))));});
 Q('[data-fill]').forEach(el=>{const [a,d,pct]=nums(el,'fill');el.style.width=(pct*eo(cl((t-a)/d)))+'%';});
 Q('[data-draw]').forEach(el=>{const [a,d,len]=nums(el,'draw');el.style.strokeDasharray=len;el.style.strokeDashoffset=len*(1-eo(cl((t-a)/d)));});
 Q('[data-pulse]').forEach(el=>{const a=+el.dataset.pulse;if(t>a)el.style.transform=`scale(${1+0.035*Math.sin((t-a)*5)})`;});
 if(window.X)X(t);
};"""
def make(D,scenes,out,css="",js=""):
    html=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONTS}{CSS}{css}</style></head><body><div id=st>
<div id=glow></div><img id=bigberg src="{BERG}"><div id=bar><i></i></div><img id=logo src="{BERG}">
{scenes}
</div><script>const D={D};{JS}{js}</script></body></html>"""
    open(out,"w").write(html)
