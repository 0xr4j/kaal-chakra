"""Progressive enhancements for the static exhibition."""

MOTION = """
.parallel{display:grid;grid-template-columns:48% 47%;gap:5%;align-items:start}
.parallel figure{position:sticky;top:24px;margin:0}.parallel img{width:100%;cursor:zoom-in}
.parallel article{border-top:1px solid var(--line);padding:26px 0}
.parallel p{margin:14px 0}.parallel i{color:var(--gold)}.parallel [lang=sa]{font-size:24px;overflow-wrap:anywhere}
@media(max-width:800px){.parallel{display:block}.parallel figure{position:static;margin-bottom:23px}}
@media(max-width:540px){header nav div{font-size:11px;gap:8px;justify-content:space-between;width:100%}}
@view-transition{navigation:auto}
::view-transition-old(root){animation:.32s ease both depart}
::view-transition-new(root){animation:.52s ease both arrive}
@keyframes arrive{from{opacity:0;transform:translateY(18px)}}
@keyframes depart{to{opacity:0;transform:translateY(-12px)}}
@keyframes rotate{to{transform:rotate(360deg)}}
@keyframes float{to{transform:translateY(12%)}}
@keyframes reveal{from{opacity:.18;transform:translateY(38px)}}
@keyframes unfold{from{clip-path:inset(0 7% 0 7% round 15px)}to{clip-path:inset(0)}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
html{scroll-behavior:smooth}
body{background:radial-gradient(ellipse 70% 850px at 76% 210px,#402a19aa,transparent),#0e1312}
header nav{position:relative;z-index:2}
nav div{flex-wrap:wrap}
nav div a,.volumes a,.controls a,.routes a,.btn,.grid img,.strip img,.stop img,summary,.pages a{transition:color .28s,background-color .28s,transform .45s,filter .35s}
nav div a:hover,.btn:hover,.controls a:hover{transform:translateY(-3px)}
.routes a:hover,summary:hover{transform:translateX(6px)}
.hero{padding-block:32px 60px}.intro{animation:arrive .9s ease both}
.intro h1{font-size:clamp(80px,9.6vw,145px);line-height:.88;letter-spacing:-.065em;margin:30px 0}
.intro h1 em{font-weight:400;color:#eec588}
.intro .under{display:inline-block;margin:20px 0 0 18px;font:14px system-ui}
.art{aspect-ratio:1;isolation:isolate}
.art svg{width:102%;opacity:.95;animation:rotate 190s linear infinite}
.art a{width:81%;perspective:900px}
.art img{width:90%;transform:rotate(-9deg) rotateY(-9deg);transition:transform .8s cubic-bezier(.2,.7,.2,1);box-shadow:0 18px 45px #0007}
.art a:hover img,.art a:focus-visible img{transform:rotate(0deg) scale(1.12)}
.art .tag{bottom:-24px}.bar{justify-content:space-between}
.lede{max-width:680px;color:#bdbbae;margin-bottom:50px}
.stop{display:grid;grid-template-columns:42% 52%;justify-content:space-between;gap:6%;border-top:1px solid var(--line);padding:55px 0;align-items:center}
.year{display:block;font-size:clamp(58px,7vw,104px);letter-spacing:-.06em;line-height:1;color:var(--gold);margin-bottom:18px}
.stop p{margin:17px 0}.stop [lang=sa]{font-size:25px;line-height:1.55;color:#e8cda2;overflow-wrap:anywhere}
.stop figure{margin:0}.stop img{width:100%;height:auto;max-height:490px;object-fit:contain}
.stop a:has(img),.strip a,.study a:has(img){cursor:zoom-in;display:block;overflow:hidden}
.stop a:hover img,.strip a:hover img{transform:scale(1.05)}
.stop .under,.volumes a,.volumes article>span:last-child{font:600 13px system-ui;color:var(--gold)}
.volumes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px;margin-top:48px}
.volumes article{border-top:1px solid #6c4e3955;padding-top:21px}
.volumes h3{margin:15px 0}.volumes p{font-size:17px;margin-bottom:10px}
.volumes a:hover{text-decoration:underline}
.sequence{border-block:1px solid var(--line);color:var(--gold)}
.strip{display:flex;overflow-x:auto;gap:22px;padding:24px 0;scroll-snap-type:x mandatory;scrollbar-color:#b89060 #282722}
.strip a{flex:0 0 min(78vw,400px);scroll-snap-align:start;font:14px system-ui;color:var(--gold)}
.strip img{display:block;width:100%;height:320px;object-fit:contain;margin-bottom:12px}
.gallery{padding-top:0}
.grid a:hover img{transform:translateY(-5px)}
@supports (animation-timeline:view()){
 body:before{content:"";position:fixed;inset:0 0 auto;z-index:10;height:3px;background:#dfb576;transform-origin:left;animation:grow linear both;animation-timeline:scroll()}
 .art a{animation:float linear both;animation-timeline:view();animation-range:exit 0% exit 100%}
 .stop,.volumes article,.grid a,.routes a,section h2{animation:reveal ease-out both;animation-timeline:view();animation-range:entry 0% entry 32%}
 section.light{animation:unfold linear both;animation-timeline:view();animation-range:entry 0% entry 36%}
}
@media(max-width:900px){.volumes{grid-template-columns:repeat(2,minmax(0,1fr))}.intro .under{margin-left:0;display:block}.intro h1{font-size:80px}}
@media(max-width:700px){.stop,.volumes{grid-template-columns:1fr}.stop{gap:25px;padding:34px 0}.hero{padding:42px 0 62px}
nav div{gap:9px 15px}.intro h1{font-size:clamp(60px,17vw,94px)}.art{width:92%}.art .tag{bottom:-26px}.intro .under{display:inline-block;margin-left:12px}.bar{gap:6px}.controls{gap:12px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after,::view-transition-new(root),::view-transition-old(root){animation:none!important;transition:none!important}body:before{display:none}}
"""
