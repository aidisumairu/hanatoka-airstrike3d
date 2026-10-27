"""AirStrike 3D touch-control asset generator.
Builds SVG sources, then renders PNGs (normal + pressed) through headless Chromium."""
import os, math
from playwright.sync_api import sync_playwright

OUT = "/home/claude/airstrike_touch_ui"
SVG_DIR, PNG_DIR = f"{OUT}/svg", f"{OUT}/png"
os.makedirs(SVG_DIR, exist_ok=True); os.makedirs(PNG_DIR, exist_ok=True)

# Palette sampled from the game's HUD / menu
YEL, ORA, RED, DRED = "#ffd24a", "#ff8a1a", "#e8261a", "#7a0d06"

def defs(pressed):
    fill_in = "#5a1e06" if pressed else "#2a0f05"
    fill_out = "#2a0904" if pressed else "#0c0503"
    fa = 0.85 if pressed else 0.62
    return f'''<defs>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{'#fff3b0' if pressed else YEL}"/>
    <stop offset=".45" stop-color="{ORA}"/>
    <stop offset="1" stop-color="{RED}"/>
  </linearGradient>
  <radialGradient id="body" cx=".5" cy=".38" r=".7">
    <stop offset="0" stop-color="{fill_in}" stop-opacity="{fa}"/>
    <stop offset="1" stop-color="{fill_out}" stop-opacity="{fa+0.08}"/>
  </radialGradient>
  <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity="{.22 if pressed else .14}"/>
    <stop offset=".5" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="ico" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{'#ffffff' if pressed else '#ffe680'}"/>
    <stop offset=".5" stop-color="{'#ffd24a' if pressed else ORA}"/>
    <stop offset="1" stop-color="{ORA if pressed else RED}"/>
  </linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="{7 if pressed else 5}"/>
  </filter>
  <filter id="iglow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="{4 if pressed else 2.5}" result="b"/>
    <feFlood flood-color="{YEL if pressed else ORA}" flood-opacity="{.95 if pressed else .7}"/>
    <feComposite in2="b" operator="in" result="g"/>
    <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>'''

def octagon(cx, cy, r, ch=0.30):
    c = r * 2 * ch
    x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r
    pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c),
           (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

def chamfer_rect(x0, y0, x1, y1, c):
    # HUD-panel style: only top-left & bottom-right corners cut
    pts = [(x0 + c, y0), (x1, y0), (x1, y1 - c), (x1 - c, y1), (x0, y1), (x0, y0 + c)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

def frame(shape_path, inner_path, pressed, stroke=5):
    glow_op = .9 if pressed else .55
    return f'''
  <path d="{shape_path}" fill="none" stroke="{ORA}" stroke-width="{stroke+6}" opacity="{glow_op}" filter="url(#glow)"/>
  <path d="{shape_path}" fill="url(#body)"/>
  <path d="{shape_path}" fill="url(#sheen)"/>
  <path d="{inner_path}" fill="none" stroke="{DRED}" stroke-width="2" opacity=".9"/>
  <path d="{shape_path}" fill="none" stroke="url(#rim)" stroke-width="{stroke}" stroke-linejoin="miter"/>'''

# ---------------- icons (drawn in a 100x100 box centred on 0,0) ----------------
OUTL = 'stroke="#1a0603" stroke-width="2.4" stroke-linejoin="round"'

def bullet(x, y):
    return (f'<g transform="translate({x},{y})">'
            f'<path d="M-7,22 L-7,-6 Q-7,-20 0,-28 Q7,-20 7,-6 L7,22 Z" fill="url(#ico)" {OUTL}/>'
            f'<rect x="-8.5" y="10" width="17" height="4" fill="#1a0603" opacity=".55"/></g>')

def ico_fire():
    trails = "".join(f'<line x1="{x}" y1="30" x2="{x}" y2="{46+o}" stroke="{ORA}" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
                     for x, o in ((-12, 0), (12, 6)))
    return f'<g transform="rotate(35)">{trails}{bullet(-12,0)}{bullet(12,6)}</g>'

def ico_missile():
    return f'''<g transform="rotate(45)">
  <path d="M-6,30 Q0,52 6,30 Z" fill="{YEL}" opacity=".9"/>
  <path d="M-4,30 Q0,42 4,30 Z" fill="#fff"/>
  <path d="M-8,14 L-17,30 L-8,27 Z M8,14 L17,30 L8,27 Z" fill="url(#ico)" {OUTL}/>
  <path d="M-8,30 L-8,-18 Q-8,-34 0,-42 Q8,-34 8,-18 L8,30 Z" fill="url(#ico)" {OUTL}/>
  <path d="M-8,-18 L8,-18" stroke="#1a0603" stroke-width="2.4"/>
  <path d="M-8,-10 L-15,-2 L-8,-1 Z M8,-10 L15,-2 L8,-1 Z" fill="url(#ico)" {OUTL}/>
</g>'''

def ico_item():
    hexp = " ".join(f"{30*math.cos(math.radians(a)):.1f},{30*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))
    hexi = " ".join(f"{21*math.cos(math.radians(a)):.1f},{21*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))
    return f'''<g transform="scale(1.15)">
  <polygon points="{hexp}" fill="url(#ico)" {OUTL}/>
  <polygon points="{hexi}" fill="#1a0603" opacity=".85"/>
  <path d="M4,-17 L-9,3 L-1,3 L-5,17 L9,-4 L1,-4 Z" fill="url(#ico)" stroke="#1a0603" stroke-width="1.2" stroke-linejoin="round"/>
</g>'''

def ico_cycle(inner):
    # two curved arrows forming a ring, small icon in the middle
    r = 38
    def arc(a0, a1):
        x0, y0 = r*math.cos(math.radians(a0)), r*math.sin(math.radians(a0))
        x1, y1 = r*math.cos(math.radians(a1)), r*math.sin(math.radians(a1))
        return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}"
    def head(a):
        t = math.radians(a)
        px, py = r*math.cos(t), r*math.sin(t)
        tx, ty = -math.sin(t), math.cos(t)     # tangent (clockwise)
        nx, ny = math.cos(t), math.sin(t)
        tip = (px + tx*13, py + ty*13)
        b1 = (px + nx*9, py + ny*9); b2 = (px - nx*9, py - ny*9)
        return f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="url(#ico)" {OUTL}/>'
    ring = ""
    for a0 in (-150, 30):
        ring += f'<path d="{arc(a0, a0+115)}" fill="none" stroke="#1a0603" stroke-width="11" stroke-linecap="butt"/>'
        ring += f'<path d="{arc(a0, a0+115)}" fill="none" stroke="url(#ico)" stroke-width="6.5"/>'
        ring += head(a0 + 115)
    return f'{ring}<g transform="scale(.5)">{inner}</g>'

def ico_pause():
    return f'''<rect x="-20" y="-26" width="14" height="52" fill="url(#ico)" {OUTL}/>
<rect x="6" y="-26" width="14" height="52" fill="url(#ico)" {OUTL}/>'''

# ---------------- assets ----------------
def button_svg(icon, pressed, icon_scale=1.0):
    S = 256; C = S/2; R = 100
    s = 0.95 if pressed else 1.0
    body = frame(octagon(C, C, R), octagon(C, C, R-11), pressed)
    ticks = "".join(f'<rect x="{C-9}" y="{y}" width="18" height="3" fill="{ORA}" opacity=".8"/>' for y in (C-R+6, C+R-9))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}
<g transform="translate({C},{C}) scale({s}) translate({-C},{-C})">{body}{ticks}
  <g transform="translate({C},{C}) scale({1.25*icon_scale})" filter="url(#iglow)">{icon}</g>
</g></svg>'''

def pause_svg(pressed):
    S = 160; m = 26
    s = 0.95 if pressed else 1.0
    body = frame(chamfer_rect(m, m, S-m, S-m, 28), chamfer_rect(m+9, m+9, S-m-9, S-m-9, 22), pressed, 4)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}
<g transform="translate({S/2},{S/2}) scale({s}) translate({-S/2},{-S/2})">{body}
  <g transform="translate({S/2},{S/2}) scale(1.05)" filter="url(#iglow)">{ico_pause()}</g>
</g></svg>'''

def analog_base_svg(pressed):
    S = 512; C = S/2; R = 210
    ticks = ""
    for i in range(48):
        a = math.radians(i*7.5)
        r0, r1 = (R-22, R-8) if i % 6 == 0 else (R-16, R-8)
        ticks += (f'<line x1="{C+r0*math.cos(a):.1f}" y1="{C+r0*math.sin(a):.1f}" x2="{C+r1*math.cos(a):.1f}" '
                  f'y2="{C+r1*math.sin(a):.1f}" stroke="{ORA}" stroke-width="{3 if i%6==0 else 1.5}" opacity="{.9 if i%6==0 else .45}"/>')
    chev = ""
    for ang in (0, 90, 180, 270):
        chev += (f'<g transform="translate({C},{C}) rotate({ang}) translate(0,{-R+62}) scale(1.9)">'
                 f'<path d="M-22,10 L0,-12 L22,10 L13,10 L0,-3 L-13,10 Z" fill="url(#ico)" {OUTL} filter="url(#iglow)"/></g>')
    # segmented outer ring (gaps on the diagonals, echoing the HUD's cut corners)
    seg = ""
    for a0 in (-80, 10, 100, 190):
        a1 = a0 + 70
        x0, y0 = C+R*math.cos(math.radians(a0)), C+R*math.sin(math.radians(a0))
        x1, y1 = C+R*math.cos(math.radians(a1)), C+R*math.sin(math.radians(a1))
        seg += f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="url(#rim)" stroke-width="7"/>'
    diag = ""
    for a in (45, 135, 225, 315):
        t = math.radians(a)
        diag += f'<circle cx="{C+R*math.cos(t):.1f}" cy="{C+R*math.sin(t):.1f}" r="5" fill="{RED}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}
  <circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="{ORA}" stroke-width="12" opacity="{.7 if pressed else .4}" filter="url(#glow)"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#body)"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#sheen)"/>
  <circle cx="{C}" cy="{C}" r="{R-32}" fill="none" stroke="{DRED}" stroke-width="2"/>
  <circle cx="{C}" cy="{C}" r="{R*0.42}" fill="none" stroke="{DRED}" stroke-width="2" stroke-dasharray="6 6"/>
  <line x1="{C-R+40}" y1="{C}" x2="{C+R-40}" y2="{C}" stroke="{DRED}" stroke-width="1.5" opacity=".7"/>
  <line x1="{C}" y1="{C-R+40}" x2="{C}" y2="{C+R-40}" stroke="{DRED}" stroke-width="1.5" opacity=".7"/>
  {ticks}{seg}{diag}{chev}
</svg>'''

def analog_knob_svg(pressed):
    S = 256; C = S/2; R = 92
    grip = "".join(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{ORA}" stroke-width="2" opacity="{o}"/>'
                   for r, o in ((60, .5), (44, .35)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}
  <radialGradient id="knob" cx=".42" cy=".35" r=".75">
    <stop offset="0" stop-color="{'#7a3410' if pressed else '#4a2010'}"/>
    <stop offset=".6" stop-color="{'#3a1206' if pressed else '#220b04'}"/>
    <stop offset="1" stop-color="#0a0302"/>
  </radialGradient>
  <circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="{ORA}" stroke-width="10" opacity="{.95 if pressed else .6}" filter="url(#glow)"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#knob)" opacity=".95"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#sheen)"/>
  {grip}
  <circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="url(#rim)" stroke-width="6"/>
  <g transform="translate({C},{C})" filter="url(#iglow)">
    <circle r="16" fill="url(#ico)" {OUTL}/>
    <circle r="6" fill="#1a0603" opacity=".7"/>
  </g>
</svg>'''

ASSETS = {
    "btn_fire":           lambda p: button_svg(ico_fire(), p),
    "btn_switch_weapon":  lambda p: button_svg(ico_cycle(ico_fire()), p),
    "btn_missile":        lambda p: button_svg(ico_missile(), p),
    "btn_switch_missile": lambda p: button_svg(ico_cycle(ico_missile()), p),
    "btn_item":           lambda p: button_svg(ico_item(), p),
    "btn_switch_item":    lambda p: button_svg(ico_cycle(ico_item()), p),
    "btn_pause":          pause_svg,
    "analog_base":        analog_base_svg,
    "analog_knob":        analog_knob_svg,
}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page()
    for name, fn in ASSETS.items():
        for state in ("normal", "pressed"):
            svg = fn(state == "pressed")
            fn_base = f"{name}_{state}"
            open(f"{SVG_DIR}/{fn_base}.svg", "w").write(svg)
            w = int(svg.split('width="')[1].split('"')[0])
            page.set_viewport_size({"width": w, "height": w})
            page.set_content(f"<html><body style='margin:0;background:transparent'>{svg}</body></html>")
            page.locator("svg").screenshot(path=f"{PNG_DIR}/{fn_base}.png", omit_background=True)
    b.close()
print("done", sorted(os.listdir(PNG_DIR)))
