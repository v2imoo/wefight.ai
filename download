#!/usr/bin/env python3
# Trail-light illustrations: black bg, neon red + neon white glowing line-trails.
# Each page gets its own composition tied to that page's meaning.

DEFS = '''
<defs>
  <filter id="gr" x="-40%" y="-40%" width="180%" height="180%">
    <feGaussianBlur stdDeviation="3.2" result="b"/><feMerge>
    <feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="gs" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="6" result="b"/><feMerge>
    <feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <radialGradient id="halo" cx="50%" cy="42%" r="60%">
    <stop offset="0%" stop-color="#ff1f3d" stop-opacity="0.16"/>
    <stop offset="100%" stop-color="#ff1f3d" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="rw" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#ff1f3d"/><stop offset="100%" stop-color="#f4f6ff"/>
  </linearGradient>
  <linearGradient id="rg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#ff1f3d"/><stop offset="100%" stop-color="#2bff88"/>
  </linearGradient>
</defs>'''

def frame(inner, vb="0 0 760 480"):
    return (f'<svg class="illo" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-hidden="true" preserveAspectRatio="xMidYMid meet">'
            f'{DEFS}<rect width="100%" height="100%" fill="#000"/>'
            f'<rect width="100%" height="100%" fill="url(#halo)"/>{inner}</svg>')

def _p(d, stroke, w=2.4, filt="gr", cls="trail-path", op=1):
    return f'<path class="{cls}" d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" filter="url(#{filt})" opacity="{op}"/>'

R="#ff1f3d"; W="#f4f6ff"; G="#2bff88"

def hero():
    # branching convergence: defense (red) up, healthcare (green) down, converging white
    inner = f'''
    {_p("M40,240 C200,240 240,120 400,120 C560,120 600,240 720,240", R, 2.8, "gs")}
    {_p("M40,240 C200,240 240,360 400,360 C560,360 600,240 720,240", G, 2.8, "gs")}
    {_p("M400,120 C470,140 500,200 560,120", W, 1.8)}
    {_p("M400,120 C470,150 520,240 620,240", R, 1.8)}
    {_p("M400,360 C470,340 520,240 620,240", G, 1.8)}
    {_p("M400,360 C470,320 520,180 560,360", G, 1.8)}
    <circle cx="400" cy="120" r="5" fill="{R}" filter="url(#gs)"/>
    <circle cx="400" cy="360" r="5" fill="{G}" filter="url(#gs)"/>
    <circle cx="720" cy="240" r="7" fill="url(#rw)" filter="url(#gs)"/>
    <circle cx="40" cy="240" r="4" fill="{W}" filter="url(#gr)"/>
    '''
    return frame(inner)

def ai():
    # a place made knowable — scattered signals converging to one clean line
    dots="".join(f'<circle cx="{60+i*54}" cy="{140+((i*37)%160)}" r="2.5" fill="{W}" opacity="0.5" filter="url(#gr)"/>' for i in range(12))
    inner=f'''{dots}
    {_p("M40,300 C180,300 220,180 380,180 C540,180 560,300 720,300", R,2.6,"gs")}
    {_p("M60,140 C160,150 240,240 380,180", W,1.6)}
    {_p("M114,300 C220,260 300,200 380,180", W,1.6)}
    {_p("M168,90 C260,150 320,190 380,180", R,1.6)}
    <circle cx="380" cy="180" r="6" fill="url(#rw)" filter="url(#gs)"/>
    <circle cx="720" cy="300" r="6" fill="{R}" filter="url(#gs)"/>'''
    return frame(inner)

def physical():
    # bridge/golden-ratio spiral connecting thought to motion
    inner=f'''
    {_p("M60,420 C60,240 220,240 220,320 C220,380 300,380 300,300 C300,250 350,250 350,290", W,2.4,"gs")}
    {_p("M700,60 C700,240 540,240 540,160 C540,100 460,100 460,180 C460,230 410,230 410,190", R,2.4,"gs")}
    {_p("M350,290 C380,300 380,180 410,190", W,2)}
    <circle cx="350" cy="290" r="5" fill="{W}" filter="url(#gs)"/>
    <circle cx="410" cy="190" r="5" fill="{R}" filter="url(#gs)"/>
    <circle cx="60" cy="420" r="4" fill="{W}" filter="url(#gr)"/>
    <circle cx="700" cy="60" r="4" fill="{R}" filter="url(#gr)"/>'''
    return frame(inner)

def robotics():
    # many paths / a moving fleet of trails
    paths=""
    for i in range(5):
        y=120+i*60
        c = R if i%2 else W
        paths+=_p(f"M40,{y} C220,{y} 260,{y-40} 420,{y-20} C580,{y} 620,{y+30} 720,{y}", c, 2.2 if i%2 else 1.8, "gs" if i==2 else "gr")
    inner=f'''{paths}
    <circle cx="420" cy="200" r="5" fill="url(#rw)" filter="url(#gs)"/>'''
    return frame(inner)

def defense():
    # decoys in numbers — many identical marks, one real, a shield arc
    marks=""
    import math
    for i in range(9):
        x=120+ (i%3)*220; y=140+(i//3)*120
        real = (i==4)
        marks+=f'<circle cx="{x}" cy="{y}" r="{7 if real else 6}" fill="none" stroke="{R if real else W}" stroke-width="{2.2 if real else 1.4}" opacity="{1 if real else .5}" filter="url(#gr)"/>'
        if real: marks+=f'<circle cx="{x}" cy="{y}" r="3" fill="{R}" filter="url(#gs)"/>'
    inner=f'''
    {_p("M60,380 C220,300 540,300 700,380", R,2.6,"gs")}
    {_p("M60,380 C220,320 540,320 700,380", W,1.6)}
    {marks}'''
    return frame(inner)

def healthcare():
    # steady pulse-line becoming calm — care as continuity, in green
    inner=f'''
    {_p("M40,240 L200,240 L230,180 L260,300 L300,120 L340,240 L720,240", G,2.6,"gs")}
    {_p("M40,300 C240,300 260,300 720,300", W,1.6)}
    <circle cx="300" cy="120" r="5" fill="url(#rg)" filter="url(#gs)"/>
    <circle cx="720" cy="240" r="6" fill="{G}" filter="url(#gs)"/>'''
    return frame(inner)

def research():
    # open lab — a lattice of trails, some complete, some dashed/unfinished
    inner=f'''
    {_p("M80,400 C200,400 240,120 400,120 C560,120 600,300 700,300", R,2.4,"gs")}
    {_p("M80,300 C220,300 260,220 400,220 C520,220 560,140 680,140", W,1.8)}
    <path d="M120,180 C260,180 300,360 460,360" fill="none" stroke="{W}" stroke-width="1.4" stroke-dasharray="6 10" opacity="0.5" filter="url(#gr)"/>
    <path d="M160,420 C300,420 340,260 520,260" fill="none" stroke="{R}" stroke-width="1.4" stroke-dasharray="4 12" opacity="0.5" filter="url(#gr)"/>
    <circle cx="400" cy="120" r="5" fill="{R}" filter="url(#gs)"/>
    <circle cx="400" cy="220" r="4" fill="{W}" filter="url(#gr)"/>'''
    return frame(inner)

def join():
    # many entry trails converging into one open door
    paths=""
    ys=[100,170,240,310,380]
    for i,y in enumerate(ys):
        c=R if i%2 else W
        paths+=_p(f"M40,{y} C240,{y} 320,240 520,240", c, 2 if i%2 else 1.6, "gr")
    inner=f'''{paths}
    {_p("M520,240 C600,240 640,240 700,240", R,2.8,"gs")}
    <rect x="690" y="200" width="4" height="80" fill="{R}" filter="url(#gs)"/>
    <circle cx="520" cy="240" r="6" fill="url(#rw)" filter="url(#gs)"/>'''
    return frame(inner)

def contact():
    # two trails meeting at a single point — a handshake of light
    inner=f'''
    {_p("M60,140 C240,160 320,240 400,240", R,2.6,"gs")}
    {_p("M700,340 C520,320 480,240 400,240", W,2.6,"gs")}
    <circle cx="400" cy="240" r="8" fill="url(#rw)" filter="url(#gs)"/>
    <circle cx="60" cy="140" r="4" fill="{R}" filter="url(#gr)"/>
    <circle cx="700" cy="340" r="4" fill="{W}" filter="url(#gr)"/>'''
    return frame(inner)

def robo_def():
    # smart mule trail across broken ground
    inner=f'''
    {_p("M40,320 L140,320 L180,280 L240,300 L300,250 L360,300 L440,270 L520,300 L600,260 L720,300", R,2.4,"gs")}
    {_p("M40,360 C240,360 500,360 720,360", W,1.4)}
    <circle cx="300" cy="250" r="5" fill="url(#rw)" filter="url(#gs)"/>'''
    return frame(inner)

def robo_health():
    # gentle carrier weaving a calm corridor, in green
    inner=f'''
    {_p("M60,120 C200,120 200,360 360,360 C520,360 520,120 700,120", G,2.6,"gs")}
    {_p("M60,360 C200,360 200,120 360,120 C520,120 520,360 700,360", W,1.8)}
    <circle cx="360" cy="360" r="5" fill="{G}" filter="url(#gs)"/>
    <circle cx="360" cy="120" r="5" fill="{W}" filter="url(#gs)"/>'''
    return frame(inner)

ILLOS = {
 "hero":hero,"ai":ai,"physical":physical,"robotics":robotics,"defense":defense,
 "healthcare":healthcare,"research":research,"join":join,"contact":contact,
 "robo_def":robo_def,"robo_health":robo_health,
}

# ---------------------------------------------------------------- platforms & splits
import math

def ai_def():
    return defense()

def ai_health():
    return healthcare()

def phys_def():
    # navigation-without-satellites: a path threading landmarks (red)
    marks="".join(f'<circle cx="{120+i*130}" cy="{140+((i*61)%180)}" r="3" fill="{W}" opacity="0.45" filter="url(#gr)"/>' for i in range(5))
    inner=f'''{marks}
    {_p("M40,360 C160,340 200,200 320,220 C440,240 460,140 560,160 C660,180 700,300 720,280", R,2.6,"gs")}
    <circle cx="720" cy="280" r="6" fill="{R}" filter="url(#gs)"/>'''
    return frame(inner)

def phys_health():
    # steady hand — a probe held on a gentle arc (green)
    inner=f'''
    {_p("M120,80 C120,220 260,240 400,240 C540,240 620,300 640,400", G,2.6,"gs")}
    {_p("M360,240 C400,235 400,245 440,240", W,3)}
    <circle cx="400" cy="240" r="6" fill="url(#rg)" filter="url(#gs)"/>
    <circle cx="120" cy="80" r="4" fill="{G}" filter="url(#gr)"/>'''
    return frame(inner)

def cephai():
    # octopus: central body, eight radiating tentacle-trails, alternating red/white
    cx,cy=380,240
    arms=""
    for i in range(8):
        a=(i/8)*2*math.pi
        x1=cx+math.cos(a)*40; y1=cy+math.sin(a)*40
        x2=cx+math.cos(a)*180; y2=cy+math.sin(a+0.5)*150
        x3=cx+math.cos(a)*300; y3=cy+math.sin(a-0.4)*210
        col=R if i%2 else W
        arms+=_p(f"M{x1:.0f},{y1:.0f} Q{x2:.0f},{y2:.0f} {x3:.0f},{y3:.0f}", col, 2.2 if i%2 else 1.6, "gs" if i%2 else "gr")
        arms+=f'<circle cx="{x3:.0f}" cy="{y3:.0f}" r="3" fill="{col}" filter="url(#gr)"/>'
    inner=f'''{arms}
    <circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="url(#rw)" stroke-width="2.4" filter="url(#gs)"/>
    <circle cx="{cx}" cy="{cy}" r="8" fill="{R}" filter="url(#gs)"/>'''
    return frame(inner)

def aeon():
    # baymax-inspired: a soft rounded guardian form from a single continuous white trail, green heart
    inner=f'''
    {_p("M300,120 C220,120 180,200 180,280 C180,380 260,420 380,420 C500,420 580,380 580,280 C580,200 540,120 460,120 C420,120 400,150 380,150 C360,150 340,120 300,120 Z", W,2.6,"gs")}
    <circle cx="330" cy="250" r="7" fill="none" stroke="{W}" stroke-width="2" filter="url(#gr)"/>
    <circle cx="430" cy="250" r="7" fill="none" stroke="{W}" stroke-width="2" filter="url(#gr)"/>
    {_p("M330,257 C360,275 400,275 430,257", W,1.6)}
    <circle cx="380" cy="330" r="10" fill="none" stroke="{G}" stroke-width="2.2" filter="url(#gs)"/>
    <circle cx="380" cy="330" r="3" fill="{G}" filter="url(#gs)"/>'''
    return frame(inner)

def vektr():
    # self-healing mesh: nodes linked, one destroyed, traffic rerouting (red)
    import random
    random.seed(7)
    nodes=[(140,140),(320,110),(520,150),(640,260),(500,360),(300,380),(150,300),(390,240)]
    lines=""
    for i,(x,y) in enumerate(nodes):
        for j,(x2,y2) in enumerate(nodes):
            if j>i and abs(i-j) in (1,2,7) :
                dead = (i==4 or j==4)
                col = W if dead else R
                dash = 'stroke-dasharray="4 8"' if dead else ''
                op = 0.3 if dead else 0.9
                lines+=f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.4" opacity="{op}" {dash} filter="url(#gr)"/>'
    dots=""
    for i,(x,y) in enumerate(nodes):
        if i==4:
            dots+=f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="{W}" stroke-width="1.4" stroke-dasharray="3 4" opacity="0.5"/>'
        else:
            dots+=f'<circle cx="{x}" cy="{y}" r="5" fill="{R}" filter="url(#gs)"/>'
    return frame(lines+dots)

ILLOS.update({
 "ai_def":ai_def,"ai_health":ai_health,"phys_def":phys_def,"phys_health":phys_health,
 "cephai":cephai,"aeon":aeon,"vektr":vektr,
})
