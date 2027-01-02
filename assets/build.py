"""Generates the profile artwork. Run: python3 assets/build.py"""
import base64
from pathlib import Path

HERE = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MARK = "M218.343 104.698L225.792 100.402L240.343 108.794L230.754 130.757L218.343 104.698ZM232.403 134.219L242.867 110.25L334.5 163.095V177.279L281.037 236.331L232.403 134.219ZM278.935 238.652L230.869 137.733L202.894 201.815L235.438 286.696L278.935 238.652ZM233.259 289.103L201.243 205.598L155.412 310.584L193.779 332.711L233.259 289.103ZM280.282 241.479L236.6 289.727L253.936 334.942L309.527 302.882L280.282 241.479ZM234.421 292.134L251.396 336.407L225.792 351.173L196.345 334.19L234.421 292.134ZM172.658 131.044L199.765 201.744L153.059 308.734L117.083 245.669V163.095L172.658 131.044ZM117.083 251.514L148.511 306.604L117.083 288.48V251.514ZM201.417 197.961L175.199 129.579L215.826 106.149L229.22 134.271L201.417 197.961ZM282.384 239.157L334.5 181.593V288.48L312.043 301.431L282.384 239.157Z"

THEMES = {
    "light": dict(bg1="#fdfbf7", bg2="#f6efe3", edge="#e8dfd0", ink="#1b1a17", soft="#625c52", card="#ffffff",
                  line="#d6cbb8", gold="#b9781f", teal="#007789", tint="#f3e7d2", tealtint="#dceff1", fail="#c4473a"),
    "dark": dict(bg1="#16140f", bg2="#1d1912", edge="#332c20", ink="#f6f1e7", soft="#aba293", card="#211d16",
                 line="#4a4030", gold="#eabe7d", teal="#4fb3c1", tint="#3a2f1d", tealtint="#16343a", fail="#f08a84"),
}

# One 9 s story: a model pod goes down, the operator notices, and brings it back.
CSS = """
text{{font-family:{font}}}
.flow{{stroke-dasharray:2 7;stroke-linecap:round;animation:flow 1.1s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-9}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:turn 9s cubic-bezier(.65,0,.35,1) infinite}}
@keyframes turn{{0%,42%{{transform:rotate(0)}}68%,100%{{transform:rotate(720deg)}}}}
.tok{{transform-box:fill-box;transform-origin:left;animation:tok 2.4s ease-in-out infinite}}
@keyframes tok{{0%{{transform:scaleX(.08)}}70%,100%{{transform:scaleX(1)}}}}
.live{{animation:live 9s ease infinite}}
@keyframes live{{0%,34%{{opacity:1}}38%,62%{{opacity:.18}}68%,100%{{opacity:1}}}}
.down{{opacity:0;animation:down 9s ease infinite}}
@keyframes down{{0%,34%{{opacity:0}}38%,62%{{opacity:1}}68%,100%{{opacity:0}}}}
.fix{{opacity:0;animation:fix 9s ease infinite}}
@keyframes fix{{0%,48%{{opacity:0}}52%,64%{{opacity:1}}68%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def diagram(c):
    """Console -> operator -> model pods, in a 400 x 200 box."""
    o = []
    # Console: a window with four modules
    o.append(f'<rect x="0" y="34" width="124" height="116" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>')
    o += [f'<circle cx="{13 + i * 9}" cy="47" r="2.5" fill="{c["line"]}"/>' for i in range(3)]
    for i in range(4):
        x, y = 12 + (i % 2) * 52, 60 + (i // 2) * 41
        o.append(f'<rect x="{x}" y="{y}" width="48" height="36" rx="7" fill="{c["tint"]}"/>')
        o.append(f'<rect x="{x + 8}" y="{y + 10}" width="{(24, 30, 28, 20)[i]}" height="4" rx="2" fill="{c["gold"]}"/>')
        o.append(f'<rect x="{x + 8}" y="{y + 20}" width="{(30, 18, 22, 30)[i]}" height="4" rx="2" fill="{c["gold"]}" opacity=".4"/>')
    o.append(f'<path class="flow" d="M132 92H168" fill="none" stroke="{c["gold"]}" stroke-width="2.5"/>')
    # Operator: the reconcile loop
    o.append(f'<circle cx="206" cy="92" r="30" fill="{c["card"]}" stroke="{c["line"]}"/>')
    o.append(f'<g class="ring"><circle cx="206" cy="92" r="18" fill="none"/><path d="M206 74A18 18 0 1 1 190.4 83" fill="none" stroke="{c["teal"]}" stroke-width="3.5" stroke-linecap="round"/>'
             f'<path d="M182.9 85.7L190.4 83L191.8 90.9" fill="none" stroke="{c["teal"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # Models: three pods streaming tokens
    for i, y in enumerate((18, 74, 130)):
        mid = y + 18
        d = f"M243 92H{256 if mid != 92 else 284}" + ("" if mid == 92 else f"C270 92 262 {mid} 284 {mid}")
        o.append(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>')
        if i == 2:
            o.append(f'<path class="flow" d="{d}" fill="none" stroke="{c["teal"]}" stroke-width="2.5"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.48;.52;.64;.68;1" dur="9s" repeatCount="indefinite"/></path>')
        o.append(f'<rect x="288" y="{y}" width="112" height="36" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>')
        inner = (f'<circle cx="305" cy="{mid}" r="6.5" fill="{c["tealtint"]}"/><circle cx="305" cy="{mid}" r="3" fill="{c["teal"]}"/>'
                 f'<rect class="tok" style="animation-delay:-{i * .7:.1f}s" x="321" y="{mid - 6}" width="{(64, 50, 58)[i]}" height="4" rx="2" fill="{c["teal"]}"/>'
                 f'<rect class="tok" style="animation-delay:-{i * .7 + .5:.1f}s" x="321" y="{mid + 3}" width="{(40, 62, 34)[i]}" height="4" rx="2" fill="{c["teal"]}" opacity=".45"/>')
        o.append(f'<g class="live">{inner}</g>' if i == 2 else inner)
        if i == 2:
            o.append(f'<rect class="down" x="288" y="{y}" width="112" height="36" rx="10" fill="none" stroke="{c["fail"]}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    for x, t in ((62, "Console"), (206, "Operator"), (344, "Models")):
        o.append(f'<text x="{x}" y="192" text-anchor="middle" font-size="13" font-weight="500" fill="{c["soft"]}">{t}</text>')
    return "".join(o)


def hero(c, mobile):
    w, h = (440, 468) if mobile else (880, 288)
    if mobile:
        mark, tx, lines, dg = (32, 28), 32, (122, 153, 190, 212), "translate(20 240)"
        name, role = 36, 18
    else:
        mark, tx, lines, dg = (40, 40), 40, (140, 172, 212, 235), "translate(440 46)"
        name, role = 38, 18
    body = [
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="url(#bg)" stroke="{c["edge"]}"/>',
        f'<g transform="translate({mark[0]} {mark[1]}) scale(.1166)"><circle cx="223" cy="223" r="223" fill="#000"/><path fill="url(#mk)" fill-rule="evenodd" d="{MARK}"/></g>',
        f'<text x="{tx}" y="{lines[0]}" font-size="{name}" font-weight="700" letter-spacing="-.9" fill="{c["ink"]}">Lucas Fernández</text>',
        f'<text x="{tx}" y="{lines[1]}" font-size="{role}" font-weight="600" fill="{c["gold"]}">Software engineer, AI and cloud native</text>',
        f'<text x="{tx}" y="{lines[2]}" font-size="15.5" fill="{c["soft"]}">I build platforms that run AI at scale,</text>',
        f'<text x="{tx}" y="{lines[3]}" font-size="15.5" fill="{c["soft"]}">and apps people use every day.</text>',
        f'<g transform="{dg}">{diagram(c)}</g>',
    ]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">'
            '<title id="t">Lucas Fernández, software engineer, AI and cloud native. Diagram: a console, an operator and the models it keeps running.</title>'
            f'<style>{CSS.format(font=FONT)}</style><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>'
            '<linearGradient id="mk" x1="34.8" y1="62.7" x2="383.3" y2="334.5" gradientUnits="userSpaceOnUse"><stop stop-color="#f8f8f8"/><stop offset="1" stop-color="#e49c30"/></linearGradient></defs>'
            + "".join(body) + "</svg>\n")


for theme, colours in THEMES.items():
    (HERE / f"hero-{theme}.svg").write_text(hero(colours, False))
    (HERE / f"hero-{theme}-mobile.svg").write_text(hero(colours, True))

# App icons: the real artwork with the iOS corner radius
for app in ("totp", "embalse"):
    data = base64.b64encode((HERE / "src" / f"{app}.png").read_bytes()).decode()
    (HERE / f"{app}.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160"><clipPath id="c"><rect width="160" height="160" rx="36"/></clipPath>'
        f'<image clip-path="url(#c)" width="160" height="160" href="data:image/png;base64,{data}"/><rect x="1.5" y="1.5" width="157" height="157" rx="34.5" fill="none" stroke="#808080" stroke-opacity=".3" stroke-width="3"/></svg>\n')
