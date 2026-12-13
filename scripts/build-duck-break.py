"""Build the optional duck break from the portfolio's original six-frame sprite."""
import base64
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"
sprite = base64.b64encode((assets / "source/running-duck-sprite.webp").read_bytes()).decode()
foreground = f"""
    <g clip-path="url(#pose)">
      <image class="sprite" href="data:image/webp;base64,{sprite}" width="372" height="248" />
    </g>
"""
drawing = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="166" viewBox="0 0 1040 166" role="img" aria-labelledby="title">
<title id="title">The running duck crosses a forest track and stops. A still pose is shown with reduced motion.</title>
<defs>
  <clipPath id="frame"><rect width="1040" height="166" rx="10"/></clipPath>
  <clipPath id="pose"><rect y="3.72" width="124" height="120.28"/></clipPath>
  <pattern id="ticks" width="32" height="12" patternUnits="userSpaceOnUse"><path d="M1 12V4" stroke="#a8c2eb" stroke-width="2"/></pattern>
</defs>
<style>
  .runner {{ transform: translateX(820px); }}
  .sprite {{ transform: translateX(-124px); }}
  @media (prefers-reduced-motion: no-preference) {{
    .runner {{ animation: traverse 4.8s cubic-bezier(.15,.5,.75,.95) both; }}
    .sprite {{ animation: stride .55s steps(1,end) 8; }}
  }}
  @keyframes traverse {{ from {{ transform: translateX(55px); }} to {{ transform: translateX(820px); }} }}
  @keyframes stride {{
    0% {{ transform: translate(0,0); }}
    16.666% {{ transform: translate(-124px,0); }}
    33.333% {{ transform: translate(-248px,0); }}
    50% {{ transform: translate(0,-124px); }}
    66.666% {{ transform: translate(-124px,-124px); }}
    83.333% {{ transform: translate(-248px,-124px); }}
  }}
</style>
<g clip-path="url(#frame)">
  <rect width="1040" height="166" fill="#101c37"/>
  <path d="M24 100l95-33 63 19 53-19 73 24 75-37 65 26 85-12 79 21 62-32 89 37 91-30 87 29 75-21v52H24z" fill="#18376b"/>
  <path d="M32 112H1008M32 144H1008" stroke="#a8c2eb" stroke-width="2"/>
  <rect x="32" y="114" width="976" height="12" fill="url(#ticks)" opacity=".6"/>
  <path d="M878 129h130v5H878z" fill="#214ce8"/><path d="M907 135h101v4H907z" fill="#d7ed91"/>
  <g class="runner"><g transform="translate(0 23) scale(.74)">{foreground}</g></g>
</g>
</svg>
"""
(assets / "profile-work" / "duck-break.svg").write_text(drawing, encoding="utf-8")

# GitHub selects a static source using the host document's motion preference.
style_start = drawing.index("<style>")
style_end = drawing.index("</style>", style_start) + len("</style>")
still = drawing[:style_start] + '<style>.runner { transform: translateX(820px); } .sprite { transform: translateX(-124px); }</style>' + drawing[style_end:]
(assets / "profile-work" / "duck-break-still.svg").write_text(still, encoding="utf-8")
