"""Compose the profile banner from the portfolio's Forest Terminal artwork."""
import base64
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "assets" / "source"


def embedded(name):
    return base64.b64encode((source / name).read_bytes()).decode("ascii")


font = embedded("manrope-latin.woff2")
workspace = embedded("forest-terminal-workspace.webp")
sprite = embedded("running-duck-sprite.webp")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="350" viewBox="0 0 1280 350" role="img" aria-labelledby="title description">
<title id="title">hei</title>
<desc id="description">A glowing CRT and laptop in a tropical forest, with hei's duck running in front.</desc>
<defs>
  <style>
    @font-face {{ font-family: ProfileManrope; src: url(data:font/woff2;base64,{font}) format('woff2'); font-weight: 200 800; }}
    text {{ font-family: ProfileManrope, Arial, sans-serif; fill: #fff4dc; }}
  </style>
  <clipPath id="banner"><rect width="1280" height="350" rx="12"/></clipPath>
  <clipPath id="duck"><rect y="3.72" width="124" height="120.28"/></clipPath>
</defs>
<g clip-path="url(#banner)">
  <rect width="1280" height="350" fill="#101c37"/>
  <path d="M44 307H1236" stroke="#a8c2eb" opacity=".28"/>
  <image href="data:image/webp;base64,{workspace}" x="677" y="-4" width="542" height="430"/>
  <path d="M710 86V58H738M1206 86V58H1178M710 276V300H738M1206 276V300H1178" fill="none" stroke="#a8c2eb" stroke-width="2" opacity=".7"/>
  <path d="M738 296Q913 312 1168 290" fill="none" stroke="#a8c2eb" opacity=".6"/>
  <g transform="translate(884 233) scale(.56)" clip-path="url(#duck)">
    <image href="data:image/webp;base64,{sprite}" x="-124" width="372" height="248"/>
  </g>
  <text x="83" y="162" font-size="105" font-weight="800" letter-spacing="-8">hei</text>
  <path d="M262 72v44m-22-22h44m-38-16 32 32m-32 0 32-32" fill="none" stroke="#d7ed91" stroke-width="4" stroke-linecap="round"/>
  <text x="86" y="226" font-size="36" font-weight="650" letter-spacing="-1.4">Keep asking. Keep moving.</text>
  <path d="M87 256H392" stroke="#214ce8" stroke-width="6"/>
  <path d="M87 263H315" stroke="#a8c2eb" stroke-width="4"/>
  <path d="M87 269H236" stroke="#d7ed91" stroke-width="3"/>
</g>
</svg>
'''
(root / "assets" / "profile-hero.svg").write_text(svg, encoding="utf-8")
