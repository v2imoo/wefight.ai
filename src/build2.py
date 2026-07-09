#!/usr/bin/env python3
import os
from scaffold import head, nav, footer, greekbar, EMAIL
from illustrations import ILLOS
from build1 import hero_block, band, cards, linkcards, rows, write, specs, splitdoors, quote, prose, deepdive, crosslinks, domains, lifecycle, layers, scaleclasses, extref

# ============================================================ DEFENSE
def build_defense():
    body = hero_block("Defense vertical",
        'Intelligence that <span class="glow-red">wins</span> the fight.',
        "The decisive edge in modern conflict is the intelligence layer — the systems that see, understand, and act faster than the adversary. We build it: autonomous navigation in GPS-denied terrain, swarm coordination, CBRN identification, contested communications. Forces integrate our AI, perception, and platforms into their operations and come out smarter, faster, and harder to beat.",
        "defense",
        '<a class="btn btn-red" href="robotics-defense.html">The platforms <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += greekbar()
    body += prose("The edge", "Where the advantage lives now.", [
        "Conflict has moved. The decisive advantage is no longer only in the platform or the payload — it is in <strong>how fast a force can sense, understand, and act</strong>. That is the layer we build: perception, decision-making, and autonomous execution that compress the loop from hours to minutes and put the fielding force a step ahead.",
        "We build for the conditions real conflict imposes. <strong>Every system works without GPS, without cloud, without reliable communication</strong>, because those are the first things an adversary destroys. Navigation reads the ground itself. Intelligence runs on the machine. The mesh heals around lost nodes. We build for the bad day, because the bad day is the only one that matters.",
        "WeFight is in the name for a reason: we are built to give the people who fight the sharpest possible edge — <strong>situational dominance, faster decisions, coordinated force, and platforms that go where humans cannot</strong>. Forces integrate what we build into operations they command, and a human holds the decision at every step.",
    ])
    body += domains("Five domains", "Air. Sea. Land. Space. Cyber.",
        "Every environment has different physics. Our technology adapts to all of them — and VEKTR ties them into one picture when the infrastructure between them is gone.", [
        ("Air", "From micro-drones at ten meters to stratospheric watch at twenty kilometers. Counter-UAS awareness, autonomous cargo delivery, degraded-visual-environment navigation, and airspace deconfliction managing hundreds of autonomous platforms at once.",
         ["ISR fusion","Sensing swarms"]),
        ("Sea", "Surface patrol awareness, survey swarms, biomimetic drift sensors, mine-countermeasure mapping, undersea cable watch, and acoustic navigation where GPS cannot reach — covering the seventy percent of Earth that is water.",
         ["Acoustic nav","AUV swarms"]),
        ("Land", "Quadruped and wheeled scouts, tracked logistics crawlers, tunnel mapping, border awareness, powered exoskeletons for load, and drive-by-wire conversion of existing vehicles. Every terrain from desert to urban to subterranean.",
         ["Quadrupeds","Terrain AI"]),
        ("Space", "Orbital situational awareness, satellite inspection, constellation management, and debris tracking. The most unforgiving domain — no atmosphere, no second chances, every decision made autonomously and reviewed by a human.",
         ["Orbit tracking","Inspection"]),
        ("Cyber", "AI network defense, industrial-control-system protection, supply-chain-compromise detection, and electromagnetic-battlespace awareness. Protecting infrastructure against attacks that cross from the digital into the physical.",
         ["Threat detection","EM sensing"]),
        ("All domains connected — VEKTR", "VEKTR mesh networking ensures data flows across every domain regardless of which communication infrastructure has been destroyed. A ground sensor reaches an air commander in seconds through whatever path remains. No hub to knock out; the network is the mesh.",
         ["VEKTR mesh","No single point"], True),
    ])
    body += lifecycle("Lifecycle", "Before, during, and after.", [
        ("Readiness", "Before deployment", "Training simulation, supply-chain monitoring, industrial-base health, stockpile modeling, predictive maintenance, and autonomous-system validation — so forces arrive ready and equipment readiness is a schedule, not a hope."),
        ("Operations", "During", "Decision acceleration, autonomous force protection, multi-domain integration, casualty-evacuation support, CBRN detection, and real-time battle-damage assessment. A human holds every decision."),
        ("Stabilization", "After", "Mine clearance, infrastructure assessment, humanitarian logistics, evidence collection, environmental recovery, and monitoring through a governance transition — the work that holds ground after the fighting stops."),
    ])
    body += layers("Approach", "How the three layers work in defense.", [
        ("Α", '<span class="glow-red">AI</span>', "Threat prediction, mission planning, and intelligence fusion — software that upgrades the defense hardware a force already owns, turning existing sensors into one clear picture.", "Software that upgrades existing hardware."),
        ("Φ", '<span class="glow-red">Physical AI</span>', "GPS-denied navigation, CBRN sensing, and terrain adaptation — perception and response at the edge, on the machine, with no cloud needed and no link to jam.", "Perception at the edge, no cloud."),
        ("Ρ", '<span class="glow-red">Robotics</span>', "Sensing drones, quadrupeds, survey craft, exoskeletons, and tracked crawlers — hardware platforms that go where humans cannot and carry what humans should not.", "Platforms that go where humans can't."),
    ])
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Deterrence, deeper</span>
      <h2>Win by making the attack fail.</h2>
      <p>Beyond the domains sits Theta (Θ) — our deterrence posture. An attack is a chain: find, aim, reach, hit, confirm. Break any link and it fails. We break all five, without ever touching the attacker.</p></div>
      {cards([
        ("Λ1","Deny the finding","Xi (Ξ) decoy fields — many cheap identical objects hiding the one real thing — plus signature reduction and restless movement keep the attacker's map wrong."),
        ("Λ2","Break the aiming","A protective bubble — Tau (Τ) — over our own space clouds hostile positioning so an attack meant for us can't get a clean fix. Within our space, never a reach into theirs."),
        ("Λ3","Absorb the reaching","No single point to break: sensing and command spread across many cheap nodes, and decoys soak up an expensive strike for the price of a shell."),
        ("Λ4","Blunt the hitting","Hardening and dispersion mean a strike that lands removes a replaceable fraction and changes nothing."),
        ("Λ5","Deny the confirmation","After any strike, concealment makes it hard to tell what was hit, and fast recovery makes it look futile within hours."),
        ("Θ","The effect","Their will erodes, their economics break, their planning fails — and the best attack is the one never launched because it's judged pointless."),
      ])}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">On every ground</span>
      <h2>Same bones, different boots.</h2>
      <p>One platform family, hardened for each terrain — glacier and plateau, valley and forest, desert and delta, the long coast, the open sky, the city, and the farm at the edge of the line. We prove in the hardest terrains first.</p></div>
      {rows([
        ("Cold & high","Glacier and plateau","Batteries kept warm by design, machines rated honestly for thin air, weather-window awareness and route watching where every climb costs a life."),
        ("Valleys","Mountain passes","Where ridges shadow satellite signals, navigation-without-satellites becomes the whole point — machines read the valley itself."),
        ("Water","Rivers, deltas, and the open sea","Amphibious rovers, drifting sensor buoys, and coastal awareness that understands the ordinary — ten thousand fishing boats — so the unusual surfaces on its own."),
        ("Crowded","Cities, villages, and farms","Awareness first: fusing what a city already has into one calm picture, and learning the ordinary life of a border that runs through somebody's field."),
      ])}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Platforms in defense</span>
      <h2>The systems that carry this work.</h2></div>
      <div class="doors">
        <a class="door" href="vektr.html" data-reveal>
          <div class="dsvg">{{VEKTR}}</div>
          <h3 class="glow-red">VEKTR</h3>
          <p>A self-healing mesh with no center to attack. Destroy any node; traffic reroutes in milliseconds. The network is the mesh.</p>
          <span class="go">Explore VEKTR →</span>
        </a>
        <a class="door" href="cephai.html" data-reveal data-d="2">
          <div class="dsvg">{{CEPHAI}}</div>
          <h3 class="glow-red">CEPHAI</h3>
          <p>Sealed CBRN sensing, tunnel and structure reconnaissance, and reconfigurable carriers that read hazards a person should never walk toward.</p>
          <span class="go">Explore CEPHAI →</span>
        </a>
      </div>
    </div></section>""".replace("{VEKTR}", ILLOS['vektr']()).replace("{CEPHAI}", ILLOS['cephai']())
    body += crosslinks("Go deeper on defense", [
        ("AI in Defense","ai-defense.html"),("Physical AI in Defense","physical-ai-defense.html"),("Robots for Defense","robotics-defense.html")])
    body += extref("Extended capability",
        "Offensive and force-application programs.",
        "Selected defense programs — including offensive and force-application concepts — are developed and maintained by WeFight outside this site, under separate access. Cleared partners and defense customers can request the extended briefing.",
        "Request the briefing")
    body += band("Give your force the sharpest edge.",
                 "We've started proving deterrence, awareness, and field platforms at real sites. Tell us what you need to win.",
                 ("Talk to us","contact.html"),("See our research","research.html"))
    faq=[("Does WeFight make offensive weapons?","WeFight builds the intelligence layer — perception, navigation, coordination, CBRN sensing, and contested communications — that defense forces integrate into their operations to gain a decisive edge. A human holds every decision. Extended force-application programs are maintained separately under cleared access."),
         ("What domains does WeFight's defense work cover?","All five: Air, Sea, Land, Space, and Cyber — tied together by the VEKTR mesh so data flows across domains even when communication infrastructure is destroyed."),
         ("Do WeFight's systems work without GPS or cloud?","Yes. Every system is built for denied environments — no GPS, no cloud, no reliable communication — because those are the first things an adversary destroys."),
         ("How can a defensive company weaken an adversary?","By making attacks fail: decoys that absorb strikes, concealment that ruins targeting, dispersion that limits damage, and fast recovery. When each strike costs a great deal and achieves nothing, an adversary's will and economics break — without any strike into their territory.")]
    write("defense.html","Defense — intelligence that protects forces · WeFight.AI",
          "WeFight builds the intelligence layer for defense across Air, Sea, Land, Space, and Cyber — navigation in GPS-denied terrain, swarm coordination, CBRN ID, contested comms. Not weapons — intelligence.",
          "defense.html","AI, Physical AI and Robotics for defense across five domains",
          "WeFight's Defense vertical builds the intelligence layer — AI, Physical AI, and Robotics — across five domains (Air, Sea, Land, Space, Cyber) and the full lifecycle (readiness, operations, stabilization). It covers GPS-denied navigation, swarm coordination, CBRN identification, and contested communications via the VEKTR mesh. It builds no weapons; a human holds every decision.",
          body, faq)


def build_healthcare():
    body = hero_block("Healthcare vertical",
        'Technology that <span class="glow-green">supports clinicians</span>.',
        "We do not develop drugs, treatments, or medical procedures. We build the intelligent systems that help medical teams deliver care better, faster, and to more people — diagnostic support that catches what fatigue hides, logistics that give nurses their time back, and watchfulness for people who are alone or far from care.",
        "healthcare",
        '<a class="btn btn-green" href="robotics-healthcare.html">The platforms <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += greekbar()
    body += prose("The edge", "Multiply the clinician.", [
        "Healthcare's hardest problem in most of the world is arithmetic, not science: too few trained people, too many who need them, too much distance between the two, and too much of every skilled shift spent on tasks that need hands but not a licence. <strong>We build the hands, the wheels, and the watchfulness that give clinicians their time back</strong> — and we stop firmly at the line where medicine begins.",
        "A radiologist reading a hundred scans a day, with a careful second reader flagging what fatigue makes invisible on scan number eighty-seven, catches more. A nurse freed from hauling linen and chasing samples spends that hour on the patient. A grandmother living alone has a house that notices her fall and reaches her daughter in seconds. <strong>None of this replaces the clinician; all of it multiplies them.</strong>",
        "Our machines measure, carry, lift, remind, and watch, and they hand the judgment to the clinician — a second reader that catches what fatigue hides, hands that never tire, and watchfulness that never blinks. We build to clinical-grade validation because anything that touches a patient has to earn its place.",
    ], accent="green")
    body += layers("Approach", "How the three layers work in healthcare.", [
        ("Α", '<span class="glow-green">AI</span>', "Diagnostic pattern support across imaging, pathology, and lab results; clinical decision support that helps a team see what fatigue hides; patient-flow optimization that cuts waits; and predictive analytics that flag a patient at risk before symptoms escalate. A second reader, never the final word.", "Better tools, not a replacement for the doctor."),
        ("Φ", '<span class="glow-green">Physical AI</span>', "Real-time tissue and object sensing; wearable and ambient sensors watching vitals continuously and detecting deterioration hours before clinical alarms trigger; smart-room environments that adapt to a patient's condition. Perception at the edge, private by design.", "Deterioration caught hours before the alarm."),
        ("Ρ", '<span class="glow-green">Robotics</span>', "Hospital logistics robots moving supplies, medications, and specimens without staff intervention; rehabilitation exoskeletons adapting to each patient's recovery; autonomous bed transport turning two-nurse tasks into one; pharmacy automation eliminating dispensing errors. Bolt-on autonomy kits upgrade equipment you already own.", "Affordable by design — upgrade, don't replace."),
    ], accent="green")
    body += domains("Applications", "Where we apply these technologies.",
        "Six settings where the intelligence layer gives a clinical team back its time and its reach.", [
        ("Continuous patient monitoring", "Wearable and ambient sensors tracking heart rhythm, respiration, oxygen, movement, and sleep continuously. AI detects deterioration patterns hours before clinical alarms trigger — moving from reactive crisis response to predictive intervention. It flags; a clinician decides.",
         ["Wearables","Early warning"]),
        ("Diagnostic support", "AI reading medical imaging — X-ray, CT, MRI, ultrasound, pathology — as a second reader alongside the physician. It catches subtle findings fatigue makes invisible after hours of continuous reading, and prioritizes critical cases so urgent findings reach clinicians first. 'Needs review', never 'has condition'.",
         ["Second reader","Triage queue"]),
        ("Hospital logistics automation", "Autonomous mobile robots moving medications, specimens, meals, linens, and waste through corridors around the clock. Bolt-on drive modules convert existing carts into self-navigating assets — no expensive purpose-built platforms. Nursing staff freed from transport to focus on patients.",
         ["AMRs","Bolt-on kits"]),
        ("Rehabilitation robotics", "Powered exoskeletons adapting to each patient's recovery — increasing resistance as strength returns, adjusting range of motion to healing. AI tracks the recovery trajectory and alerts clinicians when progress deviates. Making rehabilitation measurable, consistent, and personal.",
         ["Exoskeletons","Recovery tracking"]),
        ("Field and remote medicine", "CEPHAI containerized diagnostic capability deployable to disaster zones, remote communities, and thinly-served districts. AI-assisted triage in mass-casualty events, sorting faster and more consistently than manual assessment. Bringing measurement and awareness to where the clinic cannot be.",
         ["CEPHAI lab","Triage"]),
        ("The alone and the unreached", "For the person with no relative next door and no way to reach a hospital in time — a small family of single-purpose devices: the watcher that notices a fall, the caller that reaches a human in seconds, the runner that delivers medicine the last mile, the guide that talks a neighbor through first aid. No one faces the emergency alone.",
         ["Watcher","Caller","Runner","Guide"], True),
    ], accent="green")
    body += lifecycle("Long stay · Omega (Ω)", "Age, recovery, and the places both happen.", [
        ("Facilities", "Retirement & recovery centers", "Logistics carriers, lifting help, night watchfulness that notices the fall and the wander, and a morning summary for the matron in plain words — equipped and subscribed as a package an operator can order whole."),
        ("Homes", "Aging in place", "A companion, discreet watchfulness tuned to the person's own normal, kept schedules, and the family window — with the elder in control of what the family sees. Privacy engineered in, not promised."),
        ("Step-down", "Recovery as a product", "Monitored recovery that frees an acute hospital bed and gives the family watchfulness they couldn't provide alone — the arithmetic that helps the hospital, the patient, and the family at once."),
    ], accent="green")
    body += prose("Dual-use", "Defense research that saves civilian lives.", [
        "The same precision serves both verticals because the underlying physics is the same. <strong>The gentle, adaptive manipulation that steadies a probe against a patient is the same craft that lets a machine handle a hazard in the field.</strong> Our Physical AI research does not belong to one industry — it belongs to the problem.",
        "CEPHAI was designed to identify CBRN threats in the field, with sealed autonomous sample handling and on-board AI identification. <strong>The same sealed handling and identification works for rapid pathogen detection and clinical laboratory automation</strong> — battlefield to hospital, one architecture, two missions, and a human holding the decision in both.",
    ], accent="green")
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Platforms in healthcare</span>
      <h2>The systems that carry this work.</h2></div>
      <div class="doors">
        <a class="door green" href="aeon.html" data-reveal>
          <div class="dsvg">{{AEON}}</div>
          <h3 class="glow-green">AEON</h3>
          <p>The gentle presence that never leaves — one companion versioned for the home, the elder, the child, and the recovering. Never medicine, never pretending to be human.</p>
          <span class="go">Explore AEON →</span>
        </a>
        <a class="door green" href="cephai.html" data-reveal data-d="2">
          <div class="dsvg">{{CEPHAI}}</div>
          <h3 class="glow-green">CEPHAI</h3>
          <p>Sealed specimen handling, gentle soft-manipulation for work near bodies, and logistics crawlers that move samples and supplies through busy facilities.</p>
          <span class="go">Explore CEPHAI →</span>
        </a>
      </div>
    </div></section>""".replace("{AEON}", ILLOS['aeon']()).replace("{CEPHAI}", ILLOS['cephai']())
    body += crosslinks("Go deeper on healthcare", [
        ("AI in Healthcare","ai-healthcare.html"),("Physical AI in Healthcare","physical-ai-healthcare.html"),("Robots for Healthcare","robotics-healthcare.html")], accent="green")
    body += band("Give your clinicians their time back.",
                 "We've started with logistics, watchfulness, and companions in real facilities and homes. Tell us where the load is heaviest.",
                 ("Talk to us","contact.html"),("See our research","research.html"))
    faq=[("Does WeFight practice medicine, do surgery, or make diagnoses?","WeFight builds the intelligence layer that multiplies clinical teams — diagnostic pattern support, logistics, monitoring, assistance, and watchfulness. Its machines measure, carry, lift, remind, and watch, and hand the medical judgment to the clinician."),
         ("How does WeFight's AI help clinicians?","As a second reader and a clearer view: catching findings fatigue hides across imaging and labs, prioritizing critical cases, optimizing patient flow, and flagging deterioration hours before alarms — while a clinician always makes the medical judgment."),
         ("How does WeFight help people who live alone or far from care?","With a small family of single-purpose devices — a watcher that notices a fall, a caller that reaches a human instantly, a runner that delivers medicine the last mile, and a guide that talks someone through first aid — so no one faces an emergency alone."),
         ("Is WeFight's healthcare technology affordable for low-resource settings?","Yes, by design: rugged, low-power, local-language devices, bolt-on autonomy kits that upgrade existing equipment, leases and shared use, and pricing that pays for itself in staff-hours returned and journeys avoided.")]
    write("healthcare.html","Healthcare — technology that supports clinicians · WeFight.AI",
          "WeFight builds the intelligence layer for healthcare: diagnostic support, continuous monitoring, logistics robots, rehabilitation, field medicine, and long-stay care. Support, never medicine.",
          "healthcare.html","AI, Physical AI and Robotics supporting healthcare teams",
          "WeFight's Healthcare vertical builds the intelligence layer — AI diagnostic support, continuous monitoring, hospital logistics robots, rehabilitation, field medicine, and long-stay care (Omega). It supports clinicians and never practices medicine: it measures and flags but never diagnoses, treats, or does surgery, and a clinician always concludes.",
          body, faq)


def build_robo_def():
    body = hero_block("Ρ · Rho for Defense",
        'The cheap many, not the precious <span class="glow-red">one</span>.',
        "Most of a protective force's day is carrying, patrolling, checking, and maintaining — heavy, repetitive work that wears out people. We build the machines for the ordinary twenty-three hours — the carrying, scouting, and inspecting that wears people down — in numbers a force can actually afford.",
        "robo_def",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="defense.html">Defense →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The working fleet</span>
      <h2>Single-purpose, in numbers.</h2></div>
      {cards([
        ("ATLAS","ATLAS — the load-bearer","An unarmed ground platform that shoulders a team's burden — packs, water, batteries, equipment — and follows on its own across country that would strand a wheeled machine. It carries everything and can fire nothing."),
        ("SENTRY","SENTRY — the tireless watch","Walks the line without rest — the fence, the culverts, the meters, the dull and dirty and dangerous stretches no one should patrol by hand — feeding every reading into the awareness spine."),
        ("depot","Base logistics","Carriers that move stores and spares between buildings on a schedule or on call, day and night, so the quartermaster sees stock move in real time."),
        ("watcher","Sensing craft, built for volume","Small, cheap, unarmed aircraft built for looking and listening — designed from day one for volume production. They carry sensors and lights; never anything else."),
        ("swarm","Λ · Many eyes, one picture — VEKTR","Groups of unarmed sensing platforms that share one map, divide an area among themselves, and re-divide when one drops out. Coordination for coverage, never for attack."),
        ("support","Support for the people","For soldiers in training and rehabilitation: machines that pace exercises, keep schedules, and carry loads. Support for the person, never a substitute for the medic."),
      ])}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Why less technology wins here</span><h2>Cheap by design is resilient by design.</h2></div>
      {rows([
        ("Economics","A hundred for the price of one","A force can field a hundred watchers for the price of one exquisite drone, and cover a hundred times the ground."),
        ("Resilience","Lose ten, barely notice","Lose ten cheap watchers and the picture hardly dims. Lose the one precious drone and you are blind."),
        ("Buildability","Surge when it matters","Simple, single-purpose machines can be built by ordinary partner factories nearby — and our making arm, Mu (Μ), can multiply production in weeks."),
        ("Safety","Simplicity holds the line","A watcher that carries only eyes can never be turned into anything else. Simplicity is the surest guarantee of our red line."),
      ])}
    </div></section>"""
    body += deepdive("The fleet in depth", "Each machine, and what it replaces.", [
        ("ATLAS — the load-bearer", "A soldier on foot carries sixty to a hundred pounds of pack, water, batteries, and equipment, and every pound costs endurance, speed, and attention. ATLAS shoulders that burden and follows on its own across ground that would strand a wheeled machine — reading terrain the way a scout does, keeping formation without a tether, and going quiet when the mission needs quiet. It carries everything a team carries, so the team carries less."),
        ("SENTRY — the tireless watch", "Perimeter walking, culvert checking, meter reading, and route inspection are the tasks that exhaust a watch and dull attention over a long night. SENTRY does them without rest — the same route, the same discipline, hour after hour — and feeds every reading into the awareness spine, so a small team can genuinely know a large, quiet area without burning out."),
        ("Base and depot logistics", "Inside bases and depots, carriers move stores, spares, and supplies between buildings on a schedule or on call, day and night, keyed to the awareness spine so the quartermaster watches stock move in real time. The dull, constant, essential work of keeping a base supplied, taken off human backs."),
        ("Sensing craft in numbers", "Small, cheap, single-purpose aircraft and ground platforms built for looking and listening — designed from day one for volume production by partner factories. They share one map, divide an area among themselves, and re-divide when one drops out. A force fields a hundred watchers for the price of one exquisite drone, and covers a hundred times the ground."),
    ])
    body += prose("Why cheap and many wins", "The math an adversary cannot beat.", [
        "The crowded approach to unmanned systems is one exquisite platform — flies far, sees everything, costs a fortune, and is too valuable to risk. <strong>We field the opposite: many plain platforms, each cheap enough to lose without flinching.</strong> The cleverness lives not in any single machine but in how they share, divide, and carry on when one is gone.",
        "This changes the arithmetic of every engagement. When a hundred cheap watchers cover the ground one expensive drone would, losing ten barely dims the picture — and losing the one precious asset leaves a force blind. <strong>Cheapness is resilience.</strong> Simplicity is also buildability: plain, single-purpose machines can be produced by ordinary partner factories near the terrain that needs them, and surge-produced in weeks when an emergency demands it.",
        "The same logic runs across ground, air, and water: cheap single-purpose devices — a carrier, a fence-follower, a buoy — coordinated over one awareness spine, sharing one family of parts. It is the WeFight signature applied to the oldest goal in defense: field more capability, in more places, for less, and keep working when the expensive things are gone.",
    ])
    body += crosslinks("Related", [
        ("VEKTR · the mesh","vektr.html"),("Defense","defense.html"),("Together · research","research-together.html")])
    body += extref("Extended platforms",
        "Force-application and offensive platform variants.",
        "Beyond the field-support fleet, WeFight develops offensive and force-application platform variants that are maintained outside this site under separate access. Cleared defense customers can request the extended catalog.",
        "Request the catalog")
    body += band("Give your force coverage it can afford.",
                 "We've started building the working fleet. Tell us where your people carry the most.")
    faq=[("What robots does WeFight build for defense?","The field-support fleet: ATLAS the load-bearer, SENTRY the tireless watch, base-logistics carriers, and cheap single-purpose sensing craft that coordinate in numbers. Extended force-application and offensive platform variants are maintained separately under cleared access."),
         ("What makes WeFight's drone approach different?","Instead of one exquisite, expensive aircraft, WeFight fields many cheap, single-purpose ones that share one picture and re-divide the work when one is lost. It's cheaper, far more resilient, and can be surge-produced.")]
    write("robotics-defense.html","Robots for Defense — the unarmed working fleet · WeFight.AI",
          "WeFight's defense robots: ATLAS the load-bearer, SENTRY the tireless watch, base logistics, and single-purpose sensing craft in coordinated numbers.",
          "robotics-defense.html","Unarmed robotics for defense support",
          "WeFight's defense robots: ATLAS carries a team's load across broken ground, SENTRY inspects and keeps tireless watch, base logistics carriers move stores, and cheap single-purpose sensing craft coordinate in numbers to give a force coverage it can afford.",
          body, faq)

# ============================================================ ROBOTICS — HEALTHCARE
def build_robo_health():
    body = hero_block("Ρ · Rho for Healthcare",
        'Carriers, companions, and calm <span class="glow-green">corridors</span>.',
        "Ask any nurse where the shift goes: hauling, fetching, walking samples, pushing carts. Every one of those hours was trained and paid to do something no machine can — care. Our robots take the rest, in hospitals, clinics, recovery centers, retirement homes, and people's own homes.",
        "robo_health",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="healthcare.html">Healthcare →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The working fleet</span>
      <h2>Beside the clinician, never instead.</h2></div>
      {cards([
        ("carry","The logistics fleet","Carriers that move medications, samples, linen, and meals through crowded wards on the safe-motion layer, day and night — hundreds of staff-hours a month, measured and reported."),
        ("lift","Lifting and turning help","Gentle transfer that protects patients from pressure wounds and protects nurses and family carers from the injuries that end careers — under the carer's command."),
        ("present","Remote presence","A cart that carries a specialist's face, eyes, and voice through many facilities in a day: virtual rounds and a consultant present in minutes down a long road."),
        ("measure","The measuring station","Vitals and readings captured and sorted for the clinician's attention — built for low literacy, local languages, dust, heat, and power cuts. It measures; a human concludes."),
        ("company","Companions, specialized by person","For older adults, recovering children, demanding workplaces, and soldiers in rehabilitation. They keep company and keep watch; they never treat, and never pretend to be human."),
        ("home","For the alone at home","The watcher, caller, runner, and guide — a small team of single-purpose devices so a person living alone is never truly alone in an emergency."),
      ])}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The rule of form</span>
      <h2>Carts before humanoids, always.</h2>
      <p>The companion family shares its modules — voice, watchfulness, scheduling, safe motion — across every variant, and shares motors and spares with the defense platforms. One family of parts, two industries, one set of trained technicians. No surgical robotics, no diagnosis, no treatment.</p></div>
    </div></section>"""
    body += deepdive("The fleet in depth", "Each machine, and the hour it returns.", [
        ("The logistics fleet", "A nurse can spend a third of a shift hauling linen, fetching supplies, and walking samples to the lab — hours trained and paid for care, spent on transport. Our carriers move medications, samples, linen, and meals through crowded wards on the safe-motion layer, day and night; dispensary sorting packs and labels reliably and flags expiries; disinfection rovers work empty corridors after hours. Together they hand a facility back hundreds of staff-hours a month — a number we measure and put in the monthly report, because it is the business case."),
        ("Lifting and turning help", "Lifting and turning immobile patients is the injury that ends nursing careers and the neglect that causes pressure wounds. Our transfer assistance senses weight shift and adjusts support in real time — gentle motion, under the carer's command, with the carer's hands free to care. It protects the patient from pressure injury and the nurse from the back injury that would end their work."),
        ("Remote presence", "A cart carries a specialist's face, eyes, and voice through many facilities in a day: virtual rounds, remote guidance for local staff, a consultant present in minutes down a road that takes a day to drive. Paired with a steady scanning arm that holds a probe at the right pressure while the specialist guides, examination itself travels — the skill goes to the patient instead of the patient to the skill."),
        ("The measuring station", "Kiosks and portable stations capture vitals and readings and sort who most needs a clinician's attention — built for low literacy, local languages, dust, heat, power cuts, and long queues. Placed in facilities, workplaces, and community points, they move care's front door closer to where people already are. They measure and flag; a human concludes."),
        ("Companions, specialized by person", "For older adults living alone, children in long recoveries, workers in demanding roles, and soldiers in rehabilitation — machines that keep a medication schedule, notice a fall, encourage the day's exercises, keep a lonely evening less lonely, and call a human the moment one is needed. Each is specialized by the person it serves, not one robot pretending to suit everyone."),
    ], accent="green")
    body += prose("The rule of form", "Carts before humanoids, dignity before cleverness.", [
        "The crowded vision of a hospital robot is a humanoid nurse — expensive, fragile, uncanny, and dishonest about what it can really do. <strong>We build the opposite: simple, single-purpose machines that each master one task and share a common family of parts</strong> with each other and with our defense platforms. One family, two industries, one set of trained technicians.",
        "Every companion in the fleet shares its modules — voice, watchfulness, scheduling, safe motion — across every variant, so the character a family relates to stays consistent even as the body changes to fit the setting. <strong>A companion is measured by how much human time it returns to actual care</strong>, not by how much attention it captures.",
        "And the line that makes these machines trusted where trust is everything: they carry, lift, measure, remind, and watch — <strong>and they hand every medical judgment to the clinician</strong>. No surgery, no diagnosis, no treatment. Support, always; the human, always, at the point of the decision.",
    ], accent="green")
    body += crosslinks("Related", [
        ("AEON · the companion","aeon.html"),("Healthcare","healthcare.html"),("Company · research","research-company.html")], accent="green")
    body += band("Give the shift back to care.",
                 "We've started with carriers, lifting help, and companions in real facilities and homes. Tell us where the load is heaviest.")
    faq=[("Do WeFight's healthcare robots perform surgery or diagnosis?","No. They carry, lift, measure, remind, and keep watch beside clinical teams. WeFight builds no surgical robotics and its machines never diagnose or treat — a human always concludes."),
         ("What kinds of places do WeFight's healthcare robots work in?","Hospitals, clinics, recovery centers, retirement homes, and people's own homes — including single-purpose devices that watch over people who live alone or far from care.")]
    write("robotics-healthcare.html","Robots for Healthcare — carriers, companions, care · WeFight.AI",
          "WeFight's healthcare robots work beside clinicians: logistics carriers, lifting help, remote presence, measuring stations, and companions for hospitals, homes, and the alone. Never medicine.",
          "robotics-healthcare.html","Robotics supporting healthcare teams and patients",
          "WeFight's healthcare robots support clinical teams and patients: logistics carriers, gentle lifting help, remote-presence rounds, measuring stations, and companions specialized by person — across hospitals, clinics, recovery centers, retirement homes, and private homes. They never perform surgery, diagnosis, or treatment.",
          body, faq)

# ============================================================ RESEARCH
def build_research():
    body = hero_block("The Open Lab",
        'Research kept <span class="glow-red">honest</span> — and open.',
        "Our research divides quietly into standing programs, each carrying honest staging: what works now, what comes next, and what is a genuine bet — labeled as a bet. The Open Lab is also a door: for researchers, startups, and teams whose own projects paused or failed. Good work deserves a second life.",
        "research",
        '<a class="btn btn-red" href="join.html">Bring your work <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Standing programs</span>
      <h2>Where the work lives.</h2>
      <p>Seven standing programs, each with its own page, its own honest staging, and its own open door. We don't shout them; we keep them running.</p></div>
      {linkcards([
        ("Ο · Sight","The awareness spine","Fusing whatever sensors a place has into one plain picture with sorted priorities — and extending awareness from watching into planning.","research-sight.html"),
        ("Φ · Ground","Machines that know where they stand","Navigation without satellites, terrain reasoning, and safe movement among people. Footing before speed.","research-ground.html"),
        ("Ρ · Hands","Touching without breaking","Gentle, adaptive manipulation — the craft a machine needs to work near fragile people and delicate things. The source of CEPHAI's touch.","research-hands.html"),
        ("Λ · Together","Many machines, one mind","Coordination of many machines into one working group: shared maps, divided labor, graceful recovery. VEKTR and the sensing swarm live here.","research-together.html"),
        ("Ω · Company","Presence without pretense","What presence, reminding, and watchfulness are worth — and how a machine offers them without pretending to be human. The source of AEON.","research-company.html"),
        ("Μ · Make","Buildable near the need","Design for volume, additive manufacturing at the point of need, and rehearsed conversion playbooks for emergencies — unarmed only.","research-make.html"),
      ])}
      <div style="margin-top:22px">{linkcards([
        ("Δ · Learn","Leaving every place more capable","Operator training, technician certification, train-the-trainer, and career paths into AI, physical intelligence, and robotics — plus a second life for paused work.","research-learn.html"),
      ],"g3")}</div>
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">An open door</span>
      <h2>Δ · Learn — and a second life for good work.</h2>
      <p>The human curriculum — operator training, technician certification, and career paths into AI, physical intelligence, and robotics for the regions where we work. And a genuine welcome for partner researchers, students, and teams whose projects stalled: a working bench and honest staging for what they bring.</p></div>
    </div></section>"""
    body += prose("How the Open Lab works", "Honest staging, and an open door.", [
        "Every program in the Open Lab carries the same honest staging, and we hold ourselves to it publicly. <strong>Now</strong> is what runs in real deployments today. <strong>Next</strong> is what we expect to field in one to two years. <strong>Later</strong> is a genuine research bet — and we label it as a bet, not a promise, because a company that dresses its hopes as its capabilities loses the trust that took years to earn.",
        "The Lab is also literally a door. Beyond our own work, it is <strong>an open partnership program for researchers, startups, and teams whose own projects stalled or failed</strong> — offering funding, lab-building support, or shared-lab space. Good work deserves a second life, and some of the best ideas in this field are sitting in paused projects whose only problem was timing or runway.",
        "What ties the programs together is that none of them chases the next big model for its own sake. <strong>Every program grounds the best available intelligence in a specific, physical, useful problem</strong> — awareness, footing, touch, coordination, presence, manufacture, and the people who run it all. Research that reaches the ground is the only research we count.",
    ])
    body += crosslinks("The seven programs", [
        ("Sight · awareness","research-sight.html"),("Ground · navigation","research-ground.html"),("Hands · manipulation","research-hands.html")])
    body += band("Have work that deserves a second life?",
                 "Researchers, startups, and paused projects are welcome here. Tell us what you're building.",
                 ("Join &amp; partner","join.html"),("Contact us","contact.html"))
    faq=[("What is The Open Lab?","The Open Lab is WeFight's research showcase and open partnership program. It runs standing programs in awareness, navigation, manipulation, coordination, companions, and manufacturing, and welcomes outside researchers, startups, and teams whose projects paused or failed."),
         ("Can I bring a paused or failed project to WeFight?","Yes. The Open Lab is explicitly open to teams whose own work stalled, offering a working bench and honest staging — now, next, and later.")]
    write("research.html","The Open Lab — research and open partnership · WeFight.AI",
          "WeFight's Open Lab runs honest, staged research in awareness, navigation, manipulation, coordination, companions, and manufacturing — and welcomes outside researchers and paused projects.",
          "research.html","Open research and partnership programs",
          "WeFight's Open Lab runs standing research programs — awareness (Sight), navigation (Ground), manipulation (Hands), coordination (Together), companions (Company), manufacturing (Make), and training (Learn) — each with honest now/next/later staging. It welcomes outside researchers, startups, and paused or failed projects.",
          body, faq)

# ============================================================ JOIN
def build_join():
    body = hero_block("Join &amp; partner",
        'There is a door here for <span class="glow-white">you</span>.',
        "We've started to build something large with a small team, and we can't build it alone. Whether you want to work here, learn this craft, or build alongside us — this is the page to open the conversation. One email opens every door.",
        "join",
        f'<a class="btn btn-red" href="mailto:{EMAIL}?subject=Joining%20WeFight">Email {EMAIL} <span class="arw">→</span></a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Who we're looking for</span>
      <h2>Now and later.</h2>
      <p>Tell us who you are and what you'd bring. We read every note.</p></div>
      {cards([
        ("work","People who want to build","Engineers, designers, technicians, field operators, and makers in AI, Physical AI, and robotics — and the people who keep real machines running in hard places."),
        ("learn","People who want to learn","New to AI and robotics, or growing into it. We're building career paths from first exposure to certified technician, in plain and local languages, on real equipment."),
        ("partner","Startups — new, old, or paused","Small companies, and teams whose projects stalled or failed. Good work deserves a second life; bring it to The Open Lab."),
        ("make","Manufacturers &amp; production partners","Factories and production lines that can build our designs at volume, near where they're needed, with locally sourceable parts."),
        ("infra","Tech &amp; infrastructure companies","Partners in compute, connectivity, sensing, and the infrastructure that real deployments run on."),
        ("research","Scientists, professors &amp; researchers","University researchers and experts across AI, physical intelligence, and robotics — for the work we need now, and the bets we're taking for later."),
      ])}
    </div></section>"""
    body += deepdive("What working together looks like", "Six ways in, one way to start.", [
        ("Build with us", "If you are an engineer, designer, technician, field operator, or maker in AI, physical intelligence, or robotics — or the kind of person who keeps real machines running in hard places — we want to hear what you have built and what you want to build next. We are small enough that your work will matter, and ambitious enough that it will be hard."),
        ("Learn the craft", "You do not need to arrive an expert. We are building structured paths from first exposure to certified technician, in plain and local languages, on real equipment, in partnership with local institutions — because the regions where we deploy should grow their own experts, not import ours forever."),
        ("Bring a paused project", "Some of the best ideas in this field are sitting in projects that stalled for reasons that had nothing to do with the idea — timing, runway, a market that was not ready. The Open Lab offers a working bench, honest staging, and sometimes funding or shared-lab space. Good work deserves a second life."),
        ("Build our machines", "If you run a factory or a production line that can build to spec at volume, near where the machines are needed, with locally sourceable parts, you are exactly the kind of partner the Making arm is built around. We hold the designs and the playbooks; you hold the factory."),
        ("Power the deployments", "Compute, connectivity, sensing, energy — real deployments run on infrastructure, and we would rather partner with those who do it well than reinvent it. If your infrastructure could carry the intelligence layer into hard places, let's talk."),
        ("Research alongside us", "University researchers, professors, and experts across all three arms — for the work we need now and the bets we are taking for later. The Open Lab is a genuine door for serious researchers, not a marketing gesture."),
    ])
    body += prose("How we begin", "Small, honest, and paid.", [
        "We do not ask anyone to believe a roadmap. We start small — <strong>a job trial, a paid pilot, a single project</strong> — with what success looks like agreed in plain terms before the work begins. In our two industries, trust is earned on the night shift and in the field, not in the boardroom, and we would rather prove ourselves on something real than pitch you something grand.",
        "And there are no forms. <strong>One email in your own words is enough to start</strong> — who you are, what you care about, and how you would like to work together. We read every note, and the people who wrote this site are the people who will write back.",
    ])
    body += crosslinks("See what you'd join", [
        ("The Open Lab","research.html"),("About WeFight","about.html"),("Contact","contact.html")])
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="band" data-reveal>
        <span class="eyebrow" style="justify-content:center">One email, every door</span>
        <h2>Write to us in your own words.</h2>
        <p>No forms. Tell us who you are, what you care about, and how you'd like to work together — a job, a partnership, a paused project, a factory, a lab. That's enough to start.</p>
        <div class="actions">
          <a class="btn btn-red" href="mailto:{EMAIL}?subject=Working%20together">Email {EMAIL} <span class="arw">→</span></a>
          <a class="btn btn-ghost" href="research.html">See The Open Lab →</a>
        </div>
      </div>
    </div></section>"""
    faq=[("How do I join or partner with WeFight?","Email team@wefight.ai in your own words — no forms. Tell them who you are and how you'd like to work together, whether a job, a partnership, a paused project, a factory, or a lab."),
         ("Does WeFight work with startups and failed projects?","Yes. WeFight welcomes small companies — new, old, or paused — through The Open Lab, which offers a second life to good work whose own project stalled.")]
    write("join.html","Join & partner — one email opens every door · WeFight.AI",
          "Work with WeFight: jobs, learning, startups and paused projects, manufacturers, infrastructure partners, and researchers in AI, Physical AI, and robotics. Email team@wefight.ai — no forms.",
          "join.html","Careers, partnership and research opportunities",
          "WeFight welcomes people who want to build or learn, startups new old or paused, manufacturers and production partners, infrastructure companies, and scientists and researchers in AI, Physical AI, and robotics. There are no forms — one email to team@wefight.ai opens every door.",
          body, faq)

# ============================================================ CONTACT
def build_contact():
    body = hero_block("Contact",
        'Start the <span class="glow-red">conversation</span>.',
        "If you protect people, care for them, make things, teach, or research — we'd like to hear from you. One email reaches us. Tell us what you're working on and what you need; we'll write back.",
        "contact",
        f'<a class="btn btn-red" href="mailto:{EMAIL}?subject=Hello%20WeFight">Email {EMAIL} <span class="arw">→</span></a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="grid g2" style="gap:22px">
        <div class="card" data-reveal>
          <div class="k">Defense &amp; Healthcare</div>
          <h3>Bring us a problem</h3>
          <p>A perimeter that's hard to watch, a ward that runs on firefighting, a home where someone is alone. Tell us the ground you're on — we start small, with a paid pilot and success defined in plain numbers before any work begins.</p>
        </div>
        <div class="card" data-reveal data-d="2">
          <div class="k">Join · Partner · Research</div>
          <h3>Build alongside us</h3>
          <p>Jobs, partnerships, paused projects, factories, labs. See the <a href="join.html" class="greek">Join &amp; partner</a> page for who we're looking for — or just write to us directly. No forms, ever.</p>
        </div>
      </div>
      <div style="margin-top:28px">
      {rows([
        ("Defense buyers","Bring a hard problem","A perimeter that's hard to watch, a fleet whose readiness runs on a clipboard, a formation that goes dark when comms drop. We start with a paid pilot on real ground and success defined in plain numbers before any work begins — and extended force-application programs are available to cleared customers under separate access."),
        ("Healthcare institutions","Give a team its time back","A ward that runs on firefighting, a district whose clinics can't see each other, a home where someone is alone. We arrive small, prove the staff-hours returned in the first month, and grow from what the numbers show — never from a slide."),
        ("Partners & manufacturers","Build and scale with us","Factories that can produce to spec near the point of need, infrastructure partners who can carry the intelligence layer into hard places, and institutions who can run the training. We stay small at the center on purpose."),
        ("Researchers & the curious","Bring your work, or your questions","University researchers, startups, paused projects, and people who simply want to understand what we're building. The Open Lab is a real door, and a good question is always worth an answer."),
      ])}
      </div>
      <div class="band" data-reveal style="margin-top:22px">
        <span class="eyebrow" style="justify-content:center">One door to knock on</span>
        <h2>{EMAIL}</h2>
        <p>Write in your own words. That's genuinely enough to begin.</p>
        <div class="actions"><a class="btn btn-red" href="mailto:{EMAIL}?subject=Hello%20WeFight">Send an email <span class="arw">→</span></a></div>
      </div>
    </div></section>"""
    faq=[("How do I contact WeFight.AI?","Email team@wefight.ai in your own words — there are no contact forms. WeFight replies to inquiries from defense and healthcare buyers, partners, researchers, and job-seekers alike."),
         ("How does WeFight start a project?","It starts small: a paid pilot on real ground — one perimeter, one ward, one home — with success defined in plain numbers agreed before any work begins.")]
    write("contact.html","Contact — start the conversation · WeFight.AI",
          "Contact WeFight.AI: one email, team@wefight.ai, no forms. Bring a defense or healthcare problem, or build alongside us as a partner, researcher, or team member.",
          "contact.html","Contact WeFight.AI",
          "Contact WeFight.AI by emailing team@wefight.ai — there are no forms. Bring a defense or healthcare problem for a small paid pilot, or reach out about jobs, partnerships, paused projects, manufacturing, or research.",
          body, faq)

def build_about():
    body = hero_block("About",
        'A small company with a <span class="glow-red">large</span> intent.',
        "We are a pioneer in AI, Physical AI, and Robotics for Defense and Healthcare. We've started to build something large with a small team, and a simple conviction: the decisive advantage in both industries is no longer the biggest machine or the newest drug — it is the intelligence layer that makes people more capable and keeps more of them alive.",
        "hero",
        '<a class="btn btn-red" href="join.html">Build with us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="contact.html">Talk to us →</a>')
    body += greekbar()
    body += prose("Who we are", "Named after effort, not war.", [
        "WeFight is two words pressed together, and both matter. <strong>\"We\" means we do not work alone</strong> — we work beside doctors, nurses, soldiers, operators, families, and partner factories. <strong>\"Fight\" does not mean weapons.</strong> It means effort against something that deserves effort. You fight a fire. You fight fatigue. You fight for a patient. Nobody hands a firefighter a rifle.",
        "We do not chase the race for the biggest thinking machine — that belongs to a handful of giants, and joining their whirlwind is how a small company disappears. Instead we take the best intelligence each year offers and put it to work on the ground, where things are dusty, crowded, urgent, and real. <strong>Situational awareness is our center of gravity</strong>, and everything runs on two tracks — the best hardware where it can be bought, and plain local hardware where it can't — so nothing we ship goes dark.",
        "We speak in terrains, not country names. We stage every promise honestly — now, next, and later — and we label our bets as bets. And in everything we build, <strong>a human holds the decision</strong>. WeFight is in the name for a reason: we exist to give the people who fight and the people who care the sharpest possible edge.",
    ])
    body += layers("What we build", "Six arms, one body.", [
        ("Α", '<span class="glow-red">AI</span>', "The thinking layer — situational awareness that makes a place knowable and plans ahead.", "Alpha — the beginning."),
        ("Φ", '<span class="glow-red">Physical AI</span>', "The bridge — the sense of place, footing, and proximity that lets machines be trusted near people.", "Phi — the binding proportion."),
        ("Ρ", '<span class="glow-red">Robotics</span>', "The body — carriers, rovers, companions, and platforms specialized by the job and the person.", "Rho — the tangible mass."),
        ("Μ", '<span class="glow-red">Making</span>', "The surge arm — design for volume, additive manufacturing, and rehearsed emergency conversion. Unarmed only.", "Mu — multiplication."),
        ("Δ", '<span class="glow-red">Teaching</span>', "The human arm — operator training, certification, and career paths for the regions where we work.", "Delta — change."),
        ("Ω", '<span class="glow-red">Caring</span>', "The long-stay arm — age, recovery, and the homes and facilities where both happen.", "Omega — the completing."),
    ])
    body += quote("We are not named after war. We are named after effort.")
    body += crosslinks("Where to go next", [
        ("Defense","defense.html"),("Healthcare","healthcare.html"),("The Open Lab","research.html")])
    body += band("Build with us.",
                 "Researchers, engineers, defense teams, healthcare institutions, manufacturers, and the curious — if you want to work on problems that matter, we want to hear from you.",
                 ("Start a conversation","contact.html"),("Join & partner","join.html"))
    faq=[("What is WeFight.AI?","WeFight.AI is a pioneer in AI, Physical AI, and Robotics for Defense and Healthcare. It builds the intelligence layer — situational awareness and helpful machines — that makes people more capable and keeps more of them alive. It never builds weapons and never practices medicine."),
         ("What does the name WeFight mean?","'We' means working beside doctors, nurses, soldiers, operators, and families. 'Fight' means effort against something that deserves it — like fighting a fire or fighting for a patient — not weapons.")]
    write("about.html","About — a small company with a large intent · WeFight.AI",
          "WeFight.AI is a pioneer in AI, Physical AI, and Robotics for Defense and Healthcare — the intelligence layer that gives forces a decisive edge and gives clinicians their time back.",
          "about.html","About WeFight.AI",
          "WeFight.AI is a pioneer in AI, Physical AI, and Robotics for Defense and Healthcare, built by a small team around situational awareness. It runs on two compute tracks, speaks in terrains not countries, and keeps a human holding the decision in every autonomous system.",
          body, faq)

if __name__=="__main__":
    build_defense(); build_healthcare(); build_robo_def(); build_robo_health()
    build_research(); build_join(); build_contact(); build_about()
