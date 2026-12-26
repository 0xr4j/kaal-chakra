"""Visual templates for the static reader."""

STYLE = """
*{box-sizing:border-box}html{scroll-padding:24px}body{margin:0;background:#111714;color:#f4ecdc;font:18px/1.62 Georgia,'Times New Roman',serif;--gold:#dbb77a;--line:#ffffff28}
a{color:inherit;text-decoration:none}a:hover,summary:hover{color:var(--gold)}:focus-visible{outline:3px solid #f8ba68;outline-offset:4px}
.wrap{width:min(1300px,89%);margin:auto}
nav,footer,.row,.controls{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}
nav{padding:23px 0;border-bottom:1px solid var(--line)}nav div{display:flex;gap:28px}
nav,.tag,footer,.btn,summary,.meta,.pages,.bar{font:500 13px/1.55 system-ui,sans-serif}
.brand{font:24px Georgia,serif;letter-spacing:-1px}.brand span{color:var(--gold);margin-right:10px}
.tag{display:block;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--gold);font-weight:600}
h1,h2,h3,p{margin:0}h1,h2,h3{font-weight:400;line-height:1.1;letter-spacing:-.04em;overflow-wrap:anywhere;text-wrap:balance}
.hero{display:grid;grid-template-columns:44% 56%;align-items:center;padding:54px 0 68px}
h1{font-size:clamp(66px,7.8vw,118px);line-height:1.03;margin:22px 0}.intro{z-index:1}
.intro p{font-size:clamp(18px,1.5vw,23px);max-width:380px;color:#c5c3b7;margin-bottom:32px}
.btn{display:inline-block;border:1px solid #bd9c62;padding:14px 23px;background:#eccb92;color:#191a14;font-weight:600}
.btn:hover{color:black;background:#ffdfad}
.art{position:relative;margin:0;display:grid;place-items:center;aspect-ratio:1.18;background:radial-gradient(ellipse,#78502245,transparent 70%)}
.art svg{width:88%;position:absolute;opacity:.68}
.art img{position:relative;width:93%;clip-path:polygon(4% 7%,97% 6%,96% 92%,3% 94%);transform:rotate(-6deg)}
.art a{display:block;filter:drop-shadow(10px 20px 25px #0009);text-align:center}
.art .tag{position:absolute;bottom:-18px;text-align:center;letter-spacing:1.3px}
.bar{display:flex;gap:6%;align-items:center;border-block:1px solid var(--line);padding:18px 0;color:#c4c3b7}
.bar b{font:28px Georgia;color:var(--gold);margin-right:9px}
section{padding:68px 0}h2{font-size:clamp(40px,5vw,70px);margin:12px 0 28px}
h3{font-size:clamp(22px,2.1vw,32px)}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:35px 26px}
.grid img{width:100%;aspect-ratio:1.95;object-fit:cover;object-position:50% 20%;display:block;margin-bottom:17px}
.grid a:hover img{filter:brightness(1.12)}.grid h3{margin:8px 0 12px}.meta{color:#babbb1;overflow-wrap:anywhere}
.light{background:#efe7d7;color:#252822;--line:#2224;--gold:#81502e}.light p{max-width:690px}
.routes{display:grid;grid-template-columns:repeat(2,1fr);gap:0 40px;margin-top:34px}
.routes a{border-top:1px solid var(--line);padding:17px 0;display:flex;justify-content:space-between;align-items:center;gap:15px}
.routes small{font:14px system-ui;text-align:right}
details{border-top:1px solid var(--line)}summary{padding:21px 0;font:28px Georgia;cursor:pointer}summary small{float:right;color:var(--gold);font:15px system-ui}
details .grid{padding:16px 0 44px}footer{padding:32px 0;border-top:1px solid var(--line);color:#c8c8b9}
.record h1{font-size:clamp(37px,5vw,74px);line-height:1.15;margin:20px 0 32px}
.record{padding:55px 0 38px}.record .meta a,.under{text-decoration:underline;text-underline-offset:4px}
.study{display:grid;grid-template-columns:1.3fr 1fr;align-items:start;gap:5%;padding:32px 0 65px}
.study img,.plate{width:100%;display:block;margin-bottom:18px}.study h3{font-size:clamp(27px,2.4vw,38px);line-height:1.5;margin-top:20px;letter-spacing:0}
.study p{margin:14px 0}.study i{color:var(--gold)}.study aside{border-top:1px solid var(--line);padding:22px 0}
.pages{display:flex;gap:7px;flex-wrap:wrap;margin-top:20px}.pages a{padding:9px 13px;border:1px solid var(--line)}
.pages a:hover,.pages .saved{background:#dbc496;color:#222}.pages a:visited{border-color:#a48149}
.controls{padding:18px 0}.controls a{font:15px system-ui}
@media(max-width:820px){.hero,.study{grid-template-columns:1fr;gap:32px}.art{width:min(92%,490px);margin:auto}.hero{padding:45px 0 54px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.routes{grid-template-columns:1fr}nav div{gap:16px}.bar b{display:block}.bar{align-items:start;justify-content:space-between}section{padding:45px 0}}
@media(max-width:540px){.grid{grid-template-columns:1fr}nav{gap:13px}.art .tag{font-size:9px}h1{font-size:16vw}.bar{font-size:11px}summary{font-size:23px}summary small{font-size:12px}.brand{width:100%}.study{padding-bottom:40px}}
.hero>*,.study>*,.routes>*{min-width:0}.art img{clip-path:none}.art a{width:91%}
.intro p{text-wrap:balance}.routes small{overflow-wrap:anywhere}.pages a{overflow-wrap:anywhere}
@media(max-width:540px){.art a{width:96%}.art .tag{bottom:-25px}.hero{padding-bottom:66px}.record .meta{line-height:2}.controls a{font-size:13px}.routes a{font-size:16px}.bar{gap:9px}}
"""


def dial():
    circles = ''.join(f'<circle r="{r}"/>' for r in (193, 199, 227, 230))
    ticks = ''.join(f'<path transform="rotate({i*2})" d="M0 -226v{25 if i%15==0 else 14 if i%5==0 else 6}"/>'
                    for i in range(180))
    return f'<svg aria-hidden="true" viewBox="-235 -235 470 470"><g fill="none" stroke="#e7bf76" stroke-width=".6">{circles}{ticks}</g></svg>'
