#!/usr/bin/env python3
import os
from scaffold import head, nav, footer, greekbar, EMAIL
from illustrations import ILLOS

OUT="/home/claude/site"

def hero_block(eyebrow, title_html, lead, illo_key, actions):
    return f"""<header class="sec" style="padding-top:150px">
  <div class="wrap">
    <div class="grid g2" style="align-items:center;gap:48px">
      <div data-reveal>
        <span class="eyebrow">{eyebrow}</span>
        <h1>{title_html}</h1>
        <p class="lead" style="margin-top:24px">{lead}</p>
        <div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:34px">{actions}</div>
      </div>
      <div data-reveal data-d="2" class="float">{ILLOS[illo_key]()}</div>
    </div>
  </div>
</header>"""

def band(title, text, primary=("Contact us","contact.html"), secondary=None):
    sec = f'<a class="btn btn-ghost" href="{secondary[1]}">{secondary[0]}</a>' if secondary else ""
    return f"""<section class="sec"><div class="wrap"><div class="band" data-reveal>
    <h2>{title}</h2><p>{text}</p>
    <div class="actions"><a class="btn btn-red" href="{primary[1]}">{primary[0]} <span class="arw">→</span></a>{sec}</div>
  </div></div></section>"""

def cards(items, cols="g3"):
    cs=""
    for i,(k,t,b) in enumerate(items):
        d=(i%4)+1
        cs+=f'<div class="card" data-reveal data-d="{d}"><div class="k">{k}</div><h3>{t}</h3><p>{b}</p></div>'
    return f'<div class="grid {cols}">{cs}</div>'

def linkcards(items, cols="g3", accent="red"):
    """Clickable card grid: (key, title, body, href)."""
    cs=""
    for i,(k,t,b,href) in enumerate(items):
        d=(i%4)+1
        gl = "glow-green" if accent=="green" else "glow-red"
        kc = "green" if accent=="green" else "red"
        cs+=f'<a class="card" href="{href}" data-reveal data-d="{d}"><div class="k {kc}">{k}</div><h3 class="{gl}">{t}</h3><p>{b}</p><span class="go" style="margin-top:16px;display:inline-flex">Open →</span></a>'
    return f'<div class="grid {cols}">{cs}</div>'

def rows(items):
    rs=""
    for k,t,b in items:
        rs+=f'<div class="row" data-reveal><div class="rk">{k}</div><div><h3>{t}</h3><p>{b}</p></div></div>'
    return f'<div class="rows">{rs}</div>'

def specs(items):
    """Two-column spec list — label / value, monospace labels."""
    rs=""
    for k,v in items:
        rs+=f'<div class="spec" data-reveal><div class="sk">{k}</div><div class="sv">{v}</div></div>'
    return f'<div class="specgrid">{rs}</div>'

def scaleclasses(items, accent="red"):
    """Horizontal scale-class strip: name + blurb."""
    cs=""
    for i,(name,blurb) in enumerate(items):
        cs+=f'<div class="scls {accent}" data-reveal data-d="{(i%4)+1}"><div class="scls-n">{name}</div><p>{blurb}</p></div>'
    return f'<div class="scale">{cs}</div>'

def feature(k, title, body, illo_key, flip=False, accent="red"):
    art = f'<div data-reveal data-d="2" class="feat-art">{ILLOS[illo_key]()}</div>'
    txt = f'<div data-reveal><div class="k {accent}">{k}</div><h2>{title}</h2><p class="lead" style="margin-top:16px">{body}</p></div>'
    inner = (art+txt) if flip else (txt+art)
    return f'<section class="sec"><div class="wrap"><div class="feat">{inner}</div></div></section>'

def splitdoors(defense_tuple, health_tuple):
    """Industry split: two doors, red defense + green healthcare."""
    dk,dt,db,dh,di = defense_tuple
    hk,ht,hb,hh,hi = health_tuple
    return f"""<section class="sec"><div class="wrap"><div class="doors">
      <a class="door" href="{dh}" data-reveal>
        <div class="dsvg">{ILLOS[di]()}</div>
        <h3 class="glow-red">{dt}</h3><p>{db}</p><span class="go">{dk} →</span>
      </a>
      <a class="door green" href="{hh}" data-reveal data-d="2">
        <div class="dsvg">{ILLOS[hi]()}</div>
        <h3 class="glow-green">{ht}</h3><p>{hb}</p><span class="go">{hk} →</span>
      </a>
    </div></div></section>"""

def quote(text, accent="red"):
    return f'<section class="sec-sm"><div class="wrap"><blockquote class="pull {accent}" data-reveal>{text}</blockquote></div></section>'

def prose(eyebrow, title, paras, accent="red"):
    """A titled prose section — multiple paragraphs of real explanation."""
    ps="".join(f'<p data-reveal>{t}</p>' for t in paras)
    return f'''<section class="sec"><div class="wrap"><div class="prosewrap">
      <div class="sec-head" data-reveal><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
      <div class="prose {accent}">{ps}</div>
    </div></div></section>'''

def deepdive(eyebrow, title, items, accent="red"):
    """Numbered deep-dive rows with heading + long body."""
    rs=""
    for i,(t,b) in enumerate(items,1):
        rs+=f'''<div class="dd {accent}" data-reveal>
          <div class="dd-n">{i:02d}</div>
          <div><h3>{t}</h3><p>{b}</p></div></div>'''
    return f'''<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
      <div class="ddwrap">{rs}</div></div></section>'''

def crosslinks(title, links, accent="red"):
    """Related-pages strip at the bottom of deep pages."""
    ls="".join(f'<a class="xlink {accent}" href="{href}" data-reveal><span>{label}</span><span class="arw">→</span></a>' for label,href in links)
    return f'''<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Keep exploring</span><h2>{title}</h2></div>
      <div class="xlinks">{ls}</div></div></section>'''

def domains(eyebrow, title, sub, items, accent="red"):
    """Five-domain style grid. items: (title, body, [tags], wide?)"""
    cs=""
    for it in items:
        t,b,tags=it[0],it[1],it[2]
        wide=" wide" if (len(it)>3 and it[3]) else ""
        tg="".join(f'<span class="tag">{x}</span>' for x in tags)
        cs+=f'<div class="dom {accent}{wide}" data-reveal><h3 class="{"glow-green" if accent=="green" else "glow-red"}">{t}</h3><p>{b}</p><div class="tags">{tg}</div></div>'
    return f'''<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p>{sub}</p></div>
      <div class="domains">{cs}</div></div></section>'''

def lifecycle(eyebrow, title, items, accent="red"):
    """Before/During/After style. items: (label, title, body)"""
    cs=""
    for lbl,t,b in items:
        cs+=f'<div class="life {accent}" data-reveal><div class="lh">{lbl}</div><h3>{t}</h3><p>{b}</p></div>'
    return f'''<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
      <div class="lifecycle">{cs}</div></div></section>'''

def layers(eyebrow, title, items, accent="red"):
    """Three-layer approach. items: (greek, name, body, note)"""
    cs=""
    for gk,name,body,note in items:
        cs+=f'''<div class="layer" data-reveal>
          <div class="lname {accent}"><span class="greek">{gk}</span>{name}</div>
          <div><p>{body}</p><p class="lnote">{note}</p></div></div>'''
    return f'''<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
      <div class="layers">{cs}</div></div></section>'''

# External reference — offensive / weapons-conversion material is maintained by WeFight
# outside this site. Replace KAPPA_URL with the live document link when ready.
KAPPA_URL = "https://docs.google.com/document/d/1e_b_znHuy00kYug5RYccpxYT_8RKC52D_dTqz1nYqiM/edit?usp=sharing"

def extref(eyebrow, title, body, label="Open the reference", accent="red"):
    """A confident external-reference block routing to WeFight's externally-held material."""
    return f'''<section class="sec-sm"><div class="wrap">
      <div class="extref {accent}" data-reveal>
        <span class="eyebrow">{eyebrow}</span>
        <h2>{title}</h2>
        <p>{body}</p>
        <a class="btn btn-{accent}" href="{KAPPA_URL}" target="_blank" rel="noopener">{label} <span class="arw">→</span></a>
      </div></div></section>'''

def write(name, title, desc, active, topic, ai_summary, body, faq=None):
    htmlout = head(title, desc, "/"+name, ai_summary, topic, faq) + nav(active) + body + footer()
    with open(os.path.join(OUT,name),"w") as f: f.write(htmlout)
    print("wrote", name)

# ============================================================ HOME
def build_home():
    body = hero_block(
        "AI · Physical AI · Robotics",
        'The intelligence layer for <span class="glow-red">Defense</span> and <span class="glow-green">Healthcare</span>.',
        "We build the intelligence layer that gives forces a decisive edge and gives clinicians their time back — situational awareness, perception, and machines that sense, carry, and act. Built to win, built to serve.",
        "hero",
        '<a class="btn btn-red" href="defense.html">Defense <span class="arw">→</span></a>'
        '<a class="btn btn-green" href="healthcare.html">Healthcare <span class="arw">→</span></a>')
    body += greekbar()

    # two doors
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal>
        <span class="eyebrow">Two doors</span>
        <h2>Pick the world you work in.</h2>
        <p>The same three arms run behind both. A human holds every decision.</p>
      </div>
      <div class="doors">
        <a class="door" href="defense.html" data-reveal>
          <div class="dsvg">{ILLOS['defense']()}</div>
          <h3 class="glow-red">Defense</h3>
          <p>The AI, perception, and robotic platforms defense forces integrate to win — autonomous navigation in denied terrain, swarm coordination, CBRN identification, contested communications. Situational dominance, faster decisions, coordinated force.</p>
          <span class="go">Explore Defense →</span>
        </a>
        <a class="door green" href="healthcare.html" data-reveal data-d="2">
          <div class="dsvg">{ILLOS['healthcare']()}</div>
          <h3 class="glow-green">Healthcare</h3>
          <p>We do not develop drugs or treatments. We build the intelligent systems that help medical teams deliver care better, faster, and to more people — diagnostic support, logistics that return nurses' time, and watchfulness for those who are alone or far from care.</p>
          <span class="go">Explore Healthcare →</span>
        </a>
      </div>
    </div></section>"""

    # three arms
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Three arms, one body</span>
      <h2>How we work.</h2>
      <p>Named in Greek letters that carry their meaning — a name that explains itself. Each arm runs across both industries.</p></div>
      {linkcards([
        ("Α · Alpha","AI — the thinking layer","Reads a place — its sensors, records, and signals — and turns them into one honest picture with plain priorities. It watches this hour and plans the coming years.","ai.html"),
        ("Φ · Phi","Physical AI — the bridge","Gives machines a working sense of the world: where they are, what is around them, what is safe. Navigation without satellites, steady hands, footing that reads mud from tarmac.","physical-ai.html"),
        ("Ρ · Rho","Robotics — the body","Carriers, rovers, measuring stations, and companions — specialized by the job and the person they serve. Utility drives the shape: if a cart solves it, we don't build a humanoid.","robotics.html"),
      ])}
    </div></section>"""

    # the arms across both industries — deep connective matrix
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The same arms, both doors</span>
      <h2>Every capability, in each industry.</h2>
      <p>The three arms don't change when they cross between Defense and Healthcare — the physics is the same, only the mission differs. Follow any thread all the way down.</p></div>
      <div class="grid g2">
        <a class="card" href="ai-defense.html" data-reveal><div class="k red">Α · Defense</div><h3 class="glow-red">AI in Defense</h3><p>One picture of a protected place from the sensors you already own — perimeter, sky, road, coast — with predictive upkeep and planning. Detection and awareness.</p></a>
        <a class="card" href="ai-healthcare.html" data-reveal data-d="2"><div class="k green">Α · Healthcare</div><h3 class="glow-green">AI in Healthcare</h3><p>A facility that finally knows itself — beds, queues, supplies, equipment health — on one honest page, with district networks and planning. It measures and flags.</p></a>
        <a class="card" href="physical-ai-defense.html" data-reveal><div class="k red">Φ · Defense</div><h3 class="glow-red">Physical AI in Defense</h3><p>Navigation without satellites, terrain judgment, and coordination that survives losses. Footing that holds when the world turns hostile.</p></a>
        <a class="card" href="physical-ai-healthcare.html" data-reveal data-d="2"><div class="k green">Φ · Healthcare</div><h3 class="glow-green">Physical AI in Healthcare</h3><p>Safe motion among the fragile, steady hands for remote scanning, gentle transfer. The judgment that earns a machine its corridor pass.</p></a>
        <a class="card" href="robotics-defense.html" data-reveal><div class="k red">Ρ · Defense</div><h3 class="glow-red">Robots for Defense</h3><p>ATLAS the load-bearer, SENTRY the tireless watch, base logistics, and cheap sensing craft in coordinated numbers. Coverage a force can afford.</p></a>
        <a class="card" href="robotics-healthcare.html" data-reveal data-d="2"><div class="k green">Ρ · Healthcare</div><h3 class="glow-green">Robots for Healthcare</h3><p>Logistics carriers, lifting help, remote presence, measuring stations, and companions — beside the clinician, never instead.</p></a>
      </div>
    </div></section>"""

    # what makes us different
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The WeFight way</span>
      <h2>Simple, many, and useful the day it arrives.</h2></div>
      {cards([
        ("01","Less machine, more of them","A hundred cheap, single-purpose devices beat one exquisite machine — they cost less, fail softer, and can be built by ordinary factories near where they're needed."),
        ("02","One job, done well","We build devices that each master one task and work as a team, instead of one all-in-one machine that does everything adequately and fails completely."),
        ("03","Two ways to run","Every system runs on the best chips where they can be bought, and on plain, local hardware where they can't. Slower perhaps — never dark."),
      ])}
    </div></section>"""

    # flagship platforms
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Flagship platforms</span>
      <h2>Three names doing the heavy work.</h2>
      <p>Where the arms meet the ground — the products we build everything else around.</p></div>
      <div class="grid g3">
        <a class="card" href="cephai.html" data-reveal><div class="k red">Ξ · CEPHAI</div><h3 class="glow-red">The octopus architecture</h3><p>Distributed intelligence, a reconfigurable body with no rigid skeleton, adaptive sensing — in six scale classes, for both industries.</p></a>
        <a class="card" href="aeon.html" data-reveal data-d="2"><div class="k green">Ω · AEON</div><h3 class="glow-green">The gentle presence</h3><p>One companion, versioned for the home, the elder, the child, the recovering, and the field. Never human, never medicine, never the decider.</p></a>
        <a class="card" href="vektr.html" data-reveal data-d="3"><div class="k red">Λ · VEKTR</div><h3 class="glow-red">The network with no center</h3><p>A self-healing mesh for denied places. Destroy any node; traffic reroutes in milliseconds. Lose half the nodes, lose zero capability.</p></a>
      </div>
    </div></section>"""

    # the research behind it
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The Open Lab</span>
      <h2>Seven programs behind the products.</h2>
      <p>None of it waits on an invention. Each program grounds the best available intelligence in a specific, useful problem — with honest staging, and an open door for researchers and paused projects.</p></div>
      <div class="grid g4">
        <a class="card" href="research-sight.html" data-reveal><div class="k red">Ο · Sight</div><h3>Awareness</h3><p>Making a place knowable, and the knowing useful.</p></a>
        <a class="card" href="research-ground.html" data-reveal data-d="2"><div class="k red">Φ · Ground</div><h3>Footing</h3><p>Machines that know where they stand.</p></a>
        <a class="card" href="research-hands.html" data-reveal data-d="3"><div class="k red">Ρ · Hands</div><h3>Touch</h3><p>Handling the world without breaking it.</p></a>
        <a class="card" href="research-together.html" data-reveal data-d="4"><div class="k red">Λ · Together</div><h3>Coordination</h3><p>Many machines, one mind.</p></a>
        <a class="card" href="research-company.html" data-reveal><div class="k green">Ω · Company</div><h3>Presence</h3><p>Companionship without pretense.</p></a>
        <a class="card" href="research-make.html" data-reveal data-d="2"><div class="k red">Μ · Make</div><h3>Volume</h3><p>Buildable near the need.</p></a>
        <a class="card" href="research-learn.html" data-reveal data-d="3"><div class="k red">Δ · Learn</div><h3>People</h3><p>Leaving every place more capable.</p></a>
        <a class="card" href="research.html" data-reveal data-d="4"><div class="k green">→</div><h3>All programs</h3><p>See how research reaches the ground.</p></a>
      </div>
    </div></section>"""
    body += band("A small company with a large intent.",
                 "We've started to build this. If you protect people, care for them, make things, teach, or research — there's a door here for you.",
                 ("Contact us","contact.html"), ("Join &amp; partner","join.html"))

    faq=[("What does WeFight.AI do?","WeFight.AI builds AI, Physical AI, and Robotics for Defense and Healthcare — situational awareness and helpful machines. It never builds weapons or payloads, and never researches medicine, drugs, or treatments."),
         ("What does WeFight build for defense?","The intelligence layer — sensing, awareness, navigation, coordination, and decision support across five domains — plus field platforms. A human holds every decision. Extended force-application programs are maintained separately under cleared access."),
         ("Does WeFight practice medicine?","No. WeFight supports healthcare with monitoring, logistics, assistance, and gentle motion. It never diagnoses, treats, or researches medicine.")]
    write("index.html","WeFight.AI — AI, Physical AI & Robotics for Defense and Healthcare",
          "WeFight.AI builds the intelligence layer — AI, Physical AI, and Robotics — for Defense and Healthcare: situational awareness, perception, and machines that sense, carry, and act.",
          "index.html","AI, Physical AI and Robotics for Defense and Healthcare",
          "WeFight.AI builds AI, Physical AI, and Robotics for Defense and Healthcare: sensing, situational awareness, and helpful machines that carry, watch, and support. It never builds weapons and never practices medicine; a human holds every decision.",
          body, faq)

# ============================================================ AI
def build_ai():
    body = hero_block("Α · Alpha — the thinking layer",
        'AI that makes a place <span class="glow-red">knowable</span>.',
        "We don't chase the race for the biggest model — that belongs to a few giants. Our center of gravity is situational awareness: taking the best intelligence each year offers and putting it to work on real ground, where things are dusty, crowded, and urgent.",
        "ai",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">Research →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Four plain questions</span>
      <h2>The awareness spine — Omicron (Ο).</h2>
      <p>A place makes a constant weather of signals: cameras, readings, logs, movements, absences. Our system stands quietly inside that weather and answers four questions at any moment.</p></div>
      {cards([
        ("Ο · now","What is happening?","One live picture of this place — this ward, this perimeter, this depot — fused from whatever sensors already exist plus the affordable ones we add."),
        ("Ο · next","What is about to happen?","Which machine will fail this week, which stock runs out Thursday, which corner needs watching tonight. Awareness that plans, not just watches."),
        ("Ο · matters","What matters most?","Alerts sorted by priority and written in plain language, because a warning nobody understands is not a warning."),
        ("Ο · who","Who should act?","The right person told the right thing, before they act. The decision always stays with the human."),
      ],"g4")}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">How it's built</span><h2>Small, sharp, local, durable.</h2></div>
      {rows([
        ("Edge first","Runs where the work is","Everything runs on small computers at the site by default — because connections drop, and data that leaves a place can be lost. The picture survives a bad network."),
        ("Two tracks","Advanced and unstoppable","One version uses the best available processors; another runs compressed models on plain, locally bought hardware. It may be slower. It is never dark."),
        ("Plain speech","Answers a busy person can use","Query by voice or short text in the working language; answers come back short. Built for long days, not demos."),
        ("Rehearsed","Tested on the bad day first","Every model is tried in simulation against the site's own worst conditions — fog, dust, lost signal — before it earns a live role."),
      ])}
    </div></section>"""
    body += prose("Why awareness, not the biggest brain", "We are not in the race you think we're in.", [
        "The race to build the largest, cleverest general model will be won by a handful of firms with enormous budgets and enormous data centers. <strong>We are not running that race, and we will not pretend to.</strong> Joining that whirlwind is a way for a small company to disappear. What almost nobody is building well is the layer that knows what is happening in a specific place, right now, and what should happen next.",
        "That layer is situational awareness, and it is our whole center of gravity. We take the best intelligence available in any given year — from any maker, on either compute track — and put it to work on the ground, where things are dusty, crowded, urgent, and real. The cleverness we care about is not in the model; it is in <strong>making a specific place knowable to the specific person who has to act</strong>.",
        "This is why our AI runs at the edge, in plain language, on two tracks. A hospital that loses its clever system when a licence changes hands, or when the network drops, was never really served. Awareness that only works on a good day, on borrowed hardware, is not awareness — it is a demo.",
    ])
    body += deepdive("The method", "How Alpha earns trust.", [
        ("It uses what you already own", "The first move is never rip-and-replace. Alpha takes the sensors, cameras, and records a place already has — however old or mismatched — and makes them speak with one voice. The cheapest, fastest value is hidden in equipment already paid for."),
        ("It speaks plainly", "A warning nobody understands is not a warning. Alpha writes its findings in short, ranked, human-readable briefs — the ward sister sees this hour, the director sees the week — with no dashboard-diving and no jargon."),
        ("It admits what it doesn't know", "Alpha flags when it is guessing and says how sure it is. A system that hides its own doubt is more dangerous than one that admits it, especially where a person is about to act on what it says."),
        ("It plans, not just watches", "Beyond the live picture, Alpha looks forward: which machine to service this week, which stock to move today, what a place will need in a year and in five. Awareness that only watches is a dashboard; awareness that plans is a colleague."),
    ])
    body += splitdoors(
        ("AI · Defense","AI in Defense","Awareness of a protected place — perimeter, sky, road, coast — from the sensors you already own. Detection and planning only.","ai-defense.html","ai_def"),
        ("AI · Healthcare","AI in Healthcare","A facility that knows itself — beds, queues, supplies, equipment health — on one honest page. It measures and flags; a clinician concludes.","ai-healthcare.html","ai_health"))
    body += crosslinks("Go deeper on AI", [
        ("AI in Defense","ai-defense.html"),("AI in Healthcare","ai-healthcare.html"),("Sight · research","research-sight.html")])
    body += band("See what your place has been trying to tell you.",
                 "We've started placing awareness spines in real facilities and protected sites. Tell us about yours.")
    faq=[("What is WeFight's approach to AI?","WeFight focuses on situational awareness rather than building large general models. Its AI reads a specific place from existing sensors and produces one plain-language picture with sorted priorities, running on local hardware so it works without a network."),
         ("Does WeFight's AI make decisions on its own?","No. The AI senses, summarizes, and recommends; a human always holds the decision.")]
    write("ai.html","AI — Situational awareness that makes a place knowable · WeFight.AI",
          "WeFight's AI arm (Alpha) builds situational awareness: one plain picture of a place from existing sensors, running locally, planning ahead. A human holds every decision.",
          "ai.html","Situational awareness AI for Defense and Healthcare",
          "WeFight's AI arm, named Alpha, builds situational awareness for Defense and Healthcare. It fuses existing sensors into one plain-language picture that answers what is happening, what is about to happen, what matters most, and who should act. It runs on local hardware and never decides on its own.",
          body, faq)

# ============================================================ PHYSICAL AI
def build_physical():
    body = hero_block("Φ · Phi — the bridge",
        'Physical AI that machines can be <span class="glow-white">trusted</span> with.',
        "The bridge between thinking and moving. It gives a machine a sense of where it is and what is around it — depth, footing, obstacle, person — so it can be trusted near people. Without this, a robot is a fast way to have an accident.",
        "physical",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="robotics.html">Robotics →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">What the bridge does</span>
      <h2>A working sense of the real world.</h2></div>
      {cards([
        ("Φ · place","Navigation without satellites","Reads terrain, landmarks, and structure the way a scout does — so a machine finds its way when positioning is jammed, spoofed, or simply absent."),
        ("Φ · footing","Terrain judgment","Not just 'is there an obstacle' but 'will this ground hold' — mud from tarmac, loose scree from firm rock. This is what lets a machine follow a team across country."),
        ("Φ · touch","Steady hands","Keeps the right pressure on a scanning probe, adapts a grip to what it holds, slows near a child. Firm metal fingers are exactly wrong for work near bodies."),
        ("Φ · safe","Safe motion among people","Senses a person before a corner, yields to a stretcher, waits at a door, stops the instant something unexpected touches it. This is a machine's corridor pass."),
        ("Φ · sovereign","Sovereign at the edge","Thinks on the hardware it carries, so a cut or spoofed link can't blind it or walk it into a trap. Resilience that depends on nothing switchable-off."),
        ("Φ · proven","Simulation before ground","Every behavior lives thousands of simulated bad days before it meets a real ward or field. We offer this validation to other makers, too."),
      ])}
    </div></section>"""
    body += prose("Why the bridge matters most", "The judgment is the product, not the motor.", [
        "It is easy to make a machine move fast. It is hard to make a machine move <strong>safely, in the real world, near people, on a bad day</strong> — and that difficulty is the entire reason Physical AI exists. A robot without this layer is a very fast way to have an accident. With it, machines can be trusted around people, which is the whole point of building them.",
        "Phi is the bridge between the thinking layer and the body — the sense of place, footing, and proximity that lets a machine act instead of just compute. It is what tells a carrier that the ground ahead is mud not tarmac, tells a companion to slow near a wheelchair, and tells a sensing platform where it is when every satellite signal is jammed. <strong>Sensing is common; judgment is rare</strong>, and judgment is what we build.",
        "Everything Phi does is sovereign at the edge: it runs on the hardware the machine carries. A cut link, a spoofed signal, a dead network — none of these can blind a Phi-driven machine or walk it into a trap. This is the same principle in a ward and on a border: the machine keeps its footing when the world turns hostile.",
    ])
    body += deepdive("The method", "How Phi earns a machine its place.", [
        ("It reads the world like a scout", "Terrain, landmarks, structure, and depth — read directly, so a machine knows where it is and what it stands on without a satellite fix or a map handed to it."),
        ("It respects people first", "The corridor pass is earned by yielding: sensing a person before a corner, slowing near the fragile, waiting at doors, and stopping instantly on unexpected contact. A machine that startles a patient is a machine that gets banished."),
        ("It stays sovereign", "Thinking on-board means no dependence on a link an adversary or a power cut can sever. Resilience that can be switched off by someone else is not resilience."),
        ("It is proven before it is trusted", "Every behavior lives thousands of simulated bad days — wind, dust, jamming, crowding, sudden falls — before it earns a live role near a person. We sell that same validation to other makers."),
    ])
    body += splitdoors(
        ("Physical AI · Defense","Physical AI in Defense","Navigation without satellites, terrain judgment, and coordination that survives losses — footing that holds when the world turns hostile.","physical-ai-defense.html","phys_def"),
        ("Physical AI · Healthcare","Physical AI in Healthcare","Safe motion among fragile people, steady hands for remote scanning, and gentle transfer — the judgment that earns a machine its corridor pass.","physical-ai-healthcare.html","phys_health"))
    body += crosslinks("Go deeper on Physical AI", [
        ("Physical AI in Defense","physical-ai-defense.html"),("Physical AI in Healthcare","physical-ai-healthcare.html"),("Ground · research","research-ground.html")])
    body += band("Machines worth trusting near people.",
                 "This is the layer that turns a fast machine into a safe colleague. We're building it into every platform we make.",
                 ("Contact us","contact.html"),("See the robots","robotics.html"))
    faq=[("What is Physical AI at WeFight?","Physical AI, named Phi, is the bridge between thinking and moving. It gives machines depth, footing, and awareness of people so they can operate safely near humans, including navigation without satellites and steady, adaptive touch."),
         ("How does a WeFight machine work if GPS is jammed?","Its Physical AI reads terrain and landmarks directly, like a scout, and thinks on the hardware it carries — so it keeps working and finds its way without any satellite signal or network.")]
    write("physical-ai.html","Physical AI — the bridge between thinking and moving · WeFight.AI",
          "WeFight's Physical AI arm (Phi) gives machines a working sense of the world — navigation without satellites, terrain judgment, steady hands, and safe motion among people.",
          "physical-ai.html","Physical AI for safe, trustworthy machines",
          "WeFight's Physical AI arm, named Phi, is the bridge between thinking and moving. It gives machines navigation without satellites, terrain judgment, steady adaptive touch, safe motion among people, and edge sovereignty so they keep working when links are cut.",
          body, faq)

# ============================================================ ROBOTICS
def build_robotics():
    body = hero_block("Ρ · Rho — the body",
        'Robots that add <span class="glow-red">hands</span>, never replace them.',
        "The working companions of daily load — carriers, rovers, measuring stations, and companions specialized by the person they serve. Utility drives the shape: carts before humanoids, boring before impressive. We add hands; we never replace the person the hands belong to.",
        "robotics",
        '<a class="btn btn-red" href="robotics-defense.html">Robots for Defense <span class="arw">→</span></a>'
        '<a class="btn btn-green" href="robotics-healthcare.html">Robots for Healthcare →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">One family, many jobs</span>
      <h2>Built around the work, not the show.</h2>
      <p>Every platform shares parts and modules with its siblings across both industries — one family of motors, controllers, and sensors — so spares are common and a technician trains once.</p></div>
      {cards([
        ("Ρ · carry","Carriers and rovers","Move supplies, samples, linen, and equipment through hospitals, depots, and bases — day and night, keyed to the awareness spine so stock moves in plain sight."),
        ("Ρ · support","Beside clinical teams","Lifting and turning help, disinfection rounds, remote-presence rounds, dispensary sorting — always beside the clinician, never instead of one. No surgery, no diagnosis."),
        ("Ρ · company","Companions, by person","For older adults, recovering children, demanding workplaces, and soldiers in rehabilitation. They keep company and keep watch; they never treat, and never pretend to be human."),
        ("Ρ · field","Legs and wheels for hard ground","Load-carriers that follow a team across broken terrain; inspection rovers for the dull, dirty, and dangerous stretches no one should walk."),
      ],"g4")}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="doors">
        <a class="door" href="robotics-defense.html" data-reveal>
          <div class="dsvg">{ILLOS['robo_def']()}</div>
          <h3 class="glow-red">Robots for Defense</h3>
          <p>The smart mule, the patient rover, base logistics, and single-purpose sensing craft in numbers.</p>
          <span class="go">See the fleet →</span>
        </a>
        <a class="door green" href="robotics-healthcare.html" data-reveal data-d="2">
          <div class="dsvg">{ILLOS['robo_health']()}</div>
          <h3 class="glow-green">Robots for Healthcare</h3>
          <p>Logistics carriers, lifting help, measuring stations, and companions for hospitals, homes, and the alone.</p>
          <span class="go">See the fleet →</span>
        </a>
      </div>
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Flagship platforms</span>
      <h2>Two architectures we build everything around.</h2></div>
      <div class="doors">
        <a class="door" href="cephai.html" data-reveal>
          <div class="dsvg">{{CEPHAI}}</div>
          <h3 class="glow-red">CEPHAI</h3>
          <p>The octopus-evolved architecture — distributed intelligence, a reconfigurable body, six scale classes, for both industries.</p>
          <span class="go">Explore CEPHAI →</span>
        </a>
        <a class="door green" href="aeon.html" data-reveal data-d="2">
          <div class="dsvg">{{AEON}}</div>
          <h3 class="glow-green">AEON</h3>
          <p>The gentle presence that never leaves — one companion, versioned for the home, the elder, the child, the recovering, and the field.</p>
          <span class="go">Explore AEON →</span>
        </a>
      </div>
    </div></section>""".replace("{CEPHAI}", ILLOS['cephai']()).replace("{AEON}", ILLOS['aeon']())
    body += prose("The philosophy", "Utility drives the shape.", [
        "Most robotics companies begin with the machine — the humanoid, the arm, the impressive demo — and then hunt for a problem it can solve. <strong>We begin with the problem and build the simplest body that solves it.</strong> If a wheeled cart moves supplies through a ward, we do not strap it to a walking humanoid to look advanced. Carts before legs, boring before impressive, single-purpose before all-in-one.",
        "This is not a limitation — it is the whole edge. A machine that does one job masterfully is cheaper to build, easier to fix, softer to fail, and possible to produce in the numbers a real deployment needs. <strong>An all-in-one machine does many things adequately, costs a fortune, and dies completely when one part fails.</strong> A team of single-purpose machines keeps working when any one of them drops. Specialization is resilience.",
        "And because every platform shares one family of motors, controllers, sensors, and software with its siblings across both industries, <strong>a technician trains once and can service the whole fleet</strong>, a partner factory tools once and can build any of them, and a spare part fits many machines. One family, two industries, one set of trained hands — that is how a small company fields a broad fleet.",
    ])
    body += layers("The three layers in a robot", "Every WeFight machine is the same three arms, embodied.", [
        ("Α", '<span class="glow-red">AI</span>', "The awareness spine rides on the machine — it knows where it is in the building, what is around it, what its job is right now, and it feeds everything it sees back into the facility's picture. The robot is a moving sensor as much as a moving worker.", "A robot is a moving sensor, too."),
        ("Φ", '<span class="glow-red">Physical AI</span>', "The judgment that lets the machine move safely among people and hard ground — sensing a person before a corner, reading mud from tarmac, keeping its footing when the link drops. This is what earns a machine its place near people.", "The corridor pass, embodied."),
        ("Ρ", '<span class="glow-red">Robotics</span>', "The body itself — wheels, legs, arms, carriers, and companions — built from a shared parts family, designed for volume, and fixable by the people who use it. Boring, rugged, and buildable near the need.", "Rugged, shared, buildable."),
    ])
    body += deepdive("What we will not do", "The shape of our restraint.", [
        ("No machine that does everything", "We refuse the all-in-one humanoid as a default. It is the most expensive, most fragile, least fixable way to solve almost any real problem. We build it only in the rare case where a human-shaped body is genuinely the answer, never as a showpiece."),
        ("No surgery, no medicine", "Our healthcare robots carry, lift, measure, remind, and keep watch beside clinical teams. They do not perform surgery, diagnose, or treat. The clinician concludes; the machine assists. This keeps our machines trusted where trust is everything."),
        ("No standalone spectacle", "A robot that impresses in a video and fails on a night shift is worthless to us. Every machine is judged on the boring metric that matters: how many trained-human hours it returns, measured and reported."),
        ("No lock-in by design", "Machines are fixable by their users, spares are published to certified partners, and maintenance guides are written for the people on site. Dependence on us for every screw is a business model we refuse."),
    ])
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Where the fleet works</span>
      <h2>Two industries, one family of machines.</h2></div>
      {rows([
        ("Hospitals & clinics","Logistics, lifting, measuring, disinfection","Carriers move medications, samples, linen, and meals; lifting help protects patients and nurses; measuring stations capture vitals; disinfection rovers work the night shift — hundreds of staff-hours returned to care each month."),
        ("Homes & long-stay","Companions and watchfulness","AEON companions and the single-purpose home devices — the watcher, caller, runner, and guide — keep older adults, recovering patients, and the alone safe, watched over, and connected to a human in seconds."),
        ("Bases & depots","Carrying, scouting, inspecting","ATLAS carries a team's load across broken ground; SENTRY keeps tireless watch on the line and the meters; base-logistics carriers move stores; sensing craft coordinate in numbers for coverage a force can afford."),
        ("The field & hard ground","Legs and wheels where humans can't","Load-carriers that follow a team across terrain that traps wheels; inspection rovers for the dull, dirty, and dangerous; amphibious platforms for water borders — all feeding the awareness spine."),
      ])}
    </div></section>"""
    body += quote("We add hands where there aren't enough. We never replace the person the hands belong to.")
    body += crosslinks("Explore the platforms", [
        ("CEPHAI · the architecture","cephai.html"),("AEON · the companion","aeon.html"),("Robots for Defense","robotics-defense.html")])
    body += band("Hands where there aren't enough.",
                 "We've started building the working fleet. Tell us where the load is heaviest.")
    faq=[("Does WeFight build humanoid robots?","Only when the job truly needs one. WeFight's rule is that utility drives the shape — a cart before a humanoid, a single-purpose device before an all-in-one machine."),
         ("Do WeFight's robots replace nurses or soldiers?","No. They take the repetitive, heavy, and draining tasks so trained people can do the human part. They add hands; they never replace the person.")]
    write("robotics.html","Robotics — helpful machines for Defense and Healthcare · WeFight.AI",
          "WeFight's Robotics arm (Rho) builds carriers, rovers, measuring stations, and companions — specialized by the job and the person. Utility drives the shape; unarmed, and never medicine.",
          "robotics.html","Robotics for Defense and Healthcare",
          "WeFight's Robotics arm, named Rho, builds carriers, rovers, lifting help, measuring stations, and companions specialized by the person they serve. Machines add hands beside people and never replace them; defense robots are unarmed and healthcare robots never practice medicine.",
          body, faq)

if __name__=="__main__":
    build_home(); build_ai(); build_physical(); build_robotics()
