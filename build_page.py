"""Build the presentation page: every piece plus the whole set together.

The page embeds the SVGs inline so it opens with no login and no external
assets, and it lists the design statement and the tool notes the task asks for.
"""
import os
import glob
import json

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "svg")
OUT = os.path.join(HERE, "page")
os.makedirs(OUT, exist_ok=True)

ORDER = [
    ("F_tin_lid.svg", "The tin lid, 143 x 102 mm. The whole system in one object: "
                      "the wordmark, the burnt corner and the oven that keeps going out."),
    ("F_tin_side_front.svg", "Tin side, 143 x 45 mm (front)."),
    ("F_tin_side_side.svg", "Tin side, 143 x 45 mm (card count side)."),
    ("F_tin_base.svg", "Tin base, 143 x 102 mm."),
    ("A_ingredient_strawberry.svg", "A. Ingredient card - strawberry, heat 3, 63 x 88 mm."),
    ("B_cat.svg", "B. Cat card - the bakery thief, heat 5, 63 x 88 mm."),
    ("C_chef.svg", "C. Chef card - the one in charge, heat 2, 63 x 88 mm."),
    ("D_dessert_cake.svg", "D. Dessert card - chocolate cake, 126 x 88 mm, double width."),
    ("E_card_back.svg", "E. Card back, 63 x 88 mm."),
    ("G_logo.svg", "G. The wordmark on its own (vector, used on the lid)."),
]


def inline(name):
    with open(os.path.join(SVG, name)) as f:
        return f.read()


def strip_root(svg):
    """drop width/height so the SVG scales inside the page"""
    i = svg.find(">")
    head = svg[:i]
    head = head.replace(' width="', ' data-w="').replace(' height="', ' data-h="')
    return head + ' class="piece" ' + svg[i + 1:] if False else head + svg[i:]


def main():
    with open(os.path.join(HERE, "notes.json")) as f:
        notes = json.load(f)

    parts = []
    for name, cap in ORDER:
        parts.append(f'<figure>{inline(name)}<figcaption>{cap}</figcaption></figure>')

    set_row = "".join(f'<div class="mini">{inline(n)}</div>' for n, _ in ORDER)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>¡SE QUEMÓ! - card game art system</title>
<style>
  :root {{ --ink:#231a16; --cream:#f6ecd9; --burnt:#c8442a; --ember:#e8912b; --sage:#2f4739; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--cream); color:var(--ink);
         font-family: "DejaVu Sans", "Helvetica Neue", Arial, sans-serif; }}
  header {{ background:var(--ink); color:var(--cream); padding:48px 6vw 40px; }}
  header h1 {{ margin:0 0 10px; font-size: clamp(34px, 6vw, 72px); letter-spacing:-1px; }}
  header p {{ margin:0; max-width: 720px; line-height:1.5; color:#e8d9bf; }}
  main {{ padding: 36px 6vw 80px; }}
  h2 {{ font-size:26px; margin:56px 0 18px; }}
  .grid {{ display:grid; gap:28px; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); align-items:start; }}
  figure {{ margin:0; }}
  figure svg {{ width:100%; height:auto; display:block; box-shadow:0 2px 0 rgba(35,26,22,.25); }}
  figcaption {{ font-size:13px; line-height:1.45; margin-top:10px; color:#5a4a40; }}
  .set {{ display:flex; flex-wrap:wrap; gap:18px; align-items:flex-end;
          background:#efe0c6; padding:26px; border-radius:10px; }}
  .mini svg {{ height: 250px; width:auto; display:block; }}
  .notes {{ max-width:820px; line-height:1.65; }}
  .notes h3 {{ font-size:18px; margin:28px 0 8px; }}
  code {{ background:#efe0c6; padding:1px 5px; border-radius:3px; font-size:.92em; }}
  .pal {{ display:flex; gap:10px; flex-wrap:wrap; margin:14px 0 0; }}
  .sw {{ width:110px; font-size:12px; }}
  .sw i {{ display:block; height:54px; border-radius:6px; margin-bottom:6px; border:1px solid rgba(0,0,0,.15); }}
</style>
</head>
<body>
<header>
  <h1>¡SE QUEMÓ!</h1>
  <p>{notes["tagline"]}</p>
</header>
<main>
  <h2>The system</h2>
  <div class="grid">
    {parts[0]}
    {parts[4]}
    {parts[5]}
  </div>

  <h2>The tin, all six faces</h2>
  <div class="grid">
    {parts[1]}
    {parts[2]}
    {parts[3]}
  </div>

  <h2>The cards</h2>
  <div class="grid">
    {parts[6]}
    {parts[7]}
    {parts[8]}
  </div>

  <h2>The whole set together</h2>
  <div class="set">{set_row}</div>

  <h2>Wordmark on its own</h2>
  <div class="grid">{parts[9]}</div>

  <h2>Design statement</h2>
  <div class="notes">{notes["statement"]}</div>

  <h2>How it was made</h2>
  <div class="notes">{notes["notes"]}</div>

  <h2>Palette</h2>
  <div class="pal">
    <div class="sw"><i style="background:#231a16"></i>#231a16 ink</div>
    <div class="sw"><i style="background:#f6ecd9"></i>#f6ecd9 cream</div>
    <div class="sw"><i style="background:#c8442a"></i>#c8442a burnt</div>
    <div class="sw"><i style="background:#e8912b"></i>#e8912b ember</div>
    <div class="sw"><i style="background:#2f4739"></i>#2f4739 sage</div>
    <div class="sw"><i style="background:#e05a6d"></i>#e05a6d icing</div>
  </div>
</main>
</body>
</html>
"""
    path = os.path.join(OUT, "index.html")
    with open(path, "w") as f:
        f.write(html)
    print("wrote", path, os.path.getsize(path))


if __name__ == "__main__":
    main()
