"""Render a 13-slide, brand-facing pitch deck as one self-contained HTML file.

Open it in a browser and present, or print to PDF (one slide per page).
"""

from __future__ import annotations

import html
from collections import defaultdict
from datetime import date

from .config import Agency
from .render import confirmed, reach_line

GROUP_BLURBS = {
    "Coding and agents": "Technical explainers who can break down how a product works",
    "AI discovery": "The people who cover models and tools first",
    "Practical crossovers": "Workflows, experiments, AI applied to other fields",
}

CSS = """
@page{size:1600px 900px;margin:0}
*{box-sizing:border-box;margin:0}
:root{--ink:#16141f;--mute:#6b6880;--line:#e9e6f2;--v:#6b4cf6;--vs:#f2effd;--o:#e8643a}
html{scroll-snap-type:y mandatory;background:#2a2838}
body{font:24px/1.45 Inter,system-ui,sans-serif;color:var(--ink)}
.s{width:1600px;height:900px;margin:24px auto;background:#fff;position:relative;overflow:hidden;padding:90px 110px 110px;display:flex;flex-direction:column;justify-content:center;scroll-snap-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)}
.s.dark{background:var(--ink);color:#fff}
.s::before{content:'';position:absolute;left:0;top:0;right:0;height:10px;background:linear-gradient(90deg,var(--v),var(--o))}
.cover h1{font-size:190px;position:relative;z-index:1}
.cover .k,.cover .tag,.cover .stats,.cover .lead{position:relative;z-index:1}
.cover .orb{position:absolute;right:-160px;top:-160px;width:720px;height:720px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff9a6e,var(--o) 45%,var(--v) 100%);opacity:.92}
.cover .stats{display:flex;gap:56px;margin-top:64px}
.cover .stats div{font:800 64px 'Bodoni Moda',Georgia,serif;line-height:1}
.cover .stats small{display:block;font:600 18px Inter;color:var(--mute);letter-spacing:.06em;text-transform:uppercase;margin-top:10px}
.n{position:absolute;right:56px;bottom:40px;font:600 16px Inter;color:var(--mute)}
.brand{position:absolute;left:110px;bottom:40px;font:700 16px Inter;color:var(--mute);letter-spacing:.04em}
.k{font:700 18px Inter;letter-spacing:.08em;text-transform:uppercase;color:var(--v);margin-bottom:22px}
h1{font:800 120px/0.98 'Bodoni Moda',Georgia,serif;letter-spacing:-.01em}
h2{font:800 68px/1.04 'Bodoni Moda',Georgia,serif;margin-bottom:38px;max-width:1250px}
.o{color:var(--o)}
.tag{font:italic 40px 'EB Garamond',Georgia,serif;color:var(--o);margin-top:26px;letter-spacing:.03em}
.lead{font-size:30px;max-width:1150px;color:#3a3750}
.dark .lead{color:#c9c5df}
.dark h3{color:#fff}.dark .k{color:#a996ff}.dark .n,.dark .brand{color:#8e8aa8}
.grid{display:grid;gap:22px}
.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:1fr 1fr 1fr 1fr}
.card{border:1px solid var(--line);border-radius:20px;padding:28px 30px;background:#fff}
.card h3{font:800 30px Inter;margin-bottom:10px}
.card p{color:var(--mute);font-size:22px}
.card .big{font:800 64px 'Bodoni Moda',Georgia,serif;color:var(--v);line-height:1}
.pill{display:inline-block;background:var(--vs);color:#3c2bb0;border-radius:999px;padding:6px 14px;font:600 18px Inter;margin:6px 6px 0 0}
.huge{font:800 230px/0.9 'Bodoni Moda',Georgia,serif;color:var(--o)}
.note{font:20px/1.5 ui-monospace,Menlo,monospace;color:var(--mute);border-left:4px solid var(--v);padding:8px 0 8px 20px;margin-top:34px;max-width:1200px}
.step{display:flex;gap:22px;align-items:flex-start}
.step b{flex:none;width:52px;height:52px;border-radius:50%;background:var(--v);color:#fff;display:grid;place-items:center;font:800 24px Inter}
table{border-collapse:collapse;width:100%;font-size:24px}
th,td{text-align:left;padding:18px 20px;border-bottom:1px solid var(--line)}
th{font:700 18px Inter;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.ph{border:2px dashed var(--line);border-radius:20px;height:420px;display:grid;place-items:center;color:var(--mute);font-size:22px;text-align:center;padding:30px}
.cta{display:inline-block;margin-top:40px;background:var(--o);color:#fff;border-radius:16px;padding:22px 34px;font:800 30px Inter}
ul.clean{list-style:none;padding:0}ul.clean li{padding:16px 0;border-bottom:1px solid var(--line);font-size:28px}
ul.clean li::before{content:"✓";color:var(--v);font-weight:800;margin-right:18px}
@media print{html{background:#fff}.s{margin:0;box-shadow:none;page-break-after:always}}
@media (max-width:1660px){.s{zoom:calc(100vw / 1700px)}}
"""


def _e(s: object) -> str:
    return html.escape(str(s))


def _slide(i: int, agency: Agency, inner: str, dark: bool = False, cls: str = "") -> str:
    return (
        f'<section class="s{" dark" if dark else ""}{" " + cls if cls else ""}" id="slide-{i}">{inner}'
        f'<div class="brand">{_e(agency.name.upper())}</div><div class="n">{i:02d} / 13</div></section>'
    )


def render_deck(agency: Agency, today: date | None = None) -> str:
    today = today or date.today()
    on = confirmed(agency)
    groups: dict[str, list] = defaultdict(list)
    for c in on:
        groups[c.group].append(c)
    total = sum(c.followers for c in on)
    reach_big = f"~{total / 1_000_000:.1f}M" if total >= 1_000_000 else f"~{total / 1000:,.0f}K"

    s = []
    s.append(_slide(1, agency, f"""
<div class="orb"></div>
<div class="k">{_e(today.strftime('%B %Y'))} · creator partnerships</div>
<h1>{_e(agency.name)}</h1>
<p class="tag">{_e(agency.positioning)}</p>
<div class="stats"><div>{len(on)}<small>creators</small></div><div>{len(groups)}<small>creator groups</small></div><div>{_e(reach_big)}<small>gross followers</small></div></div>
<p class="lead" style="margin-top:56px">One brief · one contact: {_e(agency.operator)}</p>""", cls="cover"))

    s.append(_slide(2, agency, f"""
<div class="k">Positioning</div>
<h2>Creator campaigns for <span class="o">{_e(agency.niche)}</span>.</h2>
<p class="lead">One team that books the right voices, writes one brief, gets every post approved and reports what it did. You talk to one person, not {len(on)}.</p>"""))

    s.append(_slide(3, agency, """
<div class="k">The problem</div>
<h2>Booking creators one by one is <span class="o">slow and inconsistent</span>.</h2>
<div class="grid g3">
<div class="card"><h3>Ten DMs</h3><p>Every creator has their own rate, schedule and inbox.</p></div>
<div class="card"><h3>Ten briefs</h3><p>The message drifts from post to post.</p></div>
<div class="card"><h3>No report</h3><p>Views get summed, nobody knows what actually worked.</p></div>
</div>""", dark=False))

    cards = "".join(
        f'<div class="card"><div class="big">{len(cs)}</div><h3 style="margin-top:12px">{_e(g)}</h3>'
        f'<p>{"".join(f"<span class=pill>{_e(c.handle)}</span>" for c in cs)}</p></div>'
        for g, cs in groups.items()
    )
    s.append(_slide(4, agency, f"""
<div class="k">Roster</div>
<h2>{len(on)} creators, grouped by what they make.</h2>
<div class="grid g3">{cards}</div>"""))

    rows = "".join(
        f"<tr><td><b>{_e(g)}</b></td><td>{_e(GROUP_BLURBS.get(g, cs[0].posts_about))}</td><td style='text-align:right'><b>{len(cs)}</b></td></tr>"
        for g, cs in groups.items()
    )
    s.append(_slide(5, agency, f"""
<div class="k">Creator fit</div>
<h2>Creator fit <span class="o">before</span> follower count.</h2>
<table><tr><th>Group</th><th>What they're good at</th><th style="text-align:right">Creators</th></tr>{rows}</table>
<p class="lead" style="margin-top:34px">The right voice for the product beats the biggest number on the slide.</p>"""))

    s.append(_slide(6, agency, f"""
<div class="k">Reach</div>
<div class="huge">{_e(reach_big)}</div>
<p class="lead" style="margin-top:20px">gross followers across {len(on)} handles</p>
<div class="note" style="color:#c9c5df">{_e(reach_line(agency))}</div>""", dark=True))

    s.append(_slide(7, agency, """
<div class="k">Examples</div>
<h2>What our posts look like.</h2>
<div class="grid g3">
<div class="ph">Add a past post<br>from group 1</div>
<div class="ph">Add a past post<br>from group 2</div>
<div class="ph">Add a past post<br>from group 3</div>
</div>"""))

    s.append(_slide(8, agency, """
<div class="k">The pilot</div>
<h2>One product. A few creators. <span class="o">One call to action.</span></h2>
<div class="grid g4">
<div class="card"><h3>Build</h3><p>A creator demonstrates the working output</p></div>
<div class="card"><h3>Explain</h3><p>A technical voice breaks down the workflow</p></div>
<div class="card"><h3>Apply</h3><p>A practical voice shows a relevant use case</p></div>
<div class="card"><h3>Reflect</h3><p>A creator shares an honest product-use take</p></div>
</div>
<p class="lead" style="margin-top:34px">Creator mix agreed before booking.</p>"""))

    s.append(_slide(9, agency, """
<div class="k">Process</div>
<h2>Nothing goes live without your approval.</h2>
<div class="grid g2" style="gap:34px 60px">
<div class="step"><b>1</b><div><h3 style="font:800 30px Inter">Confirm</h3><p class="lead" style="font-size:24px">Product and creator fit, conflicts, rights, schedule</p></div></div>
<div class="step"><b>2</b><div><h3 style="font:800 30px Inter">Create</h3><p class="lead" style="font-size:24px">One written brief, creator-authored drafts from real use</p></div></div>
<div class="step"><b>3</b><div><h3 style="font:800 30px Inter">Approve</h3><p class="lead" style="font-size:24px">Written sign-off, one consolidated revision</p></div></div>
<div class="step"><b>4</b><div><h3 style="font:800 30px Inter">Report</h3><p class="lead" style="font-size:24px">Tracked links, live URLs, pulse and final readout</p></div></div>
</div>
<p class="tag" style="font-size:34px;margin-top:44px">Silence is not approval.</p>""", dark=True))

    s.append(_slide(10, agency, """
<div class="k">Measurement</div>
<h2>Three layers, reported separately.</h2>
<table>
<tr><th>Layer</th><th>What gets measured</th><th>The rule</th></tr>
<tr><td><b>Attention</b></td><td>Views and engagement per post</td><td>Summed views are not unique people</td></tr>
<tr><td><b>Traffic</b></td><td>Tracked visits per creator</td><td>Creator-specific links</td></tr>
<tr><td><b>Activation</b></td><td>One event you pick</td><td>You supply the data</td></tr>
</table>"""))

    s.append(_slide(11, agency, """
<div class="k">Boundaries</div>
<h2>Paid content, done properly.</h2>
<ul class="clean">
<li>Native paid partnership labels on every sponsored post</li>
<li>Claims we can back up, nothing else</li>
<li>No fake testimonials, no bought engagement</li>
<li>Regulated categories only once platform, product and region are cleared</li>
</ul>"""))

    pk = agency.packages or []
    pcards = "".join(
        f'<div class="card"><h3>{_e(p.name)}</h3><p style="margin-bottom:18px">{_e(p.includes)}</p>'
        f'<span class="pill">{p.creators} creators</span>'
        + (f'<p style="margin-top:18px;font:800 34px Inter;color:var(--ink)">{_e(p.price)}</p>' if p.price.strip("$ /month") else "")
        + "</div>"
        for p in pk
    )
    s.append(_slide(12, agency, f"""
<div class="k">Scope and packages</div>
<h2>Pick a box, not a negotiation.</h2>
<div class="grid g3">{pcards}</div>"""))

    s.append(_slide(13, agency, f"""
<div class="k">Next step</div>
<h1 style="font-size:104px">Let's book a <span class="o">pilot</span>.</h1>
<p class="lead" style="margin-top:34px">One product, a few creators, one call to action. We send a one-page concept first.</p>
<div class="cta">{_e(agency.operator)}</div>""", dark=True))

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_e(agency.name)}: creator partnerships deck</title>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,500;6..96,800&family=EB+Garamond:ital@1&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{''.join(s)}
<script>
document.addEventListener('keydown',e=>{{
  const s=[...document.querySelectorAll('.s')],y=innerHeight/2;
  let i=s.findIndex(x=>x.getBoundingClientRect().bottom>y);
  if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){{e.preventDefault();s[Math.min(i+1,s.length-1)].scrollIntoView({{behavior:'smooth',block:'center'}})}}
  if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){{e.preventDefault();s[Math.max(i-1,0)].scrollIntoView({{behavior:'smooth',block:'center'}})}}
}});
</script>
</body></html>
"""
