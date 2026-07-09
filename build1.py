/* ============================================================
   WeFight.AI — shared design system
   Palette: pure black, neon red, neon white only
   ============================================================ */
:root{
  --black:#000000;
  --ink:#050505;
  --panel:#0a0a0b;
  --panel-2:#0e0e10;
  --line:#1a1a1c;
  --white:#ffffff;
  --neon-white:#f4f6ff;      /* faint cool cast so white "glows" */
  --dim:#8b8b90;
  --dimmer:#5a5a60;
  --red:#ff1f3d;             /* neon red — defense / global accent */
  --red-soft:#ff4d63;
  --red-glow:rgba(255,31,61,.55);
  --green:#2bff88;           /* neon green — healthcare accent */
  --green-soft:#5affa4;
  --green-glow:rgba(43,255,136,.5);
  --white-glow:rgba(244,246,255,.5);
  --maxw:1200px;
  --ease:cubic-bezier(.2,.7,.2,1);
  --f-display:"Space Grotesk",-apple-system,BlinkMacSystemFont,sans-serif;
  --f-body:"Inter",-apple-system,BlinkMacSystemFont,sans-serif;
  --f-mono:"JetBrains Mono",ui-monospace,monospace;
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth;background:#000}
body{
  background:#000000;
  color:var(--neon-white);
  font-family:var(--f-body);
  font-size:17px;
  line-height:1.65;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
  overflow-x:hidden;
  min-height:100vh;
}
::selection{background:var(--red);color:#fff}
a{color:inherit;text-decoration:none}
img,svg{display:block;max-width:100%}

/* ---- ambient grain + vignette on black ---- */
body::before{
  content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
  background:
    radial-gradient(1200px 600px at 70% -10%, rgba(255,31,61,.10), transparent 60%),
    radial-gradient(900px 500px at -10% 110%, rgba(244,246,255,.05), transparent 60%);
}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 28px;position:relative;z-index:2}

/* ============ NAV ============ */
.nav{
  position:fixed;top:0;left:0;right:0;z-index:100;
  display:flex;align-items:center;justify-content:space-between;
  padding:16px 28px;
  background:rgba(0,0,0,.55);
  backdrop-filter:blur(14px);
  border-bottom:1px solid transparent;
  transition:border-color .4s var(--ease),background .4s var(--ease);
}
.nav.scrolled{border-bottom-color:var(--line);background:rgba(0,0,0,.82)}
.brand{display:inline-flex;align-items:baseline;gap:0;font-family:var(--f-display);font-weight:700;font-size:20px;letter-spacing:0}
.brand .sig{color:var(--red);font-size:22px;text-shadow:0 0 12px var(--red-glow);margin-right:7px}
.brand .lw{font-weight:700;color:var(--white);text-shadow:0 0 14px var(--white-glow)}
.brand .lg{font-weight:700;color:var(--green);text-shadow:0 0 12px var(--green-glow)}
.menu{display:flex;align-items:center;gap:4px}
.menu a{
  font-size:14.5px;color:var(--dim);padding:8px 14px;border-radius:8px;
  transition:color .25s var(--ease),background .25s var(--ease);position:relative;
}
.menu a:hover{color:var(--white)}
.menu a.active{color:var(--white)}
.menu a.active::after{
  content:"";position:absolute;left:14px;right:14px;bottom:3px;height:1px;
  background:var(--red);box-shadow:0 0 8px var(--red-glow);
}
.menu .cta{
  color:var(--white);border:1px solid var(--red);margin-left:8px;
  box-shadow:0 0 0 rgba(255,31,61,0);transition:box-shadow .3s var(--ease),background .3s var(--ease);
}
.menu .cta:hover{background:var(--red);box-shadow:0 0 18px var(--red-glow)}
.burger{display:none;flex-direction:column;gap:5px;background:none;border:0;cursor:pointer;padding:8px}
.burger span{width:24px;height:2px;background:var(--white);transition:.3s var(--ease)}

/* ============ TYPE ============ */
.eyebrow{
  font-family:var(--f-mono);font-size:12px;letter-spacing:.28em;text-transform:uppercase;
  color:var(--red);display:inline-flex;align-items:center;gap:10px;margin-bottom:22px;
}
.eyebrow::before{content:"";width:26px;height:1px;background:var(--red);box-shadow:0 0 8px var(--red-glow)}
/* type scale: 1.250 major-third, anchored and readable */
h1,h2,h3,h4{font-family:var(--f-display);font-weight:600;line-height:1.08;letter-spacing:-.02em;color:var(--white)}
h1{font-size:clamp(2.75rem,5.5vw,4.5rem);line-height:1.04}
h2{font-size:clamp(2rem,3.4vw,2.9rem)}
h3{font-size:1.4rem}
h4{font-size:1rem}
.lead{font-size:clamp(1.08rem,1.5vw,1.28rem);color:var(--dim);line-height:1.62;max-width:58ch}
p{color:var(--dim);font-size:1.0625rem}
.card p{font-size:1rem}
.lead,.sec-head p{font-weight:400}
strong{color:var(--neon-white);font-weight:600}
.glow-red{color:var(--red);text-shadow:0 0 18px var(--red-glow)}
.glow-white{color:var(--white);text-shadow:0 0 22px var(--white-glow)}
.glow-green{color:var(--green);text-shadow:0 0 18px var(--green-glow)}

/* ============ SECTIONS ============ */
section{position:relative;z-index:2}
.sec{padding:110px 0}
.sec-sm{padding:72px 0}
.sec-head{max-width:70ch;margin-bottom:56px}
.sec-head p{margin-top:18px;font-size:1.12rem}

/* ============ BUTTONS ============ */
.btn{
  display:inline-flex;align-items:center;gap:10px;font-family:var(--f-display);font-weight:500;
  font-size:15px;padding:14px 26px;border-radius:10px;cursor:pointer;border:1px solid var(--line);
  color:var(--white);background:transparent;transition:.3s var(--ease);position:relative;overflow:hidden;
}
.btn .arw{transition:transform .3s var(--ease)}
.btn:hover .arw{transform:translateX(4px)}
.btn-red{border-color:var(--red);background:var(--red)}
.btn-red:hover{box-shadow:0 0 24px var(--red-glow);transform:translateY(-1px)}
.btn-green{border-color:var(--green);background:var(--green);color:#00120a}
.btn-green:hover{box-shadow:0 0 24px var(--green-glow);transform:translateY(-1px)}
.btn-ghost:hover{border-color:var(--white);box-shadow:0 0 20px var(--white-glow)}

/* ============ CARDS / GRID ============ */
.grid{display:grid;gap:22px}
.g2{grid-template-columns:repeat(2,1fr)}
.g3{grid-template-columns:repeat(3,1fr)}
.g4{grid-template-columns:repeat(4,1fr)}
.card{
  background:linear-gradient(180deg,var(--panel),var(--ink));
  border:1px solid var(--line);border-radius:16px;padding:30px;position:relative;overflow:hidden;
  transition:border-color .4s var(--ease),transform .4s var(--ease);
}
.card::after{
  content:"";position:absolute;inset:0;border-radius:16px;pointer-events:none;
  background:radial-gradient(400px 200px at var(--mx,50%) var(--my,0%),rgba(255,31,61,.08),transparent 70%);
  opacity:0;transition:opacity .4s var(--ease);
}
.card:hover{border-color:#2a2a2e;transform:translateY(-3px)}
.card:hover::after{opacity:1}
.card .k{font-family:var(--f-mono);font-size:12px;color:var(--red);letter-spacing:.1em;margin-bottom:14px}
.card h3{margin-bottom:10px;font-size:1.35rem}
.card p{font-size:.98rem;line-height:1.6}
.greek{font-family:var(--f-display);color:var(--red);text-shadow:0 0 14px var(--red-glow)}

/* pill */
.pill{display:inline-flex;align-items:center;gap:8px;font-family:var(--f-mono);font-size:11.5px;
  letter-spacing:.16em;text-transform:uppercase;color:var(--dim);border:1px solid var(--line);
  border-radius:100px;padding:7px 14px}
.pill .dot{width:6px;height:6px;border-radius:50%;background:var(--red);box-shadow:0 0 8px var(--red-glow)}

/* two-door */
.doors{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.door{
  position:relative;border:1px solid var(--line);border-radius:18px;padding:40px;min-height:280px;
  background:linear-gradient(180deg,var(--panel-2),var(--black));overflow:hidden;
  display:flex;flex-direction:column;justify-content:flex-end;transition:.4s var(--ease);
}
.door:hover{border-color:var(--red);box-shadow:0 0 40px rgba(255,31,61,.12) inset}
.door.green:hover{border-color:var(--green);box-shadow:0 0 40px rgba(43,255,136,.12) inset}
.door .dsvg{position:absolute;inset:0;opacity:.5;transition:opacity .5s var(--ease)}
.door:hover .dsvg{opacity:.85}
.door h3{font-size:1.9rem;position:relative}
.door p{position:relative;margin-top:10px;max-width:38ch}
.door .go{position:relative;margin-top:22px;color:var(--red);font-family:var(--f-mono);font-size:13px;letter-spacing:.1em;display:inline-flex;gap:8px;align-items:center}
.door.green .go{color:var(--green)}

/* stat row */
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.stat{padding:34px 30px;border-right:1px solid var(--line)}
.stat:last-child{border-right:0}
.stat .n{font-family:var(--f-display);font-size:2.4rem;color:var(--white);font-weight:600}
.stat .l{font-size:.9rem;color:var(--dim);margin-top:6px}

/* list rows */
.rows{border-top:1px solid var(--line)}
.row{display:grid;grid-template-columns:180px 1fr;gap:30px;padding:28px 0;border-bottom:1px solid var(--line);align-items:start}
.row .rk{font-family:var(--f-mono);font-size:13px;color:var(--red);letter-spacing:.08em;padding-top:3px}
.row h3{font-size:1.25rem;margin-bottom:8px}
.row p{font-size:1rem}

/* hero illustration frame */
.illo{width:100%;height:auto;border-radius:16px;overflow:hidden}

/* ============ CTA band ============ */
.band{
  border:1px solid var(--line);border-radius:22px;padding:60px;text-align:center;position:relative;overflow:hidden;
  background:linear-gradient(180deg,var(--panel-2),var(--black));
}
.band h2{margin-bottom:16px}
.band p{max-width:52ch;margin:0 auto 30px;font-size:1.12rem}
.band .actions{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}

/* ============ FOOTER ============ */
.foot{border-top:1px solid var(--line);padding:64px 0 40px;margin-top:40px;position:relative;z-index:2}
.foot-top{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:40px;margin-bottom:48px}
.foot .brand{margin-bottom:16px}
.foot-col h4{font-family:var(--f-mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--dimmer);margin-bottom:16px}
.foot-col a{display:block;color:var(--dim);font-size:14.5px;padding:5px 0;transition:color .25s var(--ease)}
.foot-col a:hover{color:var(--white)}
.foot-blurb{color:var(--dim);font-size:14.5px;max-width:34ch}
.socials{display:flex;gap:10px;margin-top:20px}
.socials a{
  width:40px;height:40px;border:1px solid var(--line);border-radius:10px;display:flex;align-items:center;justify-content:center;
  color:var(--dim);transition:.3s var(--ease);
}
.socials a:hover{color:var(--white);border-color:var(--red);box-shadow:0 0 16px var(--red-glow)}
.socials svg{width:18px;height:18px}
.foot-bot{display:flex;justify-content:space-between;align-items:center;padding-top:28px;border-top:1px solid var(--line);color:var(--dimmer);font-size:13px;flex-wrap:wrap;gap:12px}
.foot-bot a{color:var(--dim)}

/* ============ REVEAL ANIMATION ============ */
[data-reveal]{opacity:0;transform:translateY(26px);transition:opacity .8s var(--ease),transform .8s var(--ease)}
[data-reveal].in{opacity:1;transform:none}
[data-reveal][data-d="1"]{transition-delay:.08s}
[data-reveal][data-d="2"]{transition-delay:.16s}
[data-reveal][data-d="3"]{transition-delay:.24s}
[data-reveal][data-d="4"]{transition-delay:.32s}

/* trail line draw */
.trail-path{stroke-dasharray:1;stroke-dashoffset:1;pathLength:1}
[data-reveal].in .trail-path{animation:draw 2.4s var(--ease) forwards}
@keyframes draw{to{stroke-dashoffset:0}}

/* subtle float on hero illo */
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.float{animation:floaty 7s ease-in-out infinite}

/* marquee of greek letters */
.greekbar{border-block:1px solid var(--line);overflow:hidden;padding:18px 0}
.greekbar .track{display:flex;gap:64px;width:max-content;animation:slide 34s linear infinite;font-family:var(--f-display);font-size:1.1rem;color:var(--dimmer);letter-spacing:.1em}
.greekbar .track span b{color:var(--red);margin-right:10px}
@keyframes slide{to{transform:translateX(-50%)}}

/* ============ RESPONSIVE ============ */
@media(max-width:900px){
  .menu{position:fixed;inset:64px 0 auto 0;flex-direction:column;background:rgba(0,0,0,.96);
    border-bottom:1px solid var(--line);padding:18px 28px 28px;gap:2px;transform:translateY(-140%);
    transition:transform .4s var(--ease);align-items:stretch}
  .menu.open{transform:none}
  .menu a{padding:14px 6px;font-size:16px}
  .menu .cta{margin:8px 0 0;text-align:center;justify-content:center}
  .burger{display:flex}
  .g3,.g4{grid-template-columns:1fr 1fr}
  .doors{grid-template-columns:1fr}
  .foot-top{grid-template-columns:1fr 1fr}
  .stats{grid-template-columns:1fr}
  .stat{border-right:0;border-bottom:1px solid var(--line)}
  .row{grid-template-columns:1fr;gap:8px}
  .band{padding:40px 24px}
}
@media(max-width:560px){
  .g2,.g3,.g4{grid-template-columns:1fr}
  .foot-top{grid-template-columns:1fr}
  .sec{padding:76px 0}
}
@media(prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important}
  [data-reveal]{opacity:1;transform:none}
}

/* ============ EXTENDED COMPONENTS ============ */
/* colored card keys */
.card .k.green,.k.green{color:var(--green);text-shadow:0 0 12px var(--green-glow)}
.card .k.red,.k.red{color:var(--red)}

/* spec grid */
.specgrid{display:grid;grid-template-columns:1fr 1fr;gap:0;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.spec{display:grid;grid-template-columns:150px 1fr;gap:18px;padding:22px 26px;border-bottom:1px solid var(--line);border-right:1px solid var(--line)}
.spec:nth-child(2n){border-right:0}
.spec .sk{font-family:var(--f-mono);font-size:12px;letter-spacing:.08em;color:var(--red);text-transform:uppercase;padding-top:2px}
.spec .sv{font-size:1rem;color:var(--neon-white)}

/* scale classes strip */
.scale{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.scls{border:1px solid var(--line);border-radius:14px;padding:26px;background:linear-gradient(180deg,var(--panel),var(--ink));transition:.4s var(--ease)}
.scls:hover{transform:translateY(-3px)}
.scls.red:hover{border-color:var(--red);box-shadow:0 0 30px rgba(255,31,61,.1)}
.scls.green:hover{border-color:var(--green);box-shadow:0 0 30px rgba(43,255,136,.1)}
.scls-n{font-family:var(--f-display);font-weight:600;font-size:1.5rem;letter-spacing:.04em;margin-bottom:10px;color:var(--white)}
.scls.red .scls-n{color:var(--red);text-shadow:0 0 14px var(--red-glow)}
.scls.green .scls-n{color:var(--green);text-shadow:0 0 14px var(--green-glow)}
.scls p{font-size:.95rem;line-height:1.55}

/* feature block */
.feat{display:grid;grid-template-columns:1fr 1fr;gap:52px;align-items:center}
.feat-art{border-radius:16px;overflow:hidden}
.feat .k{font-family:var(--f-mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:16px}

/* pull quote */
.pull{font-family:var(--f-display);font-size:clamp(1.5rem,3vw,2.3rem);line-height:1.25;color:var(--white);
  border-left:3px solid var(--red);padding:8px 0 8px 28px;max-width:24ch;letter-spacing:-.01em}
.pull.green{border-left-color:var(--green)}

@media(max-width:900px){
  .specgrid{grid-template-columns:1fr}
  .spec{border-right:0}
  .scale{grid-template-columns:1fr}
  .feat{grid-template-columns:1fr;gap:32px}
  .feat-art{order:-1}
}

/* clickable cards */
a.card{cursor:pointer;text-decoration:none;display:block}
a.card h3{transition:color .3s var(--ease)}

/* ============ DEEP CONTENT ============ */
.prosewrap{max-width:74ch}
.prose p{font-size:1.075rem;line-height:1.75;margin-bottom:20px;color:var(--dim)}
.prose p:first-child::first-letter{font-family:var(--f-display);font-size:3.2rem;font-weight:600;float:left;line-height:.8;padding:6px 14px 0 0;color:var(--red)}
.prose.green p:first-child::first-letter{color:var(--green)}
.prose strong{color:var(--neon-white)}

.ddwrap{display:grid;gap:2px;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.dd{display:grid;grid-template-columns:80px 1fr;gap:26px;padding:34px 32px;background:linear-gradient(180deg,var(--panel),var(--ink));transition:.4s var(--ease)}
.dd:hover{background:linear-gradient(180deg,var(--panel-2),var(--panel))}
.dd-n{font-family:var(--f-display);font-size:1.8rem;font-weight:600;color:var(--red);opacity:.6}
.dd.green .dd-n{color:var(--green)}
.dd h3{font-size:1.35rem;margin-bottom:10px}
.dd p{font-size:1.02rem;line-height:1.68}

.xlinks{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.xlink{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:20px 24px;border:1px solid var(--line);border-radius:12px;font-family:var(--f-display);font-weight:500;color:var(--white);transition:.3s var(--ease)}
.xlink.red:hover{border-color:var(--red);box-shadow:0 0 18px var(--red-glow)}
.xlink.green:hover{border-color:var(--green);box-shadow:0 0 18px var(--green-glow)}
.xlink .arw{color:var(--red);transition:transform .3s var(--ease)}
.xlink.green .arw{color:var(--green)}
.xlink:hover .arw{transform:translateX(4px)}

@media(max-width:900px){
  .dd{grid-template-columns:1fr;gap:10px}
  .dd-n{font-size:1.4rem}
  .xlinks{grid-template-columns:1fr}
}

/* ============ DOMAINS / LIFECYCLE / LAYERS ============ */
.domains{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.dom{border:1px solid var(--line);border-radius:14px;padding:26px;background:linear-gradient(180deg,var(--panel),var(--ink));transition:.4s var(--ease);position:relative;overflow:hidden}
.dom:hover{transform:translateY(-3px);border-color:var(--red)}
.dom.green:hover{border-color:var(--green)}
.dom.wide{grid-column:span 3}
.dom .dh{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.dom .di{width:34px;height:34px;flex:0 0 34px}
.dom h3{font-size:1.3rem}
.dom p{font-size:.96rem;line-height:1.6;margin-bottom:14px}
.dom .tags{display:flex;gap:8px;flex-wrap:wrap}
.dom .tag{font-family:var(--f-mono);font-size:11px;letter-spacing:.05em;color:var(--red);border:1px solid var(--line);border-radius:100px;padding:5px 11px}
.dom.green .tag{color:var(--green)}

.lifecycle{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.life{padding:32px 28px;background:linear-gradient(180deg,var(--panel),var(--ink))}
.life .lh{font-family:var(--f-mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--red);margin-bottom:8px}
.life.green .lh{color:var(--green)}
.life h3{font-size:1.4rem;margin-bottom:12px}
.life p{font-size:.98rem;line-height:1.62}

.layers{display:grid;gap:14px}
.layer{display:grid;grid-template-columns:200px 1fr;gap:28px;padding:28px 30px;border:1px solid var(--line);border-radius:14px;background:linear-gradient(180deg,var(--panel),var(--ink));align-items:center}
.layer .lname{font-family:var(--f-display);font-weight:600;font-size:1.5rem}
.layer .lname.red{color:var(--red);text-shadow:0 0 14px var(--red-glow)}
.layer .lname.green{color:var(--green);text-shadow:0 0 14px var(--green-glow)}
.layer .lname .greek{font-size:1.9rem;display:block;margin-bottom:2px}
.layer p{font-size:1rem;line-height:1.62}
.layer .lnote{color:var(--neon-white);font-weight:600}

@media(max-width:900px){
  .domains{grid-template-columns:1fr}
  .dom.wide{grid-column:span 1}
  .lifecycle{grid-template-columns:1fr}
  .layer{grid-template-columns:1fr;gap:10px}
}

/* ============ EXTERNAL REFERENCE BLOCK ============ */
.extref{border:1px solid var(--line);border-radius:18px;padding:44px;background:linear-gradient(180deg,var(--panel-2),var(--black));position:relative;overflow:hidden}
.extref.red{border-color:rgba(255,31,61,.35)}
.extref.green{border-color:rgba(43,255,136,.35)}
.extref h2{font-size:clamp(1.6rem,3vw,2.3rem);margin-bottom:14px}
.extref p{font-size:1.08rem;line-height:1.6;max-width:60ch;margin-bottom:26px}
.extref .btn-red{color:#fff}

/* ============ MEGA MENU ============ */
.mm-item{position:relative}
.mm-top{display:inline-flex;align-items:center;gap:6px;font-family:var(--f-body);font-size:14.5px;color:var(--dim);
  padding:8px 14px;border-radius:8px;background:none;border:0;cursor:pointer;transition:color .25s var(--ease)}
.mm-top:hover,.mm-top.active{color:var(--white)}
.mm-caret{font-size:10px;opacity:.7;transition:transform .25s var(--ease)}
.mm-item:hover .mm-caret{transform:rotate(180deg)}
.mm-panel{position:absolute;top:calc(100% + 10px);left:50%;transform:translateX(-50%) translateY(-8px);
  min-width:max-content;background:rgba(8,8,9,.97);backdrop-filter:blur(18px);border:1px solid var(--line);
  border-radius:14px;padding:22px;opacity:0;visibility:hidden;pointer-events:none;
  transition:opacity .28s var(--ease),transform .28s var(--ease);z-index:120;
  box-shadow:0 24px 60px rgba(0,0,0,.6)}
.mm-item:hover .mm-panel,.mm-item:focus-within .mm-panel{opacity:1;visibility:visible;pointer-events:auto;transform:translateX(-50%) translateY(0)}
/* invisible bridge so hover doesn't drop between button and panel */
.mm-item::after{content:"";position:absolute;top:100%;left:0;right:0;height:14px}
.mm-grid{display:flex;gap:34px}
.mm-col{min-width:210px}
.mm-col h4{font-family:var(--f-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--red);margin-bottom:12px}
.mm-col a{display:flex;flex-direction:column;gap:2px;padding:9px 10px;border-radius:8px;color:var(--neon-white);
  font-size:14.5px;font-weight:500;transition:background .2s var(--ease),color .2s var(--ease)}
.mm-col a:hover{background:rgba(255,31,61,.08);color:var(--white)}
.mm-col a.active{color:var(--red)}
.mm-d{font-family:var(--f-body);font-weight:400;font-size:12px;color:var(--dimmer);letter-spacing:0}
.mm-col a:hover .mm-d{color:var(--dim)}

@media(max-width:900px){
  .mm-item{width:100%}
  .mm-top{width:100%;justify-content:space-between;font-size:16px;padding:14px 6px;color:var(--white)}
  .mm-caret{transition:transform .25s var(--ease)}
  .mm-panel{position:static;transform:none;opacity:1;visibility:visible;pointer-events:auto;
    background:transparent;backdrop-filter:none;border:0;border-radius:0;padding:0 0 10px 14px;
    box-shadow:none;min-width:0;max-height:0;overflow:hidden;transition:max-height .3s var(--ease)}
  .mm-item.open .mm-panel{max-height:1200px}
  .mm-item.open .mm-caret{transform:rotate(180deg)}
  .mm-item:hover .mm-panel{transform:none} /* disable hover-open on mobile */
  .mm-item::after{display:none}
  .mm-grid{flex-direction:column;gap:16px}
  .mm-col{min-width:0}
  .mm-col h4{margin-bottom:6px}
  .mm-col a{padding:8px 8px}
}
