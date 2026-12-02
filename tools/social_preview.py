#!/usr/bin/env python3
"""social_preview.py - docs/social_preview.svg (1280 x 640) around docs/layout.png
   (tools/layout_png.py ../local_build/gds/tt_um_pettit_adpcm.gds ../docs/layout.png).
   rsvg-convert -w 1280 docs/social_preview.svg -o docs/social_preview.png"""
import base64
import math
import os
import random

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
img = base64.b64encode(open(os.path.join(DOCS, "layout.png"), "rb").read()).decode()

random.seed(1965)
hexrows = ["".join(random.choice("0123456789ABC") for _ in range(26)) for _ in range(5)]
codes = "".join('<text x="72" y="%d">%s</text>' % (466 + 23 * i, r) for i, r in enumerate(hexrows))

# the waveform: bars about the middle line, a few beating tones
bars = []
n = 100
for i in range(n):
    t = i / n
    a = 0.30 + 0.25 * math.sin(2 * math.pi * (1.3 * t + 0.1)) ** 2 + 0.30 * abs(math.sin(2 * math.pi * 3.1 * t)) * (0.4 + 0.6 * t)
    a *= 0.55 + 0.45 * random.random()
    h = max(8, 120 * min(a, 1.0))
    x = 470 + i * 7.7
    op = min(1.0, 0.18 + i / 22.0)
    bars.append('<rect x="%.1f" y="%.1f" width="4.6" height="%.1f" rx="2.3" fill="url(#wave)" opacity="%.2f"/>' % (x, 510 - h / 2, h, op))

W, H = 422, 186            # the layout, 151.20 x 66.64 um
X, Y = 796, 112
svg = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="640" viewBox="0 0 1280 640">
<defs>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#141c33" stroke-width="1"/></pattern>
  <radialGradient id="glowR" cx="78%%" cy="34%%" r="42%%"><stop offset="0" stop-color="#1c2f6e" stop-opacity=".75"/><stop offset="1" stop-color="#070a14" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB" cx="0%%" cy="100%%" r="45%%"><stop offset="0" stop-color="#3a1436" stop-opacity=".6"/><stop offset="1" stop-color="#070a14" stop-opacity="0"/></radialGradient>
  <linearGradient id="title" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#cfe0ff"/><stop offset="1" stop-color="#e9b8ff"/></linearGradient>
  <linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="470" x2="1240"><stop offset="0" stop-color="#4f6bd8"/><stop offset=".55" stop-color="#8f8bff"/><stop offset="1" stop-color="#ff7ad9"/></linearGradient>
  <linearGradient id="fade" x1="0" x2="1"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="codefade"><rect x="60" y="440" width="350" height="130" fill="url(#fade)"/></mask>
  <style>.s{font-family:'Helvetica Neue',Helvetica,Arial,sans-serif} .m{font-family:Menlo,'SF Mono',Monaco,monospace} .b{font-weight:bold}</style>
</defs>
<rect width="1280" height="640" fill="#070a14"/>
<rect width="1280" height="640" fill="url(#grid)" opacity=".6"/>
<rect width="1280" height="640" fill="url(#glowR)"/>
<rect width="1280" height="640" fill="url(#glowB)"/>

<text x="72" y="80" class="m b" font-size="17" fill="#8fb4ff" letter-spacing="3.5">TINY TAPEOUT · GF180 MICRO TILE</text>
<text x="70" y="192" class="s b" font-size="98" fill="url(#title)" letter-spacing="-2">Micro ADPCM</text>
<text x="72" y="250" class="s" font-size="27" fill="#d5dcec">Streaming audio decoder in <tspan class="b" fill="#ffffff">151×67 µm</tspan> of silicon</text>

<g class="m b" font-size="16">
  <rect x="72" y="290" width="156" height="40" rx="9" fill="#101a33" stroke="#2a3a66"/><text x="86" y="316" xml:space="preserve"><tspan fill="#8fb4ff">58</tspan><tspan fill="#eef2ff"> flip-flops</tspan></text>
  <rect x="238" y="290" width="148" height="40" rx="9" fill="#101a33" stroke="#2a3a66"/><text x="252" y="316" xml:space="preserve"><tspan fill="#8fb4ff">1</tspan><tspan fill="#eef2ff"> full adder</tspan></text>
  <rect x="396" y="290" width="168" height="40" rx="9" fill="#101a33" stroke="#2a3a66"/><text x="410" y="316" xml:space="preserve"><tspan fill="#8fb4ff">4-bit</tspan><tspan fill="#eef2ff"> codes in</tspan></text>
  <rect x="574" y="290" width="158" height="40" rx="9" fill="#101a33" stroke="#2a3a66"/><text x="588" y="316" xml:space="preserve"><tspan fill="#8fb4ff">1 MHz</tspan><tspan fill="#eef2ff"> PWM out</tspan></text>
</g>

<rect x="%(fx)d" y="%(fy)d" width="%(fw)d" height="%(fh)d" rx="18" fill="#141d38" stroke="#2c3d70" stroke-width="2"/>
<rect x="%(bx)d" y="%(by)d" width="%(bw)d" height="%(bh)d" rx="6" fill="#05070f"/>
<image x="%(x)d" y="%(y)d" width="%(w)d" height="%(h)d" preserveAspectRatio="none" xlink:href="data:image/png;base64,%(img)s"/>
<text x="%(cx)d" y="%(cy)d" class="m" font-size="15" text-anchor="middle" xml:space="preserve"><tspan class="b" fill="#c9d6ff">the whole design</tspan><tspan fill="#7c88a3"> · 151.20 × 66.64 µm</tspan></text>

<g class="m b" font-size="18" fill="#7fa0f0" letter-spacing="2.5" mask="url(#codefade)">%(codes)s</g>
%(bars)s

<text x="72" y="611" class="m b" font-size="15" fill="#c3cde0">github.com/kdp1965/ttgf26e-um-pettit-adpcm</text>
<text x="1208" y="611" class="m" font-size="15" text-anchor="end" xml:space="preserve"><tspan fill="#7c88a3">play it in the browser: </tspan><tspan class="b" fill="#e6ecff">kdp1965.github.io/uadpcm-player</tspan></text>
</svg>
""" % dict(img=img, codes=codes, bars="".join(bars), x=X, y=Y, w=W, h=H, fx=X - 22, fy=Y - 22, fw=W + 44, fh=H + 44,
           bx=X - 8, by=Y - 8, bw=W + 16, bh=H + 16, cx=X + W // 2, cy=Y + H + 56)
open(os.path.join(DOCS, "social_preview.svg"), "w").write(svg)
