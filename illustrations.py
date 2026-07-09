#!/usr/bin/env python3
from scaffold import head, nav, footer, greekbar, EMAIL
from illustrations import ILLOS
from build1 import hero_block, band, cards, rows, write, specs, scaleclasses, feature, splitdoors, quote, prose, deepdive, crosslinks

# ============================================================ CEPHAI (octopus)
def build_cephai():
    body = hero_block("Flagship platform · Ξ",
        'CEPHAI — one <span class="glow-red">architecture</span>, many bodies.',
        "Cephalopod-Evolved Platform for Hybrid Autonomous Intelligence. Drawn from 300 million years of octopus evolution: distributed intelligence, no rigid skeleton, a body that reconfigures for the mission in front of it. The same architecture becomes a manipulator, a sensor tower, or a carrier — across both Defense and Healthcare.",
        "cephai",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="research.html">The research →</a>')
    body += greekbar()
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Why the octopus</span>
      <h2>Every advantage traces to biology.</h2>
      <p>Evolution spent 300 million years solving problems we are only now learning to build. We borrow the answers, not the animal.</p></div>
      {cards([
        ("Distributed mind","The arms think too","Two-thirds of an octopus's neurons live in its arms. Our architecture pushes intelligence to every subsystem — if the central processor is lost, the limbs keep working."),
        ("Adaptive signature","Match, don't hide","An octopus changes color and texture in a heartbeat. Our platforms adapt their thermal, acoustic, and electromagnetic signatures to their surroundings — quiet, without dedicated stealth hardware."),
        ("No rigid skeleton","Reconfigure, don't rebuild","An octopus fits through any gap larger than its beak. Our modular bodies physically reconfigure — the same platform becomes a manipulator, a scanner, or a load-carrier."),
        ("Self-repair","Route around damage","An octopus regrows an arm. Our platforms patch a failed circuit, reroute around a lost component, and keep their footing through damage that would strand a rigid machine."),
        ("Fine sensing","Taste the air","Every sucker on an octopus arm tastes and smells. CEPHAI sensing detects chemical, biological, and radiological traces far below human perception — and hands the reading to a person."),
        ("Ink defense","Leave nothing behind","An octopus clouds the water and vanishes. A captured platform erases its own memory and keys — the machine may be lost, but the knowledge inside it is not. It clears a memory, not a room."),
      ])}
    </div></section>"""
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">Scale classes</span>
      <h2>Six sizes. One architecture.</h2>
      <p>From dust to a walking frame — the same intelligence, the same parts family, the same training. Choose the body the mission needs.</p></div>
      {scaleclasses([
        ("PICO","Dust-scale sensors, deploy-and-forget. Environmental and signature watch at the edge of what can be measured."),
        ("NANO","Insect-scale scouts for spaces no other sensor fits — air sampling, acoustic watch, the quiet corners."),
        ("MICRO","Hand-carried reconnaissance for tunnel mapping and building clearance. Cheap enough to be expendable intelligence."),
        ("MESO","Dog-scale crawlers — the workhorse. Logistics through hard ground, specimen and supply transport, patient inspection."),
        ("MACRO","Vehicle-scale platforms. Mobile sensing labs, sealed sample handling, and containerized capability that deploys in hours."),
        ("EXO","The largest class — crewed heavy-logistics walkers for construction and carry in places people should not linger."),
      ])}
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">How CEPHAI works</span><h2>Built to run anywhere, own nothing it can't.</h2></div>
      {specs([
        ("AI core","Foundation-grade reasoning compressed onto mature-node chips — the same silicon found in cars and appliances. No advanced-foundry dependency, no cloud, globally available and hard to sanction."),
        ("Sealed handling","Hyper-sealed sample work with single-use cassettes: zero cross-contamination and no human contact with hazardous material. The containment never opens."),
        ("Air-gapped","Disconnected by default. An optional mesh uplink only when secure comms exist. Nothing leaves the unit unless a person authorizes it."),
        ("Field form","Helicopter- or truck-portable, rated across harsh cold, heat, dust, and altitude. Deploys in hours; a known agent identified in about ninety minutes."),
      ])}
    </div></section>"""
    body += splitdoors(
        ("Defense uses","CEPHAI in Defense","Sealed CBRN sensing, tunnel and structure reconnaissance, and reconfigurable carriers that read hazards a person should never walk toward.","defense.html","defense"),
        ("Healthcare uses","CEPHAI in Healthcare","Sealed specimen handling, gentle soft-manipulation for work near bodies, and logistics crawlers that move samples and supplies through busy facilities.","healthcare.html","healthcare"))
    body += band("Reconfigure the machine to the mission.",
                 "CEPHAI is how we build across both industries from one architecture. Tell us the mission and we'll tell you the body.")
    faq=[("What is CEPHAI?","CEPHAI is WeFight's flagship robotics architecture, inspired by the octopus: distributed intelligence, a reconfigurable body with no rigid skeleton, and adaptive sensing. It comes in six scale classes from dust-sized sensors to large walkers, serving both Defense and Healthcare."),
         ("Does CEPHAI need advanced chips or the cloud?","No. Its AI runs on mature-node chips found in everyday devices — globally available and hard to sanction — and it operates air-gapped by default, so nothing leaves the unit unless a person authorizes it."),
         ("Is CEPHAI a weapon?","No. CEPHAI senses, handles, carries, and reconfigures. It never carries or triggers a payload; a human holds every decision.")]
    write("cephai.html","CEPHAI — the octopus-evolved robotics architecture · WeFight.AI",
          "CEPHAI is WeFight's flagship robotics platform, inspired by the octopus: distributed intelligence, a reconfigurable body, adaptive sensing, six scale classes, for Defense and Healthcare.",
          "cephai.html","CEPHAI octopus-inspired robotics platform",
          "CEPHAI is WeFight's octopus-inspired flagship robotics architecture: distributed intelligence, a reconfigurable skeleton-free body, adaptive signatures, self-repair, fine chemical sensing, and self-erasure. It comes in six scale classes and serves both Defense and Healthcare, running on mature-node chips without cloud dependency.",
          body, faq)

# ============================================================ AEON (Baymax-inspired healthcare)
def build_aeon():
    body = hero_block("Flagship platform · Ω",
        'AEON — the gentle presence that never <span class="glow-green">leaves</span>.',
        "A companion built on one idea, honestly: keep the soul of the soft, patient guardian — and refuse the dishonest all-in-one humanoid. AEON is one consistent presence — a calm voice, a watchful manner, a familiar character — delivered through whatever simple body each setting needs. It keeps company and keeps watch. It never pretends to be human, never practices medicine, and never holds the decision.",
        "aeon",
        '<a class="btn btn-green" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="healthcare.html">Healthcare →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">One soul, many bodies</span>
      <h2>Versioned by the person it serves.</h2>
      <p>Not one machine straining to suit everyone — one character, dressed for each world it enters.</p></div>
      {cards([
        ("Home","For the family","Keeps the household's schedules and reminders, notices when someone is unwell or has fallen, connects instantly to a distant relative or a nurse. The friendly face of a small family of watchful devices."),
        ("Elder","For the elderly","Familiar voice, kept schedules, a fall noticed at once, a human reached in seconds, and company through the long quiet evenings — always under the elder's own control of what the family sees."),
        ("Child","For children","Patient and playful through a hard recovery: encourages the exercises, explains the frightening things gently, keeps the lonely hospital hours company, and calls a grown-up the moment one is needed."),
        ("Recovery","For patients","A steady presence beside the bed that keeps the schedule, encourages the small daily effort recovery is made of, notices a change, and flags it to the clinical team."),
        ("Field","For the soldier","The same calm voice in rugged clothing: answers plain questions, keeps procedures straight, translates when no interpreter is near, and steadies a person when everything else is loud. Offline, no link to jam."),
        ("Watch","For workplaces","Fatigue and safety watchfulness, wellness check-ins, and schedules kept for people in demanding roles — a quiet presence that looks out for the shift."),
      ],"g3")}
    </div></section>"""
    body += quote("Three promises, unbroken: never human, never medicine, never the one who decides.", "green")
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">How AEON is built</span><h2>Simple bodies, one shared core.</h2></div>
      {specs([
        ("Shared character","One voice, one manner, one set of safety rules across every version. We build the presence once and dress it for each setting; partners build the bodies cheaply and locally."),
        ("Runs at the edge","Everything runs on the device by default — no link to jam, no data leaving the home. The elder decides what the family sees; the room's privacy is engineered, not promised."),
        ("Two compute tracks","An advanced version for settings that can feed it, and a resilient version on plain local hardware for the home with weak power and weaker connection. Slower perhaps — never dark."),
        ("Measured by time returned","AEON is judged by how much human time it hands back to actual care — not by how much attention it captures. Dignity before cleverness, every time."),
      ])}
    </div></section>"""
    body += deepdive("Inside each version", "One soul, tuned to each life it enters.", [
        ("For the home and family", "A warm, plain presence in a household: it keeps the family's schedules and reminders, notices when someone is unwell or has fallen, connects instantly to a distant relative or a nurse, and keeps a gentle eye on everyone under the roof. It is the friendly face of the single-purpose home devices — the watching, calling, keeping, and guiding — gathered behind one kind, consistent character, so a family relates to one presence instead of a shelf of gadgets."),
        ("For the elderly", "For an older person living alone, AEON is the difference between isolation and a watched-over life: familiar voice, kept schedules, a fall noticed at once, a human reached in seconds, and company through the long quiet evenings — always under the elder's own control of what the family sees. It keeps company and keeps watch; it never takes over a life it is only there to steady."),
        ("For children", "For a child in a long recovery, fear and boredom are half the battle. This version is patient and playful: it encourages the exercises, explains the frightening things gently and honestly at a child's level, keeps the lonely hospital hours company, and quietly watches for the trouble a child cannot name — telling a nurse or parent the moment something needs a grown-up."),
        ("For the recovering", "Beside a hospital bed or in a recovery center: a steady presence that keeps the schedule, encourages the walk and the breath and the small daily effort recovery is made of, notices a change and flags it to the clinical team, and eases the loneliness that slows every healing. It carries the family window, bringing a far-away relative to the bedside each evening."),
        ("For the field", "The same gentle idea in rugged clothing: for a soldier, a calm offline voice that answers plain questions, keeps procedures straight, translates when no interpreter is near, and steadies a person when everything is loud; for a civilian caught in a disaster, a temporary guide to the safe route and the way to reach help. It runs entirely on the device, needs no connection, and points at one thing — getting a frightened person to safety."),
    ], accent="green")
    body += prose("Why one idea, many honest versions", "The soul of the guardian, without the lie of the humanoid.", [
        "There is a much-loved image of a soft, patient robot that watches over people and asks, simply, whether you are all right. Most attempts to build it fail the same way: they try to make one all-in-one humanoid that does everything, and end up with something expensive, fragile, uncanny, and dishonest about what it can really do. <strong>AEON keeps the soul of that idea and rebuilds it honestly.</strong>",
        "Not one humanoid pretending to be a nurse, a friend, and a guardian at once — but <strong>one gentle, consistent presence delivered through whatever simple body each setting needs</strong>. A family relates to a character, not a catalog of devices, and that character carries across settings even as the body changes to fit each one. We build the soul once and dress it for each world; partners build the bodies cheaply and locally.",
        "Every version, in every setting, keeps three promises that never relax: <strong>never human, never medicine, never the one who decides.</strong> The gentleness is real; the honesty about its limits is exactly what makes it trustworthy near the vulnerable. AEON is a presence for the hours when the people who love and care for someone cannot be there — so no child, no patient, no elder, and no frightened person in a hard place faces the worst moments entirely alone.",
    ], accent="green")
    body += crosslinks("Related", [
        ("Robots for Healthcare","robotics-healthcare.html"),("Healthcare","healthcare.html"),("Company · research","research-company.html")], accent="green")
    body += band("A presence for the hours no one can be there.",
                 "AEON is our most human-facing work, and the one we hold to the strictest honesty. Tell us who needs watching over.",
                 ("Talk to us","contact.html"),("Robots for Healthcare","robotics-healthcare.html"))
    faq=[("What is AEON?","AEON is WeFight's flagship healthcare companion — one gentle, consistent presence delivered through simple bodies suited to each setting: home, elderly, children, recovery, the field, and the workplace. It keeps company and keeps watch, and never practices medicine or pretends to be human."),
         ("Does AEON replace nurses or family?","No. AEON is a watchful presence for the hours when carers and family cannot be there. It returns human time to actual care and always hands the real decision to a person."),
         ("How does AEON protect privacy?","It runs on the device by default, so data stays in the home, and the person decides what their family can see. Privacy is engineered in, not merely promised.")]
    write("aeon.html","AEON — the gentle healthcare companion · WeFight.AI",
          "AEON is WeFight's flagship healthcare companion: one calm, watchful presence versioned for home, elderly, children, recovery, field, and workplace. Never human, never medicine, never the decider.",
          "aeon.html","AEON healthcare companion robot",
          "AEON is WeFight's Baymax-inspired flagship healthcare companion: one consistent gentle presence delivered through simple bodies for home, elderly, children, recovery, soldiers, and workplaces. It keeps company and keeps watch, runs at the edge for privacy, and keeps three promises — never human, never medicine, never the one who decides.",
          body, faq)

# ============================================================ VEKTR (mesh)
def build_vektr():
    body = hero_block("Flagship platform · Λ",
        'VEKTR — the network with no <span class="glow-red">center</span> to attack.',
        "Vectorized Edge-Kinetic Tactical Robotics. A self-healing communication fabric for denied places. Destroy one tower, one uplink, one node in an ordinary network and whole formations go blind. VEKTR has no hub: every node routes, so losing half the nodes loses zero capability. The network is the mesh.",
        "vektr",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="robotics-defense.html">Robots for Defense →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">The problem VEKTR solves</span>
      <h2>The adversary targets the center. So we removed it.</h2></div>
      <div class="grid g2">
        <div class="card" data-reveal><div class="k red">Without VEKTR</div><h3>One node lost, everyone blind</h3><p>Traditional hub-and-spoke networks have single points of failure. Take out a tower, an uplink, or a command node and entire formations go deaf and dark — and the adversary knows to strike communications first.</p></div>
        <div class="card" data-reveal data-d="2"><div class="k red">With VEKTR</div><h3>No center, no hub, no target</h3><p>Every vehicle, sensing craft, and relay is a mesh point. Destroy any node and traffic reroutes in milliseconds through the rest. There is no hub to destroy, because the network is the mesh.</p></div>
      </div>
    </div></section>"""
    body += f"""<section class="sec-sm"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">How VEKTR works</span><h2>Decentralized, healing, ahead of the attack.</h2></div>
      {specs([
        ("Fully decentralized","No master node, no central controller. Every device routes, relays, and decides locally. Destroy any node and the mesh heals around the gap."),
        ("Zero-trust","Every packet authenticated; a compromised node isolated automatically; multi-path routing so no single path can be quietly listened to."),
        ("Frequency cycling","RF, millimeter-wave, and optical links cycled faster than jamming can track. If one band is denied, the mesh shifts to another in milliseconds — bolted onto ordinary radios."),
        ("Predictive resilience","The mesh anticipates which nodes will be targeted next and pre-positions alternatives before they are lost — staying ahead of the adversary's tempo."),
      ])}
    </div></section>"""
    body += quote("Lose half the nodes. Lose zero capability.", "red")
    body += deepdive("How the mesh survives", "Four properties that make VEKTR uncrushable.", [
        ("Fully decentralized", "There is no master node and no central controller. Every vehicle, sensing craft, and relay is an equal mesh point that routes, relays, and decides locally. Destroy any node — or many nodes — and the mesh heals around the gap, because no node was ever essential. The adversary's instinct to strike the command center finds no command center to strike."),
        ("Zero-trust by default", "Every packet is authenticated, so a spoofed message is rejected, not obeyed. A node that behaves as if compromised is isolated automatically before it can poison the network. And multi-path routing means no single path can be quietly listened to — the traffic is always spread across routes the adversary cannot fully see."),
        ("Cognitive frequency cycling", "RF, millimeter-wave, and optical links are cycled faster than jamming can track. When one band is denied, the mesh shifts to another in milliseconds — and because this rides on ordinary radios rather than exotic hardware, it can be fielded on equipment a force already owns rather than bought new at great cost."),
        ("Predictive resilience", "The mesh does not merely react to losses — it anticipates them. It models which nodes are most likely to be targeted or to fail, and pre-positions alternative routes and relays before they are needed, so the network stays a step ahead of the adversary's tempo instead of scrambling behind it."),
    ])
    body += prose("Why this matters", "Communications are the first casualty.", [
        "In every real conflict, the first thing an adversary attacks is the ability to communicate — the towers, the uplinks, the command nodes. <strong>A force that goes deaf and blind in the opening minutes has already lost the initiative</strong>, no matter how capable its platforms. Traditional hub-and-spoke networks are built with exactly the single points of failure an adversary is trained to find.",
        "VEKTR removes the target. When there is no hub, there is nothing whose destruction blinds the force — every node lost is simply routed around. <strong>A ground sensor still reaches an air commander in seconds through whatever path remains.</strong> This is what lets every other WeFight system — the awareness spine, the sensing swarms, the field platforms — keep working when the infrastructure between them is gone.",
        "VEKTR is coordination and communication, never attack. It is the connective tissue that ties the five domains into one picture and keeps that picture alive on the worst day. <strong>Lose half the nodes; lose zero capability.</strong>",
    ])
    body += crosslinks("Related", [
        ("Defense","defense.html"),("Robots for Defense","robotics-defense.html"),("Together · research","research-together.html")])
    body += band("Give your formation a network that cannot be decapitated.",
                 "VEKTR is coordination and communication only — never attack. Tell us the environment you need to stay connected in.")
    faq=[("What is VEKTR?","VEKTR is WeFight's self-healing mesh communication platform for denied environments. Every node routes data, so there is no hub to destroy; losing nodes reroutes traffic in milliseconds with no loss of capability."),
         ("Is VEKTR offensive?","No. VEKTR is communication and coordination only — it keeps a formation connected and resilient. It carries no payload and conducts no attack.")]
    write("vektr.html","VEKTR — self-healing mesh for denied environments · WeFight.AI",
          "VEKTR is WeFight's self-healing communication mesh: no central hub, every node routes, frequency cycling beats jamming, and predictive resilience stays ahead of the attack. Coordination only.",
          "vektr.html","VEKTR self-healing tactical mesh network",
          "VEKTR is WeFight's self-healing mesh communication fabric for denied environments. It is fully decentralized with no hub to attack, uses zero-trust authentication and cognitive frequency cycling to defeat jamming, and predictively pre-positions nodes. It keeps formations connected and is coordination only, never attack.",
          body, faq)

# ============================================================ AI — DEFENSE
def build_ai_def():
    body = hero_block("Α · Alpha for Defense",
        'Awareness that <span class="glow-red">sees</span> the whole field.',
        "The thinking layer, pointed at protection. It fuses whatever sensors a site already owns — old cameras included — into one live picture that answers what is happening, what is about to happen, what matters most, and who should act. Detection, awareness, and planning only; a human always decides.",
        "ai_def",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="defense.html">Defense →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">What we deploy now</span><h2>One picture of a protected place.</h2></div>
      {cards([
        ("Ο","The awareness spine","Whatever sensors a site owns, fused into one live picture with plain-language priorities — perimeter, sky, road, coast. Detection and awareness only."),
        ("retrofit","Legacy made intelligent","Old field cameras and monitors upgraded with small local computers that classify on the spot — person, vehicle, animal, craft — without sending video anywhere. Often our first sale."),
        ("upkeep","Upkeep before breakdown","Vehicles and equipment read from their own signals. The system learns each machine's normal and flags drift before failure — readiness becomes a schedule, not a hope."),
        ("spectrum","Spectrum awareness","Passive listening for what does not belong near a perimeter. Detection and alerting only — never jamming, never electronic attack."),
        ("plan","Planning, short and long","Given traffic, weather, equipment ages, and staffing, what a site will need next quarter and in five years — an infrastructure plan instead of an annual scramble."),
        ("edge","Sovereign at the edge","Everything runs on small computers at the site. The picture survives a dropped network, and data never has to leave the ground it was born on."),
      ])}
    </div></section>"""
    body += prose("The protective picture", "One field, one picture, one plain brief.", [
        "A protected place produces more signals than any team can read: camera feeds, radar tracks, gate logs, vehicle telemetry, supply records, weather, radio noise. Today most of it is watched by tired eyes or not watched at all. <strong>The oldest failure in protection is that the information existed, and nobody saw it in time.</strong> Alpha's defense work exists to close exactly that gap.",
        "The system takes whatever sensors a site already owns — old cameras included — adds affordable ones where gaps exist, and fuses everything into a single live picture. It answers four questions at any moment: what is happening, what is about to happen, what matters most, and who should act. <strong>Detection and awareness only; a human always decides.</strong>",
        "Everything runs at the edge, because protected places distrust clouds for good reasons: connections drop, and data that leaves a site can be lost. The advanced track uses the best available edge processors; the resilient track runs compressed models on plain hardware. The picture survives the bad day — which is the only day that matters.",
    ])
    body += deepdive("In practice", "What the awareness spine does at a protected site.", [
        ("It starts with what you own", "The first move is never rip-and-replace. Alpha takes the cameras, radar, gate logs, and vehicle telemetry a site already runs — however old or mismatched — and fuses them into one coherent picture. The cheapest, fastest value is hidden in equipment already paid for, and the legacy-retrofit is often our first sale precisely because it proves itself on hardware the buyer already owns."),
        ("It sorts the flood into a brief", "A protected place produces more signals than any watch can read. Alpha turns that flood into a short, ranked, human-readable brief — this matters now, this is about to matter, this can wait — so a control room stops drowning and a small team can genuinely know a large area without burning out."),
        ("It predicts failure before it strands anyone", "Vehicles and equipment report their health through their own signals. Alpha learns each machine's normal and flags drift before failure, turning readiness from a clipboard exercise and a hope into a schedule: service this one this week, order that part now, this fleet is good for the season."),
        ("It plans the site's future", "Given a site's traffic, weather, equipment ages, and staffing, Alpha projects what it will need next quarter and in five years — sensors, spares, power, bandwidth, trained people. A commander gets an infrastructure plan instead of an annual scramble."),
    ])
    body += crosslinks("Related", [("AI · the thinking layer","ai.html"),("Defense","defense.html"),("Sight · research","research-sight.html")])
    body += band("See the whole field, on the bad day too.",
                 "We've started placing awareness spines at real protected sites. Tell us what you protect.")
    faq=[("How does WeFight's AI help defense?","It fuses a site's existing sensors into one plain-language picture that flags what matters and plans ahead, running locally so it works without a network. It is detection, awareness, and planning only — a human always decides."),
         ("Does WeFight's defense AI conduct electronic attack?","No. It listens passively for what does not belong and alerts people. It never jams, spoofs, or attacks.")]
    write("ai-defense.html","AI for Defense — situational awareness · WeFight.AI",
          "WeFight's AI for Defense fuses existing sensors into one live picture — awareness spine, legacy retrofit, predictive upkeep, spectrum awareness, and planning. Detection only; a human decides.",
          "ai-defense.html","Situational awareness AI for defense",
          "WeFight's AI for Defense, named Alpha, builds one live picture of a protected place from existing sensors: an awareness spine, legacy-camera retrofits, predictive upkeep, passive spectrum awareness, and short and long planning. It runs at the edge, is detection and awareness only, and never conducts electronic attack.",
          body, faq)

# ============================================================ AI — HEALTHCARE
def build_ai_health():
    body = hero_block("Α · Alpha for Healthcare",
        'A facility that finally <span class="glow-green">knows itself</span>.',
        "The thinking layer, tuned to care. Beds, queues, supplies, staffing pressure, equipment health, and patient flow fused into one live picture with plain priorities. The ward sister sees this hour; the director sees every facility on one page. It measures and flags; a clinician concludes.",
        "ai_health",
        '<a class="btn btn-green" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="healthcare.html">Healthcare →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">What we deploy now</span><h2>The whole facility, on one honest page.</h2></div>
      {cards([
        ("Ο","Facility awareness","Beds, queues, supplies, staffing pressure, and equipment health in one live picture. Run the day on a clear view instead of memory and firefighting."),
        ("equip","Equipment health","Monitors, pumps, imaging machines, cold-chain fridges — each learns its own normal and flags drift before failure. In thin-service terrains, that is the difference between a working clinic and a closed room."),
        ("supply","Supply intelligence","Stocks, expiries, and consumption watched continuously; reorders suggested before shortages; expired batches flagged before use. The pharmacy stops surprising you."),
        ("sort","Measurement sorting","Readings from stations and companions sorted by urgency so the clinician's queue starts with who most needs them. It says 'needs review', never 'has condition'."),
        ("district","District networks","Many small facilities linked into one supported network — one awareness picture, one supply plan, one roster of visiting specialists routed where the need is."),
        ("plan","Planning, short and long","What a facility will need next quarter and in five years — beds, machines, spares, power, people. Growth planned, not improvised."),
      ])}
    </div></section>"""
    body += prose("A facility that knows itself", "Run the day on a clear view, not on memory.", [
        "A busy facility does not know itself. Which beds are truly free, which queue is silently growing, which supplies will run out Thursday, which machine is drifting toward failure, which patient's readings changed an hour ago in a folder nobody has opened. <strong>The knowledge exists in fragments; nobody has the whole picture</strong>, so the day is run on memory and firefighting.",
        "Alpha's healthcare work fuses those fragments into one live picture with plain priorities. The ward sister sees what matters this hour; the administrator sees the week; the group director sees every facility on one page. In thin-service terrains, predicting a cold-chain fridge failure and pre-ordering the part is <strong>the difference between a working clinic and a closed room.</strong>",
        "It measures and flags; it never diagnoses. The words it uses are careful — <strong>'needs review', never 'has condition'</strong> — and a clinician always makes the medical judgment. Patient data stays local by default, processed at the facility, because health records are among the most sensitive data there is.",
    ], accent="green")
    body += deepdive("In practice", "What facility awareness does on a shift.", [
        ("It gives the day one honest page", "Instead of running a facility on memory and firefighting, Alpha fuses beds, queues, supplies, staffing pressure, and equipment health into one live picture with plain priorities. The ward sister sees what matters this hour; the administrator sees the week; the group director sees every facility at once — the same truth at every level."),
        ("It saves the machine before it dies", "Monitors, pumps, imaging machines, and cold-chain fridges each learn their own normal and flag drift before failure. In terrains where a broken machine waits months for a distant service visit, predicting the failure and pre-ordering the part is the difference between a working clinic and a closed room — and the first saved vaccine fridge pays for the system."),
        ("It sorts who needs the clinician first", "Readings gathered by stations and companions are sorted by urgency, so the clinician's queue begins with the person who most needs them. Alpha flags and sorts; it never diagnoses. The words are careful — 'needs review', never 'has condition' — and a clinician always makes the judgment."),
        ("It links many small clinics into one system", "A district's clinics share one awareness picture, one supply plan, one equipment-health board, and one roster of visiting specialists routed where the need is. This is how thin coverage becomes a working system without building new hospitals."),
    ], accent="green")
    body += crosslinks("Related", [("AI · the thinking layer","ai.html"),("Healthcare","healthcare.html"),("Sight · research","research-sight.html")], accent="green")
    body += band("Give the day a clear view.",
                 "We've started with facility awareness in real hospitals and clinic networks. Tell us where the day runs on firefighting.")
    faq=[("How does WeFight's AI help healthcare?","It fuses a facility's own signals — beds, queues, supplies, staffing, equipment health — into one plain picture with priorities, and plans ahead. It measures and flags but never diagnoses; a clinician concludes."),
         ("Does WeFight's healthcare AI diagnose patients?","No. It sorts and flags readings by urgency using careful language — 'needs review', never 'has condition' — and a clinician always makes the medical judgment.")]
    write("ai-healthcare.html","AI for Healthcare — facility awareness · WeFight.AI",
          "WeFight's AI for Healthcare fuses beds, queues, supplies, staffing, and equipment health into one live picture, links district networks, and plans ahead. It measures and flags; a clinician concludes.",
          "ai-healthcare.html","Facility awareness AI for healthcare",
          "WeFight's AI for Healthcare, named Alpha, gives a facility one live picture of itself: beds, queues, supplies, staffing, and equipment health, plus district networks and planning. It measures and flags readings by urgency but never diagnoses; a clinician always concludes.",
          body, faq)

# ============================================================ PHYSICAL AI — DEFENSE
def build_phys_def():
    body = hero_block("Φ · Phi for Defense",
        'Machines that keep their <span class="glow-red">footing</span> when the world turns hostile.',
        "The bridge, hardened for the field. Positioning jammed, ground broken, dust blinding the cameras, the network the first casualty — this is exactly where machines fail, and exactly where Physical AI earns its place. Navigation without satellites, terrain judgment, and coordination that survives losses.",
        "phys_def",
        '<a class="btn btn-red" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="defense.html">Defense →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">What we deploy now</span><h2>Sovereign, sure-footed, coordinated.</h2></div>
      {cards([
        ("Φ · place","Navigation without satellites","Reads terrain and landmarks like a scout — so a platform finds its way home when positioning is jammed, spoofed, or absent. Licensed as a module to other makers' vehicles, too."),
        ("Φ · footing","Terrain judgment","Not 'is there an obstacle' but 'will this ground hold' — mud from tarmac, scree from rock. This is what lets a carrier follow a team across country that traps ordinary machines."),
        ("Λ · together","Coordination that survives losses","Several sensing platforms sharing one map and dividing one area, re-dividing automatically when one drops out. No central brain to knock out. This is the VEKTR-linked heart of our swarm work."),
        ("Φ · sovereign","No link to hijack","Every node thinks on the hardware it carries, so a cut or spoofed link can't blind it or walk it into a trap. Resilience that depends on nothing switchable-off."),
        ("Φ · hazard","Hazard mapping","Rovers and craft that map the dangers people should not walk toward — unstable structures, contaminated stretches — and return with a picture instead of a casualty."),
        ("Φ · proven","Simulation before ground","Every behavior lives thousands of simulated bad days — wind, dust, jamming, crowding — before it earns a live role. Offered as a validation service to other makers."),
      ])}
    </div></section>"""
    body += prose("The field is where machines fail", "Sovereign, sure-footed, coordinated.", [
        "The physical world of protection is exactly where machines fail: positioning signals are jammed or absent, ground is broken, dust blinds cameras, and the network is the first casualty of any bad day. <strong>A machine that only works in clean conditions abandons its team precisely when it is needed.</strong> Phi's defense work exists so machines keep their footing when everything else turns hostile.",
        "The heart of it is navigation without satellites — reading terrain and landmarks the way a scout does — paired with terrain judgment that tells firm ground from loose, and coordination that survives losses. Several sensing platforms share one map and divide one area, <strong>re-dividing automatically when one drops out</strong>. There is no central brain to knock out.",
        "All of it is sovereign at the edge, so a cut or spoofed link cannot blind a platform or walk it into a trap. And all of it is proven in simulation against thousands of bad days before it earns a live role — validation we also sell to other makers.",
    ])
    body += deepdive("In practice", "What sovereignty and footing look like in the field.", [
        ("It navigates when the sky goes dark", "The moment positioning is jammed or spoofed, most machines are lost. A Phi-driven platform reads terrain, landmarks, and structure the way a scout does and finds its own way home — no satellite fix, no map handed to it. And because this ships as a module, it can make other makers' vehicles and aircraft sovereign too."),
        ("It knows what the ground will do", "Terrain judgment is the difference between a carrier that follows a team across country and one that bogs down in the first hundred meters. Phi tells firm rock from loose scree, mud from tarmac, a slope worth taking from one worth avoiding — reading not just whether there is an obstacle, but whether the ground will hold."),
        ("It coordinates without a brain to lose", "Several sensing platforms share one map and divide one area among themselves, re-dividing automatically when one drops out. There is no central controller to knock out; coverage survives the loss of any member. This is the field face of the VEKTR-linked swarm work."),
        ("It cannot be blinded from outside", "Every node thinks on the hardware it carries, so a cut link or a spoofed signal cannot blind it or walk it into a trap. Resilience that depends on something an adversary can switch off is not resilience — and every behavior is proven in thousands of simulated bad days before it earns a live role."),
    ])
    body += crosslinks("Related", [("Physical AI · the bridge","physical-ai.html"),("Defense","defense.html"),("Ground · research","research-ground.html")])
    body += band("Footing that holds when everything else fails.",
                 "We've started proving navigation-without-satellites and coordination in the field. Tell us the ground you operate on.")
    faq=[("How does a WeFight defense machine work when GPS is jammed?","Its Physical AI reads terrain and landmarks directly, like a scout, and thinks on the hardware it carries — so it keeps working and finds its way with no satellite signal and no network."),
         ("How do WeFight's sensing platforms coordinate?","They share one map and divide an area among themselves, re-dividing automatically when one is lost. There is no central brain to knock out, so coverage survives losses.")]
    write("physical-ai-defense.html","Physical AI for Defense — sure-footed and sovereign · WeFight.AI",
          "WeFight's Physical AI for Defense: navigation without satellites, terrain judgment, loss-surviving coordination, hazard mapping, and edge sovereignty. Footing that holds when the world turns hostile.",
          "physical-ai-defense.html","Physical AI for defense navigation and coordination",
          "WeFight's Physical AI for Defense, named Phi, gives machines navigation without satellites, terrain judgment, coordination that survives losses, hazard mapping, and edge sovereignty so cut or spoofed links cannot blind them. It is validated in simulation before the field.",
          body, faq)

# ============================================================ PHYSICAL AI — HEALTHCARE
def build_phys_health():
    body = hero_block("Φ · Phi for Healthcare",
        'Machines gentle enough to work beside the <span class="glow-green">fragile</span>.',
        "The bridge, tuned for care. A crowded ward is the hardest physical environment a machine faces — fragile people, beds and trolleys everywhere, no tolerance for a bump or a startle. The difference between a useful hospital robot and a banished one is not the robot; it's the judgment inside it.",
        "phys_health",
        '<a class="btn btn-green" href="contact.html">Talk to us <span class="arw">→</span></a>'
        '<a class="btn btn-ghost" href="healthcare.html">Healthcare →</a>')
    body += f"""<section class="sec"><div class="wrap">
      <div class="sec-head" data-reveal><span class="eyebrow">What we deploy now</span><h2>The judgment that earns a corridor pass.</h2></div>
      {cards([
        ("Φ · safe","Safe motion among people","Senses a person before a corner, slows near a wheelchair, yields to a stretcher, waits at a door, and stops the instant anything unexpected touches it. This is what earns a machine its place in a ward."),
        ("Φ · steady","Steady hands at a distance","Holds an examination probe at exactly the right pressure while a distant specialist guides the scan and a local nurse positions the patient. The clinician controls every moment; the arm only supplies steadiness and reach."),
        ("Φ · transfer","Gentle transfer","Senses weight shift and adjusts support in real time to lift and turn immobile patients — under the carer's command, with the carer's hands free to care."),
        ("Φ · soft","Soft manipulation","The sense of touch for machines that work near bodies: force limits, softness detection, grip that adapts to what it holds. The CEPHAI soft-manipulation family grows from this."),
        ("Φ · sovereign","Private by design","Thinks on the device, so telemetry stays where it was born. Watchfulness that protects without becoming surveillance that humiliates."),
        ("Φ · proven","Simulation before the ward","Every behavior rehearses thousands of simulated shifts — crowded corridors, sudden falls, spilled trolleys — before it meets a real ward. Offered as a validation service to other device makers."),
      ])}
    </div></section>"""
    body += prose("The corridor pass", "The robot isn't the hard part — the judgment is.", [
        "Care environments are the hardest physical environments machines face: crowded corridors, fragile people, beds and trolleys everywhere, and no tolerance at all for a machine that bumps, pins, or startles. <strong>The difference between a useful hospital robot and a banished one is not the robot — it is the judgment inside it.</strong>",
        "Phi's healthcare work is that judgment: safe motion that senses a person before a corner and stops instantly on contact; steady hands that hold a probe at the right pressure while a distant specialist guides the scan; gentle transfer that senses weight shift and adjusts in real time. <strong>The clinician controls every moment; the machine only supplies steadiness, reach, and care that never tires.</strong>",
        "It is private by design — thinking on the device, so telemetry stays where it was born — and proven in thousands of simulated shifts before it meets a real ward. Watchfulness that protects must never become surveillance that humiliates.",
    ], accent="green")
    body += deepdive("In practice", "What the corridor pass looks like in a ward.", [
        ("It moves safely among the fragile", "A crowded ward tolerates nothing that bumps, pins, or startles. Phi senses a person before a corner, slows near a wheelchair or a walking frame, yields to a stretcher, waits at a door, and stops the instant anything unexpected touches it. This judgment is what earns a machine its place among patients — and it is the same problem, in different clothes, as moving through a crowd."),
        ("It steadies a specialist's hands at a distance", "A robotic arm holds an examination probe at exactly the right pressure while a distant specialist guides the scan and a local nurse positions the patient. The specialist's skill travels down a long road that would take a patient a day to drive; the clinician controls every moment, and the arm supplies only steadiness and reach."),
        ("It lifts without hurting", "Gentle transfer senses weight shift and adjusts support in real time to lift and turn immobile patients — protecting the patient from pressure wounds and the carer from the back injury that ends careers. It moves under the carer's command, freeing their hands to care."),
        ("It watches without watching over", "Phi is private by design — it thinks on the device, so telemetry stays where it was born, and the person controls what is shared. Watchfulness that protects must never become surveillance that humiliates, and every behavior rehearses thousands of simulated shifts before it meets a real ward."),
    ], accent="green")
    body += crosslinks("Related", [("Physical AI · the bridge","physical-ai.html"),("Healthcare","healthcare.html"),("Ground · research","research-ground.html")], accent="green")
    body += band("Machines the ward can trust.",
                 "We've started proving safe-motion and steady-hands work with clinical teams. Tell us the setting.")
    faq=[("What makes a WeFight healthcare robot safe near patients?","Its Physical AI senses people before corners, slows near wheelchairs and stretchers, waits at doors, and stops instantly on unexpected contact — the judgment that earns a machine its place in a ward."),
         ("Can a specialist examine a patient remotely with WeFight?","Yes. A robotic arm holds the probe at the right pressure while a distant specialist guides the scan and a local nurse positions the patient. The clinician controls every moment.")]
    write("physical-ai-healthcare.html","Physical AI for Healthcare — gentle, safe motion · WeFight.AI",
          "WeFight's Physical AI for Healthcare: safe motion among people, steady hands for remote scanning, gentle transfer, soft manipulation, and private-by-design judgment. The corridor pass for machines.",
          "physical-ai-healthcare.html","Physical AI for safe healthcare robots",
          "WeFight's Physical AI for Healthcare, named Phi, gives machines safe motion among fragile people, steady hands for clinician-guided remote scanning, gentle patient transfer, and soft manipulation. It is private by design and validated in simulation before entering a ward.",
          body, faq)

if __name__=="__main__":
    build_cephai(); build_aeon(); build_vektr()
    build_ai_def(); build_ai_health(); build_phys_def(); build_phys_health()
