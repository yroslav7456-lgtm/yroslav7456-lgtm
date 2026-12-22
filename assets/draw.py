"""Draws the animated SVGs of the profile README: python assets/draw.py <profile folder>."""
import math
import random
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) / 'assets'
OUT.mkdir(exist_ok=True)
random.seed(7)

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "Consolas, 'SFMono-Regular', Menlo, 'Liberation Mono', monospace"


def hedgehog(scale=1.0):
    """A hedgehog facing right, feet at y=0, nose near x=+50."""
    spikes = []
    n = 13
    for i in range(n + 1):
        a = math.pi * (1.05 - 1.1 * i / n)
        r = 30
        spikes.append((math.cos(a) * r * 1.25 - 6, -24 - math.sin(a) * r * 0.9))
        if i < n:
            a2 = math.pi * (1.05 - 1.1 * (i + .5) / n)
            spikes.append((math.cos(a2) * 46 * 1.2 - 6, -24 - math.sin(a2) * 46 * 0.85))
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in spikes)
    legs = ''
    for k, (x, d) in enumerate(((-24, 0), (-8, .15), (12, .3), (28, .45))):
        legs += (f'<rect x="{x - 4}" y="-8" width="8" height="10" rx="4" fill="#5b4330">'
                 f'<animateTransform attributeName="transform" type="rotate" values="-25 {x} -8;25 {x} -8;-25 {x} -8" '
                 f'dur=".35s" begin="-{d}s" repeatCount="indefinite"/></rect>')
    return f'''<g transform="scale({scale})">
  <ellipse cx="4" cy="2" rx="44" ry="6" fill="#000" opacity=".35"/>
  {legs}
  <polygon points="{pts}" fill="#6b5137" stroke="#3e2e1f" stroke-width="2" stroke-linejoin="round"/>
  <ellipse cx="-4" cy="-22" rx="38" ry="20" fill="#8a6a4a"/>
  <path d="M -30 -34 l 6 -8 M -16 -40 l 5 -9 M 0 -42 l 4 -9 M 14 -40 l 3 -8" stroke="#d8c3a5" stroke-width="2" stroke-linecap="round" opacity=".7"/>
  <ellipse cx="30" cy="-16" rx="20" ry="15" fill="#f3e2c7"/>
  <circle cx="22" cy="-31" r="7" fill="#c99a7c"/><circle cx="22" cy="-31" r="3.5" fill="#8a5d47"/>
  <circle cx="35" cy="-21" r="3.4" fill="#111"/>
  <circle cx="36" cy="-22.2" r="1" fill="#fff"/>
  <circle cx="50" cy="-15" r="4.5" fill="#1b1b1b"/>
  <ellipse cx="38" cy="-10" rx="4" ry="2.2" fill="#e9a3a0" opacity=".6"/>
</g>'''


def header():
    W, H = 1000, 280
    stars = ''
    for _ in range(70):
        x, y = random.uniform(0, W), random.uniform(0, 150)
        r = random.choice((0.8, 1, 1.2, 1.6))
        d = random.uniform(2, 5)
        b = random.uniform(0, 5)
        stars += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff">'
                  f'<animate attributeName="opacity" values=".15;1;.15" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/></circle>')
    flies = ''
    for i in range(9):
        x, y = random.uniform(40, W - 40), random.uniform(170, 240)
        d = random.uniform(5, 9)
        dx, dy = random.uniform(-40, 40), random.uniform(-25, 10)
        flies += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.4" fill="#f5e27a" filter="url(#glow)">'
                  f'<animate attributeName="opacity" values="0;1;.2;1;0" dur="{d:.1f}s" begin="-{i}s" repeatCount="indefinite"/>'
                  f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx:.0f} {dy:.0f};0 0" dur="{d * 1.6:.1f}s" begin="-{i}s" repeatCount="indefinite"/></circle>')
    grass = ''
    for i in range(140):
        x = i * W / 140 + random.uniform(-3, 3)
        h = random.uniform(10, 26)
        c = random.choice(('#1f5a32', '#2a6e3c', '#174a29', '#2f7d45'))
        d = random.uniform(2, 3.5)
        grass += (f'<path d="M {x:.1f} {H} q 2 -{h / 2:.0f} {random.uniform(-4, 4):.1f} -{h:.0f}" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round">'
                  f'<animateTransform attributeName="transform" type="rotate" values="-4 {x:.0f} {H};4 {x:.0f} {H};-4 {x:.0f} {H}" dur="{d:.1f}s" begin="-{random.uniform(0, 3):.1f}s" repeatCount="indefinite"/></path>')
    sub = 'Minecraft developer  ·  building Harmoniya Pokemons'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b18"/><stop offset=".7" stop-color="#132a3a"/><stop offset="1" stop-color="#1d3d36"/></linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#7ee787"/><stop offset=".5" stop-color="#f5e27a"/><stop offset="1" stop-color="#7ee787"/>
    <animate attributeName="x1" values="-1;1" dur="6s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
  <clipPath id="typing"><rect x="0" y="0" width="0" height="{H}">
    <animate attributeName="width" values="0;{W};{W};0" keyTimes="0;.35;.9;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars}
<circle cx="860" cy="62" r="26" fill="#f3efd8" opacity=".9"/><circle cx="872" cy="54" r="24" fill="#0b1324"/>
<circle cx="860" cy="62" r="40" fill="#f3efd8" opacity=".08" filter="url(#soft)"/>
<path d="M0 205 C 120 170 230 190 330 178 S 560 150 680 176 S 900 160 1000 184 V {H} H 0 Z" fill="#14302a"/>
<path d="M0 226 C 160 205 300 222 470 210 S 780 200 1000 218 V {H} H 0 Z" fill="#183b2c"/>
<text x="500" y="112" text-anchor="middle" font-family="{SANS}" font-size="78" font-weight="800" letter-spacing="6" fill="url(#name)" filter="url(#glow)">korgy</text>
<g clip-path="url(#typing)"><text x="500" y="152" text-anchor="middle" font-family="{MONO}" font-size="19" fill="#c9d1d9">{sub}</text></g>
{flies}
<g>
  <animateTransform attributeName="transform" type="translate" values="-90 258;1090 258" dur="11s" repeatCount="indefinite"/>
  <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur=".35s" repeatCount="indefinite"/>{hedgehog(.62)}</g>
</g>
{grass}
</g>
</svg>'''


def card():
    W, H = 1000, 300
    rows = [('NAME', 'korgy'), ('PROJECT', 'Harmoniya Pokemons'), ('CLASS', 'Mechanics &amp; server tooling'),
            ('STARTER', 'Java'), ('FAVOURITE', '"something doesn\'t work"')]
    text = ''
    for i, (k, v) in enumerate(rows):
        y = 92 + i * 34
        b = .3 + i * .25
        text += (f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{b}s" dur=".4s" fill="freeze"/>'
                 f'<text x="300" y="{y}" font-family="{MONO}" font-size="15" fill="#7d8590" letter-spacing="2">{k}</text>'
                 f'<text x="440" y="{y}" font-family="{MONO}" font-size="18" fill="#e6edf3">{v}</text>'
                 f'<line x1="300" y1="{y + 10}" x2="740" y2="{y + 10}" stroke="#30363d" stroke-dasharray="2 4"/></g>')
    bars = ''
    stats = [('MODS', .86, '#7ee787'), ('TOOLS', .74, '#79c0ff'), ('QUESTS', .68, '#f5e27a'), ('BUG HUNT', .95, '#ff7b72')]
    for i, (k, v, c) in enumerate(stats):
        y = 96 + i * 42
        bars += (f'<text x="780" y="{y}" font-family="{MONO}" font-size="13" fill="#7d8590" letter-spacing="1.5">{k}</text>'
                 f'<rect x="780" y="{y + 8}" width="180" height="10" rx="5" fill="#21262d"/>'
                 f'<rect x="780" y="{y + 8}" width="0" height="10" rx="5" fill="{c}">'
                 f'<animate attributeName="width" values="0;{180 * v:.0f}" begin="{.6 + i * .3}s" dur="1.2s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1"/></rect>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#132a22"/></linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="c"><rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="20"/></clipPath>
  <pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#7ee787" opacity=".12"/></pattern>
</defs>
<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="20" fill="url(#bg)" stroke="#2ea043" stroke-width="2"/>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <rect x="-300" y="0" width="260" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-300;1300" dur="5s" repeatCount="indefinite"/></rect>
  <rect x="4" y="4" width="{W - 8}" height="44" fill="#2ea043" opacity=".18"/>
</g>
<text x="34" y="33" font-family="{MONO}" font-size="15" font-weight="700" fill="#7ee787" letter-spacing="4">TRAINER CARD</text>
<text x="{W - 34}" y="33" text-anchor="end" font-family="{MONO}" font-size="15" fill="#7ee787" letter-spacing="2">ID No. 0420 · LV. 99</text>
<rect x="34" y="70" width="230" height="196" rx="14" fill="#0b2a1e" stroke="#2ea043" stroke-opacity=".5"/>
<ellipse cx="149" cy="236" rx="80" ry="12" fill="#1c4d33"/>
<g transform="translate(140 232)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="1.6s" repeatCount="indefinite"/>{hedgehog(1.35)}</g></g>
<text x="149" y="98" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#7d8590" letter-spacing="2">PARTNER</text>
{text}
<line x1="760" y1="70" x2="760" y2="266" stroke="#30363d"/>
{bars}
</svg>'''


def battle():
    W, H = 1000, 230
    lines = ['A wild BUG appeared!', 'korgy used /fix!', "It's super effective!", 'The wild BUG fainted. +250 EXP']
    T = 12
    msgs = ''
    for i, m in enumerate(lines):
        a, b = i * T / 4, (i + 1) * T / 4
        k0, k1 = a / T, b / T
        if i == 0:
            vals, kt = '1;1;0;0', f'0;{k1 - .002:.3f};{k1:.3f};1'
        elif i == len(lines) - 1:
            vals, kt = '0;0;1;1', f'0;{k0 - .002:.3f};{k0:.3f};1'
        else:
            vals, kt = '0;0;1;1;0;0', f'0;{k0 - .002:.3f};{k0:.3f};{k1 - .002:.3f};{k1:.3f};1'
        msgs += (f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/>'
                 f'<text x="70" y="182" font-family="{MONO}" font-size="24" fill="#e6edf3">{m}</text></g>')
    hp = (f'<rect x="700" y="62" width="200" height="10" rx="5" fill="#7ee787">'
          f'<animate attributeName="width" values="200;200;40;0;0;200" keyTimes="0;.27;.4;.5;.97;1" dur="{T}s" repeatCount="indefinite"/>'
          f'<animate attributeName="fill" values="#7ee787;#7ee787;#f5e27a;#ff7b72;#ff7b72;#7ee787" keyTimes="0;.27;.36;.45;.97;1" dur="{T}s" repeatCount="indefinite"/></rect>')
    bug = f'''<g transform="translate(520 92)">
  <g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;-8 0;8 0;-8 0;0 0;0 0" keyTimes="0;.27;.3;.33;.36;.39;1" dur="{T}s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.5;.56;.97;1" dur="{T}s" repeatCount="indefinite"/>
  <ellipse cx="0" cy="0" rx="34" ry="24" fill="#ff7b72"/><line x1="0" y1="-24" x2="0" y2="24" stroke="#0d1117" stroke-width="3"/>
  <circle cx="-14" cy="-8" r="5" fill="#0d1117"/><circle cx="14" cy="6" r="6" fill="#0d1117"/><circle cx="-12" cy="10" r="4" fill="#0d1117"/>
  <circle cx="0" cy="-34" r="13" fill="#30363d"/><circle cx="-5" cy="-37" r="3" fill="#fff"/><circle cx="5" cy="-37" r="3" fill="#fff"/>
  <path d="M -8 -44 q -8 -14 -16 -12 M 8 -44 q 8 -14 16 -12" stroke="#30363d" stroke-width="2.5" fill="none"/>
  <path d="M -32 -6 l -16 -8 M -34 6 l -18 0 M -30 16 l -14 10 M 32 -6 l 16 -8 M 34 6 l 18 0 M 30 16 l 14 10" stroke="#30363d" stroke-width="3" stroke-linecap="round">
    <animateTransform attributeName="transform" type="rotate" values="-6;6;-6" dur=".3s" repeatCount="indefinite"/></path>
  </g>
  <g opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.26;.29;.36;1" dur="{T}s" repeatCount="indefinite"/>
    <path d="M -60 -60 L 60 40 M 60 -60 L -60 40" stroke="#f5e27a" stroke-width="6" stroke-linecap="round"/></g>
</g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="20" fill="#0d1117" stroke="#30363d" stroke-width="2"/>
<ellipse cx="520" cy="122" rx="110" ry="14" fill="#1c4d33" opacity=".7"/>
{bug}
<ellipse cx="200" cy="124" rx="110" ry="14" fill="#1c4d33" opacity=".7"/>
<g transform="translate(190 122)"><g>
  <animateTransform attributeName="transform" type="translate" values="0 0;0 0;150 -10;0 0;0 0" keyTimes="0;.24;.28;.33;1" dur="{T}s" repeatCount="indefinite"/>
  {hedgehog(1.1)}</g></g>
<g font-family="{MONO}"><rect x="40" y="26" width="200" height="44" rx="10" fill="#161b22" stroke="#30363d"/>
  <text x="58" y="54" font-size="17" fill="#e6edf3" font-weight="700">korgy</text>
  <text x="222" y="54" text-anchor="end" font-size="15" fill="#7d8590">Lv. 99</text></g>
<g font-family="{MONO}">
  <rect x="660" y="26" width="270" height="62" rx="10" fill="#161b22" stroke="#30363d"/>
  <text x="680" y="52" font-size="17" fill="#e6edf3" font-weight="700">BUG</text>
  <text x="910" y="52" text-anchor="end" font-size="15" fill="#7d8590">Lv. 404</text>
  <text x="680" y="73" font-size="11" fill="#7ee787">HP</text>
  <rect x="700" y="62" width="200" height="10" rx="5" fill="#21262d"/>
  {hp}
</g>
<rect x="34" y="142" width="{W - 68}" height="62" rx="12" fill="#161b22" stroke="#2ea043" stroke-width="2"/>
{msgs}
<polygon points="930,186 942,186 936,194" fill="#7ee787"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></polygon>
</svg>'''


(OUT / 'header.svg').write_text(header(), encoding='utf-8')
(OUT / 'card.svg').write_text(card(), encoding='utf-8')
(OUT / 'battle.svg').write_text(battle(), encoding='utf-8')
print('ok')
