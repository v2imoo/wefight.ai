#!/usr/bin/env python3
from scaffold import head, nav, footer, greekbar, EMAIL
from illustrations import ILLOS
from build1 import (hero_block, band, cards, rows, write, specs, scaleclasses,
                    feature, splitdoors, quote, prose, deepdive, crosslinks)

def _stage(now, nxt, later):
    from build1 import rows as _r
    return _r([
        ("Now · ~1yr", "What runs today", now),
        ("Next · 1–2yr", "What comes next", nxt),
        ("Later · a bet", "A genuine research bet", later + " We label this honestly as a bet, not a promise."),
    ])

# ============================================================ SIGHT
def build_prog_sight():
    body = hero_block("Research program · Ο · Sight",
        'Making a place <span class="glow-red">knowable</span>.',
        "Sight is the awareness spine — the program that turns the constant weather of a place's signals into one honest picture, and then turns that picture into a plan. It is the single clearest answer to the question every visitor asks: what do you actually do? We make places knowable, and we make knowing useful.",
        "ai",
        '<a class="btn btn-red" href="research.html">All programs <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += prose("The idea", "Awareness that plans, not just watches.", [
        "A place — a hospital, a base, a border stretch, a warehouse, a district's clinics — produces a constant weather of signals: cameras, sensors, logs, readings, movements, absences. Almost everywhere, that weather goes unread, or is read too late, or is read only by exhausted people. <strong>Sight stands a quiet system inside that weather</strong> and keeps it answerable at any moment.",
        "The program's discipline is that awareness which only watches is a dashboard, and dashboards are ignored within a week. <strong>Awareness that plans is a colleague.</strong> So Sight is built to answer not only what is happening now, but what is about to happen, what matters most out of everything happening, and who should act — and then to look further ahead, to the service a machine will need this month and the infrastructure a district will need in five years.",
        "Sight deliberately does not chase the biggest general model. It selects, shapes, and grounds the best available intelligence for a <strong>specific place and task</strong>, and it must run on both compute tracks — the advanced one and the plain, locally-buyable one. Small, sharp, local, and durable beats large, general, distant, and fragile. A warning nobody can read, on a system that goes dark when the network drops, was never really a warning.",
    ])
    body += deepdive("Inside the program", "What Sight is working on.", [
        ("Sensor fusion on cheap hardware", "Taking whatever a place already owns — old cameras, mismatched sensors, paper-era logs — and fusing them into one coherent picture on a small computer at the edge. The research is in doing this well on modest silicon, over weak or absent connections, without a cloud to lean on."),
        ("Plain-language priority", "Turning a flood of detections into a short, ranked, human-readable brief. The hard part is not detection; it is deciding what a busy person needs to hear first, and saying it in words that need no training to understand."),
        ("From watching to planning", "Extending awareness forward in time: predicting which equipment will fail, which stock will run out, which corridor will be crowded, and what a place will need seasons and years ahead — so growth is planned rather than improvised."),
        ("Honest uncertainty", "Teaching the system to say how sure it is, and to flag when it is guessing. A system that hides its own doubt is more dangerous than one that admits it, especially where a human is about to act on what it says."),
    ])
    body += _stage(
        "Awareness spines live in first hospitals, clinic networks, and protected sites, fusing existing sensors into one plain picture with sorted priorities.",
        "multi-site pictures for organizations with many locations; deeper planning features; voice interaction matured across more languages.",
        "awareness that plans a whole district's infrastructure years ahead, and reads intent from patterns across many quiet signals.")
    body += crosslinks("Where Sight shows up", [
        ("AI · the thinking layer","ai.html"),("AI in Defense","ai-defense.html"),("AI in Healthcare","ai-healthcare.html")])
    body += band("See what your place has been trying to tell you.",
                 "Sight is where our awareness work lives. Tell us about the place you need to know.")
    faq=[("What is the Sight research program?","Sight is WeFight's awareness-spine research program. It fuses a place's existing signals into one plain-language picture that answers what is happening, what is about to happen, what matters most, and who should act — and extends that into short and long-term planning."),
         ("Does Sight rely on the cloud or big models?","No. It grounds the best available intelligence for a specific place and runs on local hardware across two compute tracks, so it works without a network and never depends on a distant model.")]
    write("research-sight.html","Sight — the awareness spine research program · WeFight.AI",
          "Sight is WeFight's research program for situational awareness: fusing a place's existing sensors into one plain picture that plans ahead, on local hardware. Awareness that plans, not just watches.",
          "research-sight.html","Situational awareness research program",
          "Sight is WeFight's awareness-spine research program: sensor fusion on cheap hardware, plain-language priority, planning from watching, and honest uncertainty. It makes a place knowable and the knowing useful, running locally across two compute tracks.",
          body, faq)

# ============================================================ GROUND
def build_prog_ground():
    body = hero_block("Research program · Φ · Ground",
        'Machines that know where they <span class="glow-red">stand</span>.',
        "Ground is the program for machines that understand the physical world well enough to be trusted in it: navigation without satellites, terrain reasoning, and safe movement among people. Without this program, a robot is a very fast way to have an accident. With it, machines can be trusted around people — which is the entire point.",
        "physical",
        '<a class="btn btn-red" href="research.html">All programs <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += prose("The idea", "Footing before speed.", [
        "The physical world is exactly where machines fail. Positioning signals are jammed or absent; ground is broken; dust blinds cameras; the network is the first casualty of any bad day. <strong>A machine that only works in clean conditions abandons its team precisely when it is needed.</strong> Ground exists to close that gap.",
        "The program's core insight is that navigation and safety are not features bolted onto a robot — they are the difference between a machine that earns a place near people and one that gets banished. So Ground studies how a machine reads terrain the way a scout does, how it tells firm rock from loose scree, how it senses a person before a corner, and how it keeps thinking when every link to the outside world is cut.",
        "Everything Ground builds is <strong>sovereign at the edge</strong>: it runs on the hardware the machine carries, so a cut or spoofed signal cannot blind it or walk it into a trap. Resilience that depends on something an adversary — or a power cut — can switch off is not resilience at all.",
    ])
    body += deepdive("Inside the program", "What Ground is working on.", [
        ("Navigation without satellites", "Reading terrain, landmarks, and structure to know where you are with no satellite fix — the way a scout navigates by the shape of the land. Built for our own platforms and licensed as a module to other makers' vehicles and aircraft."),
        ("Terrain reasoning", "Not just 'is there an obstacle' but 'will this ground hold' — mud from tarmac, scree from rock, a slope worth avoiding. This is what lets a carrier follow a team across country that would trap an ordinary wheeled machine."),
        ("Safe motion among people", "The judgment that earns a machine a corridor pass: sensing a person before a corner, slowing near a wheelchair, yielding to a stretcher, waiting at a door, stopping instantly on unexpected contact. The same problem in a ward and in a crowd, in different clothes."),
        ("Simulation before ground", "Rehearsing every behavior across thousands of simulated bad days — wind, dust, jamming, crowding, sudden falls — before it earns a live role. We offer this validation as a service to other makers too."),
    ])
    body += _stage(
        "navigation and terrain modules on our own platforms in pilots; safe-motion proven with clinical teams; simulation validation earning service revenue.",
        "modules licensed to other manufacturers; larger coordinated groups; safe motion matured across more crowded settings.",
        "machines that handle genuinely broken ground — rubble, collapsed structures — as fluently as a trained person.")
    body += crosslinks("Where Ground shows up", [
        ("Physical AI · the bridge","physical-ai.html"),("Physical AI in Defense","physical-ai-defense.html"),("Physical AI in Healthcare","physical-ai-healthcare.html")])
    body += band("Footing that holds when the world turns hostile.",
                 "Ground is where machines learn to be trusted in the real world. Tell us the terrain you work on.")
    faq=[("What is the Ground research program?","Ground is WeFight's Physical AI research program for navigation without satellites, terrain reasoning, and safe movement among people — the judgment that lets a machine be trusted in the physical world."),
         ("How does a machine navigate without GPS in the Ground program?","It reads terrain and landmarks directly, like a scout, and thinks on the hardware it carries — so it keeps working and finds its way with no satellite signal and no network.")]
    write("research-ground.html","Ground — machines that know where they stand · WeFight.AI",
          "Ground is WeFight's Physical AI research program: navigation without satellites, terrain reasoning, safe motion among people, and simulation validation. Footing before speed.",
          "research-ground.html","Physical AI navigation and terrain research",
          "Ground is WeFight's Physical AI research program: navigation without satellites, terrain reasoning that tells firm ground from loose, safe motion among people, and simulation-before-ground validation. Everything runs sovereign at the edge so cut or spoofed links cannot blind it.",
          body, faq)

# ============================================================ HANDS
def build_prog_hands():
    body = hero_block("Research program · Ρ · Hands",
        'Touching the world without <span class="glow-red">breaking</span> it.',
        "Hands is the program for gentle, adaptive manipulation — the craft of a machine that can hold, lift, and handle things near fragile people and delicate work without firm metal fingers being exactly wrong. The CEPHAI soft-manipulation family grows from this program, serving both industries.",
        "cephai",
        '<a class="btn btn-red" href="cephai.html">See CEPHAI <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">All programs →</a>')
    body += prose("The idea", "Softness is a capability, not a compromise.", [
        "Most robotic hands are built to be strong and precise, which makes them exactly wrong for the work that matters most to us: handling a specimen, steadying a probe against a patient, gripping something whose shape and fragility you do not know in advance. <strong>Hands studies the opposite quality</strong> — the adaptive, forgiving touch that an octopus arm has and a steel gripper never will.",
        "This is where CEPHAI's manipulation comes from. The program borrows from cephalopod biology: distributed control down the length of a limb, a body with no rigid skeleton, suckers that sense as much as they grip. The research question is how to give a machine <strong>force limits, softness detection, and a grip that adapts to what it holds</strong> — so it can work near bodies and near delicate things safely.",
        "Hands is deliberately paced as a long program. Gentle-motion assistance mature enough for everyday closeness to fragile people is a genuine research bet, and we label it as one. But the near-term work — sealed specimen handling, steady scanning support, adaptive grips for logistics — is already useful, and it funds the longer road.",
    ])
    body += deepdive("Inside the program", "What Hands is working on.", [
        ("Adaptive grip", "A grip that senses what it holds and adjusts — firm enough to carry, gentle enough not to crush, without being told in advance what the object is. The foundation of every CEPHAI manipulator class."),
        ("Force and softness sensing", "Giving a machine the sense of touch: how hard it is pressing, how soft the thing it touches is, when to stop. The difference between a machine that can work near a patient and one that must be kept away."),
        ("Sealed handling", "Hyper-sealed sample and specimen work with single-use cassettes — zero cross-contamination, no human contact with hazardous material. The containment never opens, and the handling is gentle enough not to damage what it carries."),
        ("Soft manipulation for closeness", "The long bet: manipulation gentle and aware enough for everyday closeness to fragile people — helping, steadying, assisting — with the never-treat rule holding throughout. Pursued carefully, labeled honestly."),
    ])
    body += _stage(
        "adaptive grip and sealed handling in service; CEPHAI Grip and Micro classes in early assistive use.",
        "CEPHAI Arm class in assistive service; steady-hands scanning matured across more examination types under clinician control.",
        "soft manipulation gentle enough for everyday closeness to fragile people — the careful road CEPHAI is on.")
    body += crosslinks("Where Hands shows up", [
        ("CEPHAI · the architecture","cephai.html"),("Robotics · the body","robotics.html"),("Physical AI in Healthcare","physical-ai-healthcare.html")])
    body += band("A touch machines have never had.",
                 "Hands is the craft of gentle manipulation. Tell us what needs handling with care.")
    faq=[("What is the Hands research program?","Hands is WeFight's research program for gentle, adaptive manipulation — force limits, softness detection, and grips that adapt to what they hold. The CEPHAI soft-manipulation family grows from it."),
         ("Is Hands related to CEPHAI?","Yes. CEPHAI's octopus-inspired manipulation comes directly from the Hands program: distributed control, no rigid skeleton, and a sensing, adaptive grip.")]
    write("research-hands.html","Hands — gentle, adaptive manipulation research · WeFight.AI",
          "Hands is WeFight's research program for gentle manipulation: adaptive grip, force and softness sensing, sealed handling, and the soft-manipulation road CEPHAI is on. Softness as a capability.",
          "research-hands.html","Soft robotic manipulation research",
          "Hands is WeFight's research program for gentle, adaptive manipulation: adaptive grip, force and softness sensing, sealed specimen handling, and soft manipulation for closeness to fragile people. It is the biological source of the CEPHAI manipulator family.",
          body, faq)

# ============================================================ TOGETHER
def build_prog_together():
    body = hero_block("Research program · Λ · Together",
        'Many machines, one <span class="glow-red">mind</span>.',
        "Together is the program for coordinating many machines into one working group: shared maps, divided labor, and graceful recovery when a member drops out. The VEKTR mesh and our sensing-swarm work live here — coordination for coverage and communication, never for attack.",
        "vektr",
        '<a class="btn btn-red" href="vektr.html">See VEKTR <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">All programs →</a>')
    body += prose("The idea", "Cleverness in the group, not the individual.", [
        "The crowded way to build capability is one exquisite, expensive machine. <strong>Together studies the opposite</strong>: many cheap, simple, single-purpose machines that share one picture and divide one job among themselves — and, the moment one is lost, re-divide the work without a word from a human. The intelligence lives in the coordination, not in any single member.",
        "This has two faces. One is <strong>VEKTR</strong>, the self-healing communication mesh with no center to attack: every node routes, so losing half the nodes loses zero capability. The other is the sensing swarm: groups of unarmed platforms that cover an area together and keep covering it when members drop out. Both share the same core question — how do many simple things behave like one reliable thing?",
        "Together holds a hard line. Its coordination is for <strong>coverage and communication only, never for attack</strong>. We build the swarm of eyes and the network that survives a bad day; we never build the swarm of weapons, whoever asks and however urgent the emergency. A human always holds the intent the group serves.",
    ])
    body += deepdive("Inside the program", "What Together is working on.", [
        ("Decentralized coordination", "Groups of machines that share one map and divide one area among themselves, with no central brain to knock out. Coverage that survives the loss of any single member, because no member is essential."),
        ("Self-healing mesh (VEKTR)", "A communication fabric where every node routes, traffic reroutes in milliseconds around a lost node, and frequency cycling stays ahead of jamming. The network is the mesh; there is no hub to destroy."),
        ("Graceful degradation", "The art of losing members without losing the mission: the group notices a gap, re-divides the work, and carries on. Cheapness becomes resilience when no single loss matters."),
        ("Human-held intent", "A commander states an intent — watch this stretch, follow that road — and the group arranges itself. The human holds the intent and every decision that flows from it; the machines only arrange the how."),
    ])
    body += _stage(
        "small coordinated groups that re-divide work when one drops; VEKTR mesh proven in denied conditions.",
        "larger swarms; ground and water members joining the same coordinated picture; predictive resilience matured.",
        "swarms that reason together about broken ground and contested conditions, arranging themselves around dangers no operator scripted.")
    body += crosslinks("Where Together shows up", [
        ("VEKTR · the mesh","vektr.html"),("Robots for Defense","robotics-defense.html"),("Physical AI in Defense","physical-ai-defense.html")])
    body += band("Many willing hands, not one precious one.",
                 "Together is how the cheap and the many out-cover the large and the precious. Tell us what needs covering.")
    faq=[("What is the Together research program?","Together is WeFight's research program for coordinating many machines into one group — shared maps, divided labor, and recovery when members drop out. VEKTR and the sensing swarm live here."),
         ("Is Together's coordination used for attack?","No. It is for coverage and communication only. WeFight builds the swarm of eyes and the resilient network, never a swarm of weapons, and a human always holds the intent.")]
    write("research-together.html","Together — coordinating many machines · WeFight.AI",
          "Together is WeFight's research program for machine coordination: decentralized coverage, the VEKTR self-healing mesh, graceful degradation, and human-held intent. Cleverness in the group.",
          "research-together.html","Swarm coordination and mesh research",
          "Together is WeFight's research program for coordinating many machines: decentralized coverage that survives losses, the VEKTR self-healing mesh with no center to attack, graceful degradation, and human-held intent. It is coordination and communication only, never attack.",
          body, faq)

# ============================================================ COMPANY
def build_prog_company():
    body = hero_block("Research program · Ω · Company",
        'Presence, without <span class="glow-green">pretense</span>.',
        "Company is the program behind AEON and our companion work: the quiet study of what presence, reminding, encouragement, and watchfulness are worth — and how a machine offers them without pretending to be human. Companions specialized by the person they serve, never one machine straining to suit everyone.",
        "aeon",
        '<a class="btn btn-green" href="aeon.html">See AEON <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">All programs →</a>')
    body += prose("The idea", "A companion is measured by the human time it returns.", [
        "There is a much-loved image of a soft, patient robot that watches over people. Most attempts to build it fail the same way: they try to make one all-in-one humanoid that does everything, and end up with something expensive, fragile, uncanny, and dishonest about what it can really do. <strong>Company keeps the soul of that idea and refuses the humanoid.</strong>",
        "Instead the program studies one consistent presence — a calm voice, a watchful manner, a familiar character — delivered through whatever simple body each setting needs. This is AEON: versioned for the home, the elder, the child, the recovering, the soldier, the workplace. The research is in what makes a presence <strong>genuinely comforting without ever pretending to be human</strong>, and how to specialize it by the person it serves rather than flattening it into one machine for everyone.",
        "Company is governed by three unbroken promises: <strong>never human, never medicine, never the one who decides.</strong> A companion is measured by how much human time it hands back to actual care — not by how much attention it captures. Dignity before cleverness, every time; and watchfulness that protects must never become surveillance that humiliates.",
    ], accent="green")
    body += deepdive("Inside the program", "What Company is working on.", [
        ("The consistent character", "One voice, one manner, one safety core across every AEON version, so a family relates to a single presence rather than a shelf of gadgets. Familiarity is comfort, and comfort is the point."),
        ("Specialization by person", "How a companion should differ for an older adult, a frightened child, a recovering patient, a soldier, or a demanding workplace — the same soul, dressed and tuned for each life it enters."),
        ("Watchfulness without surveillance", "Noticing a fall, a wander, a missed dose, a hard night — and telling a human only when it matters, with the person in control of what their family sees. Privacy engineered in, not promised."),
        ("The honesty of limits", "Teaching a companion to be gentle and present while being truthful about what it is not: not a nurse, not a friend who replaces friends, not a decision-maker. The honesty is what makes it trustworthy near the vulnerable."),
    ], accent="green")
    body += _stage(
        "AEON home, elder, and field versions in pilots, sharing one voice and safety core; the family window live across all of them.",
        "child and recovery versions in service; the character consistent across every setting; wider languages; shared use before personal use where budgets require.",
        "a companion that truly understands a household's rhythm, a child's fear, or a chaotic scene — pursued slowly, with the three promises never relaxed.")
    body += crosslinks("Where Company shows up", [
        ("AEON · the companion","aeon.html"),("Robots for Healthcare","robotics-healthcare.html"),("Healthcare","healthcare.html")], accent="green")
    body += band("A presence for the hours no one can be there.",
                 "Company is our most human-facing research, held to the strictest honesty. Tell us who needs watching over.",
                 ("Talk to us","contact.html"),("See AEON","aeon.html"))
    faq=[("What is the Company research program?","Company is WeFight's research program behind AEON and its companions: the study of presence, reminding, and watchfulness, delivered honestly through simple bodies specialized by the person served — never a humanoid, never pretending to be human."),
         ("How is a WeFight companion kept honest?","By three unbroken promises — never human, never medicine, never the one who decides — and by measuring it on how much human time it returns to care, with privacy engineered in.")]
    write("research-company.html","Company — presence without pretense · WeFight.AI",
          "Company is WeFight's research program behind AEON: one consistent presence versioned by person, watchfulness without surveillance, and the honesty of limits. Measured by the human time it returns.",
          "research-company.html","Companion robotics research program",
          "Company is WeFight's research program behind AEON: a consistent comforting character specialized by the person served, watchfulness without surveillance, and honesty about its limits. It keeps three promises — never human, never medicine, never the one who decides.",
          body, faq)

# ============================================================ MAKE
def build_prog_make():
    body = hero_block("Research program · Μ · Make",
        'Buildable near the <span class="glow-red">need</span>.',
        "Make is the surge program: design for volume by partner factories, additive manufacturing near the point of need, and rehearsed conversion playbooks for emergencies. A design that cannot be built at volume, quickly, near where it is needed, is only half a design.",
        "robotics",
        '<a class="btn btn-red" href="research.html">All programs <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += prose("The idea", "Complexity in the innovation, not on the balance sheet.", [
        "Make exists because a brilliant design that only one specialized factory can build, slowly and far away, fails the people who need it most. The program's discipline is that <strong>everything we design must be buildable at volume by an ordinary partner factory</strong>, with ordinary tooling and locally sourceable parts, near the terrain that needs it.",
        "This is the WeFight way applied to manufacturing: simple, single-purpose machines can be surge-produced; exquisite all-in-one machines cannot. So Make studies design-for-volume from the first sketch, <strong>additive manufacturing of spares near the point of need</strong> — a clinic's carrier should not wait a month for a bracket a printer two hours away could make overnight — and pre-written, physically rehearsed playbooks for converting willing civilian production lines to urgent needs.",
        "The program holds our red line even in emergency. What surges is <strong>eyes, ears, carriers, monitors, and shelter-grade equipment — never weapons or payloads</strong>, whoever asks and however urgent. And it keeps us asset-light: we hold designs, tooling knowledge, and playbooks; partners hold the factories. Our complexity lives in the innovation, not on the balance sheet.",
    ])
    body += deepdive("Inside the program", "What Make is working on.", [
        ("Design for volume", "Engineering every platform so a competent partner factory can produce it with ordinary tooling and locally sourceable parts. Qualifying partner lines in the terrains where we sell, so production sits near demand and freight never becomes the price."),
        ("Additive manufacturing", "Brackets, housings, jigs, and wear parts printed near the machines that need them. Spares published to certified service partners as a licence, not a chokehold — dependence on us for every screw is a business model we refuse."),
        ("Conversion playbooks", "Pre-written, pre-tested, physically rehearsed plans for converting civilian lines to urgent unarmed production in an emergency. The playbook is a product: written, rehearsed, and kept warm on retainer."),
        ("Asset-light by principle", "Holding designs, tooling knowledge, part files, and playbooks while partners hold factories and inventory — so a small company survives the long sales cycles of both its industries."),
    ])
    body += _stage(
        "first volume-designed platforms with a partner factory; printed spares to certified service partners.",
        "conversion playbook rehearsed end-to-end with a partner line; more qualified factories near demand.",
        "surge capacity that can multiply production of unarmed platforms in weeks when an emergency demands it, across multiple terrains at once.")
    body += crosslinks("Where Make shows up", [
        ("Robotics · the body","robotics.html"),("Robots for Defense","robotics-defense.html"),("Join & partner","join.html")])
    body += band("Designs that stay buildable when the world demands volume.",
                 "Make is how good designs reach the ground at scale. Manufacturers and production partners, this is your door.",
                 ("Join & partner","join.html"),("Contact us","contact.html"))
    faq=[("What is the Make research program?","Make is WeFight's surge-manufacturing program: design for volume by partner factories, additive manufacturing near the point of need, and rehearsed conversion playbooks for emergencies — all keeping the company asset-light."),
         ("Does Make ever produce weapons in an emergency?","No. Its surge capacity mass-produces eyes, ears, carriers, monitors, and shelter-grade equipment — never weapons or payloads, whoever asks and however urgent.")]
    write("research-make.html","Make — buildable near the need · WeFight.AI",
          "Make is WeFight's surge-manufacturing research program: design for volume, additive manufacturing near the point of need, conversion playbooks, and asset-light principle. Half a design isn't enough.",
          "research-make.html","Manufacturing and surge production research",
          "Make is WeFight's surge-manufacturing research program: design for volume by partner factories with locally sourceable parts, additive manufacturing of spares near the point of need, rehearsed emergency conversion playbooks for unarmed platforms only, and an asset-light principle.",
          body, faq)

# ============================================================ LEARN
def build_prog_learn():
    body = hero_block("Research program · Δ · Learn",
        'Leaving every place more <span class="glow-red">capable</span>.',
        "Learn is the human curriculum: operator training, technician certification, train-the-trainer, and career paths into AI, physical intelligence, and robotics for the regions where we work. A machine without a trained person nearby becomes expensive furniture within a year — and a region that must import every expert forever was never really served.",
        "join",
        '<a class="btn btn-red" href="join.html">Learn with us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">All programs →</a>')
    body += prose("The idea", "Dependence on us for every screw is a model we refuse.", [
        "Learn is a research program because teaching people to live with, run, and mend these machines is as hard and as important as building the machines. <strong>A deployment without trained people becomes scrap within a year.</strong> So Learn studies how to hand a place not just a machine, but the capability to keep it working — in plain and local languages, on real equipment, not slideware.",
        "The program builds structured paths from first exposure to certified technician, in partnership with local institutions, so the regions where we deploy <strong>grow their own experts instead of importing ours forever</strong>. It trains trainers, publishes maintenance guides anyone can follow, and designs machines to be fixable by the people who use them.",
        "Learn also connects to The Open Lab's open door: partner researchers, students on the career path, and teams whose own projects paused or failed find a working bench and honest staging for what they bring. Good work deserves a second life, and the people who do it deserve a way in.",
    ])
    body += deepdive("Inside the program", "What Learn is working on.", [
        ("Operator training", "Hands-on courses for the nurses, technicians, operators, and maintainers who will live with our systems — in plain and local languages, on real equipment. Shipped with every deployment, so the machine and its people arrive together."),
        ("Career paths & certification", "A structured path from first exposure to certified technician in AI, physical intelligence, and robotics, built with partner institutions and feeding both our deployments and the wider industry."),
        ("Train the trainer", "Teaching trainers, publishing maintenance guides anyone can follow, and designing machines to be fixable by their users — so capability spreads and does not bottleneck on us."),
        ("The second-life door", "A working bench and honest staging for partner researchers, students, and teams whose projects stalled — the human side of The Open Lab's open door."),
    ])
    body += _stage(
        "operator training shipping with every deployment; first certification cohorts with partner institutions.",
        "certification programme standing on its own; train-the-trainer scaled; career paths feeding the wider industry.",
        "regions where we work growing enough of their own experts that our role becomes support, not supply.")
    body += crosslinks("Where Learn shows up", [
        ("Join & partner","join.html"),("The Open Lab","research.html"),("Contact us","contact.html")])
    body += band("Leave every place more capable than you found it.",
                 "Learn is how capability stays where the machines are. Whether you want to learn or to teach, this is your door.",
                 ("Join & partner","join.html"),("Contact us","contact.html"))
    faq=[("What is the Learn research program?","Learn is WeFight's human-curriculum program: operator training, technician certification, train-the-trainer, and career paths into AI, physical intelligence, and robotics for the regions where WeFight works."),
         ("Can I train or build a career through WeFight?","Yes. Learn builds structured paths from first exposure to certified technician with partner institutions, and The Open Lab welcomes students, researchers, and paused projects. Email team@wefight.ai.")]
    write("research-learn.html","Learn — leaving every place more capable · WeFight.AI",
          "Learn is WeFight's human-curriculum research program: operator training, certification, train-the-trainer, and career paths into AI and robotics for the regions where we work.",
          "research-learn.html","AI and robotics training and career research",
          "Learn is WeFight's human-curriculum research program: operator training shipped with every deployment, technician certification and career paths built with local institutions, train-the-trainer, and a second-life door for paused projects. It leaves every place more capable than it found it.",
          body, faq)

if __name__=="__main__":
    build_prog_sight(); build_prog_ground(); build_prog_hands(); build_prog_together()
    build_prog_company(); build_prog_make(); build_prog_learn()
