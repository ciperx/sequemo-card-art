"""Art generator for Taskmarket TSK-K8MHRNFT: '¡SE QUEMÓ!' card game art.

One coherent system built on a single original idea:
  SCORCH LANGUAGE - every piece carries a scorched corner whose burn matches the
  card's heat number, so the whole set reads as one oven that is always slightly
  out of control.

Sizes are real millimetres with 3 mm bleed on every side.
  portrait card  63 x 88 mm  -> 69 x 94 mm
  dessert card  126 x 88 mm  -> 132 x 94 mm
  tin lid       143 x 102 mm
Outputs SVG (vector, full bleed) into work/art_k8mh/svg/.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "art_k8mh", "svg")
os.makedirs(OUT, exist_ok=True)

INK = "#231a16"
CREAM = "#f6ecd9"
BURNT = "#c8442a"
EMBER = "#e8912b"
SAGE = "#2f4739"
PINK = "#e05a6d"

# DejaVu Sans Bold ships with most Linux boxes and its licence (Bitstream Vera /
# DejaVu) allows commercial use and redistribution of the rendered artwork.
FONT = "'DejaVu Sans','Bitstream Vera Sans',sans-serif"
FONT2 = "'DejaVu Sans','Bitstream Vera Sans',sans-serif"
BOLD = ' font-weight="bold"'
ADV = 0.64  # fallback advance, only used if PIL metrics are unavailable
_FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
try:
    from PIL import ImageFont
except Exception:  # pragma: no cover
    ImageFont = None


def text_mm(txt, fs_mm):
    """real rendered width of txt at fs_mm (font size in mm) using the same face"""
    if ImageFont is not None:
        f = ImageFont.truetype(_FONT_PATH, max(6, int(fs_mm * 12)))  # 12 px per mm scale
        w_px = f.getlength(txt)
        return w_px / 12.0
    return len(txt) * ADV * fs_mm


def defs():
    return f"""
<defs>
  <pattern id="halftone" width="3" height="3" patternUnits="userSpaceOnUse">
    <circle cx="1.2" cy="1.2" r="0.33" fill="{INK}" opacity="0.16"/>
  </pattern>
  <radialGradient id="scorch" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0%" stop-color="#1a0f0a" stop-opacity="0.92"/>
    <stop offset="55%" stop-color="{BURNT}" stop-opacity="0.55"/>
    <stop offset="100%" stop-color="{EMBER}" stop-opacity="0"/>
  </radialGradient>
</defs>"""


def scorch(x, y, r, flip=False):
    """The shared mark, 'scorch language': a flat charred corner whose size is the
    card's heat number, drawn as a torn wedge with an ember rim - no blur, so it
    still reads at real size."""
    sx = -1 if flip else 1
    p = [f'<g transform="translate({x},{y}) scale({sx},1)">']
    p.append(f'<path d="M0 0 L {-r*1.9:.1f} 0 L {-r*0.95:.1f} {-r*0.34:.1f} '
             f'L {-r*1.35:.1f} {-r*0.92:.1f} L {-r*0.45:.1f} {-r*0.72:.1f} '
             f'L {0} {-r*1.75:.1f} Z" fill="{INK}"/>')
    p.append(f'<path d="M0 0 L {-r*1.15:.1f} 0 L {-r*0.95:.1f} {-r*0.34:.1f} '
             f'L {-r*1.05:.1f} {-r*0.66:.1f} L {-r*0.45:.1f} {-r*0.72:.1f} '
             f'L {0} {-r*1.15:.1f} Z" fill="{BURNT}"/>')
    for i, (dx, dy) in enumerate([(-r*0.55, -r*0.3), (-r*0.8, -r*0.62), (-r*0.28, -r*0.62)]):
        p.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{r*0.11:.2f}" fill="{EMBER}"/>')
    p.append('</g>')
    return "".join(p)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
            f'viewBox="0 0 {w} {h}">{defs()}{body}</svg>')


def frame(w, h, bleed=3):
    """cream field + ink keyline at the trim line + bleed-safe margin"""
    tx, ty, tw, th = bleed, bleed, w - 2 * bleed, h - 2 * bleed
    return (f'<rect width="{w}" height="{h}" fill="{CREAM}"/>'
            f'<rect width="{w}" height="{h}" fill="url(#halftone)"/>'
            f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="3" '
            f'fill="none" stroke="{INK}" stroke-width="2.4"/>')


def header(w, title, heat=None, bleed=3):
    """shared title plate: name left, heat number in a burnt disc right"""
    avail = w - 2 * bleed - 4 - (22 if heat is not None else 0)
    fs = 7.6
    while fs > 2.5 and text_mm(title, fs) > avail:
        fs -= 0.2
    s = (f'<rect x="{bleed}" y="{bleed}" width="{w-2*bleed}" height="14" fill="{INK}"/>'
         f'<text x="{bleed+3.5}" y="{bleed+10.2}" font-family="{FONT}"{BOLD} font-size="{fs:.2f}" '
         f'letter-spacing="0.2" fill="{CREAM}">{title}</text>')
    if heat is not None:
        cx, cy = w - bleed - 11.5, bleed + 8.4
        s += (f'<circle cx="{cx}" cy="{cy}" r="7.6" fill="{BURNT}"/>'
              f'<circle cx="{cx}" cy="{cy}" r="7.6" fill="none" stroke="{CREAM}" stroke-width="1.4"/>'
              f'<text x="{cx}" y="{cy+4.6}" text-anchor="middle" font-family="{FONT}"{BOLD} '
              f'font-size="13" fill="{CREAM}">{heat}</text>')
    return s


def footer(w, h, line, bleed=3):
    avail = w - 2 * bleed - 8
    ls = 0.2
    fs = 4.3
    while fs > 1.8 and text_mm(line, fs) + ls * len(line) > avail:
        fs -= 0.1
    return (f'<rect x="{bleed}" y="{h-bleed-9}" width="{w-2*bleed}" height="9" fill="{SAGE}"/>'
            f'<text x="{w/2}" y="{h-bleed-3.2}" text-anchor="middle" font-family="{FONT2}"{BOLD} '
            f'font-size="{fs:.2f}" letter-spacing="0.2" fill="{CREAM}">{line}</text>')


# ---------------------------------------------------------------- artwork
def strawberry(cx, cy, s):
    """strawberry: body + seeds + leaf crown, flat vector, bold outline"""
    p = [f'<g transform="translate({cx},{cy}) scale({s})">']
    p.append(f'<path d="M0 -17 C 15 -17, 23 -4, 11 10 C 5 17, -5 17, -11 10 C -23 -4, -15 -17, 0 -17 Z" '
             f'fill="{BURNT}" stroke="{INK}" stroke-width="2.2"/>')
    for i, (dx, dy) in enumerate([(-7, -6), (1, -9), (8, -3), (-4, 2), (5, 5), (-1, 10), (-11, 4), (11, 7)]):
        p.append(f'<ellipse cx="{dx}" cy="{dy}" rx="1.15" ry="1.7" fill="{CREAM}" opacity="0.9"/>')
    p.append(f'<path d="M-16 -15 L -7 -14 L -10 -20 Z" fill="{SAGE}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<path d="M0 -19 L 0 -14 L -5 -18 Z M0 -19 L 0 -14 L 5 -18 Z" fill="{SAGE}" '
             f'stroke="{INK}" stroke-width="1.3"/>')
    p.append(f'<path d="M-2 -8 C -7 -5, -8 3, -3 8" fill="none" stroke="{CREAM}" stroke-width="1.5" '
             f'stroke-linecap="round" opacity="0.75"/>')
    p.append('</g>')
    return "".join(p)


def cat(cx, cy, s):
    """the bakery thief: ears, whiskers, one paw in the till"""
    p = [f'<g transform="translate({cx},{cy}) scale({s})">']
    p.append(f'<path d="M-20 -24 L -12 -34 L -5 -22 Z M20 -24 L 12 -34 L 5 -22 Z" fill="{INK}"/>')
    p.append(f'<path d="M-20 -22 C -22 -2, -14 12, 0 12 C 14 12, 22 -2, 20 -22 '
             f'C 12 -28, -12 -28, -20 -22 Z" fill="{SAGE}" stroke="{INK}" stroke-width="2"/>')
    p.append(f'<ellipse cx="-7.5" cy="-8" rx="4.4" ry="5.4" fill="{CREAM}"/>')
    p.append(f'<ellipse cx="7.5" cy="-8" rx="4.4" ry="5.4" fill="{CREAM}"/>')
    p.append(f'<ellipse cx="-7.5" cy="-7" rx="1.5" ry="3.4" fill="{INK}"/>')
    p.append(f'<ellipse cx="7.5" cy="-7" rx="1.5" ry="3.4" fill="{INK}"/>')
    p.append(f'<path d="M0 -2 L -2.4 1.4 L 2.4 1.4 Z" fill="{PINK}" stroke="{INK}" stroke-width="1"/>')
    p.append(f'<path d="M0 3 C 3 6, 6 5, 7 3 M0 3 C -3 6, -6 5, -7 3" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    p.append(f'<path d="M-13 -2 L -27 -5 M-13 2 L -26 4 M13 -2 L 27 -5 M13 2 L 26 4" '
             f'fill="none" stroke="{CREAM}" stroke-width="1.5" stroke-linecap="round"/>')
    p.append(f'<path d="M-20 30 L -4 14 L 12 30 Z" fill="{SAGE}" stroke="{INK}" stroke-width="1.8"/>')
    p.append(f'<path d="M18 24 C 18 15, 30 13, 34 20 C 37 26, 31 31, 24 30 C 21 29.5, 19 28, 18 24 Z" '
             f'fill="{EMBER}" stroke="{INK}" stroke-width="1.8"/>')
    p.append(f'<path d="M30 17 C 26 20, 27 24, 32 26 C 36 23, 33 18, 30 17 Z" fill="{CREAM}" opacity="0.85"/>')
    p.append(f'<path d="M22 21 L 25 23 M 26 19 L 28 22" stroke="{INK}" stroke-width="1.2"/>')
    p.append('</g>')
    return "".join(p)


def chef(cx, cy, s):
    """the chef: tall hat, moustache, one eyebrow up, torn apron"""
    p = [f'<g transform="translate({cx},{cy}) scale({s})">']
    p.append(f'<path d="M-18 -20 L -18 -30 C -24 -33, -19 -43, -10 -41 C -8 -48, 8 -48, 10 -41 '
             f'C 19 -43, 24 -33, 18 -30 L 18 -20 Z" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>')
    p.append(f'<rect x="-18" y="-21" width="36" height="5" fill="{BURNT}"/>')
    p.append(f'<path d="M-14 -16 C -14 -4, 14 -4, 14 -16 Z" fill="{EMBER}" stroke="{INK}" stroke-width="1.8"/>')
    p.append(f'<ellipse cx="-6" cy="-11" rx="2" ry="2.4" fill="{INK}"/>')
    p.append(f'<ellipse cx="6" cy="-11" rx="2" ry="2.4" fill="{INK}"/>')
    p.append(f'<path d="M-13 -18 C -9 -21, -3 -21, -1 -18 M 1 -18 C 3 -21, 9 -21, 13 -18" '
             f'fill="none" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<path d="M-17 34 C -20 18, -16 6, -8 2 L 8 2 C 16 6, 20 18, 17 34 Z" '
             f'fill="{CREAM}" stroke="{INK}" stroke-width="2"/>')
    p.append(f'<path d="M-7 4 L -6 34 M 0 4 L 1 34 M 7 4 L 6 34" stroke="{INK}" stroke-width="1.1" opacity="0.5"/>')
    p.append(f'<path d="M9 26 L 15 32 L 10 36 L 12 41" fill="none" stroke="{BURNT}" stroke-width="2"/>')
    p.append('</g>')
    return "".join(p)


def cake(cx, cy, s):
    """chocolate layer cake: three tiers, dripping glaze, cherry"""
    p = [f'<g transform="translate({cx},{cy}) scale({s})">']
    p.append(f'<rect x="-34" y="6" width="68" height="12" rx="2" fill="#4a2c1c" stroke="{INK}" stroke-width="1.8"/>')
    p.append(f'<rect x="-30" y="-8" width="60" height="14" rx="2" fill="#2f1b11" stroke="{INK}" stroke-width="1.8"/>')
    p.append(f'<path d="M-30 -8 C -22 0, -14 -8, -6 0 C 2 -8, 10 0, 18 -8 C 24 -3, 28 -8, 30 -8 L 30 -14 L -30 -14 Z" '
             f'fill="{BURNT}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<rect x="-24" y="-22" width="48" height="10" rx="2" fill="{CREAM}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<path d="M-24 -22 C -16 -14, -8 -22, 0 -14 C 8 -22, 16 -14, 24 -22 L 24 -26 L -24 -26 Z" '
             f'fill="#6b3a24" stroke="{INK}" stroke-width="1.4"/>')
    p.append(f'<circle cx="0" cy="-29" r="4.2" fill="{PINK}" stroke="{INK}" stroke-width="1.5"/>')
    p.append(f'<path d="M0 -33 C 2 -37, 6 -38, 8 -36" fill="none" stroke="{SAGE}" stroke-width="1.5"/>')
    p.append(f'<path d="M-34 18 L 34 18" stroke="{INK}" stroke-width="2"/>')
    p.append('</g>')
    return "".join(p)


def logo(x, y, w, accent=True):
    """wordmark ¡SE QUEMÓ! with a burnt accent — same lettering everywhere"""
    fs = w / 7.1
    return (f'<g transform="translate({x},{y})">'
            f'<text x="0" y="{fs*0.85}" font-family="{FONT}" font-size="{fs}" letter-spacing="-0.4" '
            f'fill="{INK}">¡SE QUEMÓ!</text>'
            + (f'<path d="M0 {fs*1.0} L {w*0.42} {fs*1.0} L {w*0.38} {fs*1.24} L {w*0.45} {fs*1.06} '
               f'L {w*0.9} {fs*1.06}" fill="none" stroke="{BURNT}" stroke-width="{fs*0.15}"/>' if accent else '')
            + '</g>')


# ---------------------------------------------------------------- pieces
def card_portrait(name, title, heat, art):
    w, h = 69, 94  # 63x88 + 3mm bleed
    b = frame(w, h)
    b += header(w, title, heat)
    b += art
    b += footer(w, h, f"{name.upper()} · {heat} HEAT")
    b += scorch(4, 16, 3.0 + heat * 0.9)
    return svg(w, h, b)


def card_dessert():
    w, h = 132, 94  # 126x88 + bleed
    b = frame(w, h)
    b += header(w, "CHOCOLATE CAKE")
    b += cake(40, 52, 1.28)
    b += (f'<text x="74" y="40" font-family="{FONT}" font-size="11.5" fill="{INK}">DOUBLE</text>'
          f'<text x="74" y="54" font-family="{FONT}" font-size="11.5" fill="{BURNT}">WIDTH</text>'
          f'<text x="74" y="66" font-family="{FONT2}" font-size="4.6" fill="{INK}">18 dessert cards</text>'
          f'<text x="74" y="74" font-family="{FONT2}" font-size="4.6" fill="{INK}">in every tin</text>')
    b += footer(w, h, "DESSERT · SHARE IT IF YOU DARE")
    b += scorch(5, 17, 6.2)
    return svg(w, h, b)


def card_back():
    w, h = 69, 94
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="3" fill="none" stroke="{CREAM}" stroke-width="1.6"/>'
    for i in range(0, 12):
        b += (f'<rect x="{6 + (i % 3) * 19}" y="{10 + (i // 3) * 19}" width="15" height="15" rx="2" '
              f'fill="none" stroke="{BURNT}" stroke-width="0.9" opacity="0.75"/>')
    b += (f'<circle cx="{w/2}" cy="{h/2}" r="17" fill="{CREAM}"/>'
          f'<text x="{w/2}" y="{h/2-1}" text-anchor="middle" font-family="{FONT}" font-size="7.2" '
          f'fill="{INK}">¡SE</text>'
          f'<text x="{w/2}" y="{h/2+8.5}" text-anchor="middle" font-family="{FONT}" font-size="7.2" '
          f'fill="{BURNT}">QUEMÓ!</text>')
    b += scorch(w - 4, 4, 5.4, flip=True)
    return svg(w, h, b)


def tin_lid():
    w, h = 143, 102
    b = f'<rect width="{w}" height="{h}" fill="{EMBER}"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#halftone)"/>'
    b += f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="4" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += logo(16, 22, 100)
    b += (f'<text x="18" y="60" font-family="{FONT2}" font-size="5.4" letter-spacing="1.2" '
          f'fill="{INK}">A BAKERY CARD GAME · 2–5 PLAYERS · AGES 8+</text>')
    b += cake(112, 74, 0.9)
    b += strawberry(38, 76, 0.78)
    b += (f'<text x="62" y="90" font-family="{FONT}" font-size="6.2" fill="{INK}">95 CARDS · JUNIOR MODE 6+</text>')
    b += scorch(w - 6, 7, 8.0, flip=True)
    return svg(w, h, b)


def tin_side(label, sub):
    w, h = 143, 45
    b = f'<rect width="{w}" height="{h}" fill="{BURNT}"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#halftone)"/>'
    b += (f'<text x="10" y="26" font-family="{FONT}" font-size="12" fill="{CREAM}">{label}</text>'
          f'<text x="10" y="37" font-family="{FONT2}" font-size="4.6" fill="{CREAM}">{sub}</text>')
    b += scorch(w - 4, h - 4, 5.2, flip=True)
    return svg(w, h, b)


def tin_base():
    w, h = 143, 102
    b = f'<rect width="{w}" height="{h}" fill="{SAGE}"/>'
    b += f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="4" fill="none" stroke="{CREAM}" stroke-width="1.2"/>'
    b += (f'<text x="{w/2}" y="{h/2}" text-anchor="middle" font-family="{FONT2}" font-size="6" '
          f'fill="{CREAM}">¡SE QUEMÓ! · 95 CARDS · MADE WITH A LITTLE TOO MUCH HEAT</text>')
    return svg(w, h, b)


def logo_piece():
    w, h = 143, 70
    b = f'<rect width="{w}" height="{h}" fill="none"/>'
    b += logo(6, 6, 130)
    return svg(w, h, b)


def write(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w") as f:
        f.write(content)
    return path


if __name__ == "__main__":
    files = {
        "A_ingredient_strawberry.svg": card_portrait("Strawberry", "STRAWBERRY", 3, strawberry(34.5, 49, 0.98)),
        "B_cat.svg": card_portrait("Bakery cat", "THE THIEF", 5, cat(34.5, 48, 0.74)),
        "C_chef.svg": card_portrait("Chef", "THE CHEF", 2, chef(34.5, 47, 0.68)),
        "D_dessert_cake.svg": card_dessert(),
        "E_card_back.svg": card_back(),
        "F_tin_lid.svg": tin_lid(),
        "F_tin_side_front.svg": tin_side("¡SE QUEMÓ!", "the tin that sells itself · 143 x 102 x 45 mm"),
        "F_tin_side_side.svg": tin_side("95 CARDS", "77 standard · 18 double-width dessert"),
        "F_tin_base.svg": tin_base(),
        "G_logo.svg": logo_piece(),
    }
    for n, c in files.items():
        print("wrote", write(n, c), len(c))
