"""Run python3 scripts/profile.py to rebuild the static profile panels."""
import base64
import json
from pathlib import Path

from cards import Card, THEMES

MEDIA = Path(__file__).parent / 'media'


def image(c, name, x, y, width, height, radius=0):
    """GitHub serves SVGs as images, so linked files must be self-contained."""
    data = base64.b64encode((MEDIA / name).read_bytes()).decode('ascii')
    mime = 'jpeg' if name.endswith('.jpg') else 'png'
    clip = ''
    if radius:
        key = f'crop{len(c.parts)}'
        c.parts.append(f'<clipPath id="{key}"><rect x="{x}" y="{y}" rx="{radius}" '
                       f'width="{width}" height="{height}"/></clipPath>')
        clip = f' clip-path="url(#{key})"'
    c.parts.append(f'<image x="{x}" y="{y}" width="{width}" height="{height}"{clip} '
                   f'xlink:href="data:image/{mime};base64,{data}"/>')


def hero():
    c = Card('dark', 424, 'KINOYAMA — Hisaya Sugita — Mobile & Web Engineer', '#080a08')
    # Solid letterforms with the narrow notches, dots and baseline of the Somedea mark.
    green = '#30bd2c'
    c.parts.append(f'''<g transform="translate(32 46) scale(1.036 1.12)" fill="{green}">
      <path d="M0 0H32V42L48 0H82L56 55L83 122H46L32 75V122H0Z"/>
      <path d="M89 0H119V122H89Z"/>
      <path d="M126 122V-2L174 51V0H205V124L157 72V122Z"/>
      <ellipse cx="252" cy="61" rx="41" ry="63"/>
      <path d="M294 0H330L339 34L348 0H383L352 72V122H321V72Z"/>
      <path id="peak" d="M357 122L401 -4L445 122H411L408 114H394L391 122Z"/>
      <path d="M450 122L461 -2L495 39L529 -2L540 122H514L511 99L495 125L479 99L476 122Z"/>
      <use xlink:href="#peak" x="189"/>
      <circle cx="652" cy="44" r="14"/><circle cx="652" cy="88" r="14"/>
    </g>''')
    c.rect(32, 211, 320, 6, green)
    c.text(728, 222, 'Mobile & Web Engineer', 30, green, 600, end=True)
    c.parts.append('<text x="32" y="286" font-size="30" font-weight="700" fill="#f5f7f4">Hisaya Sugita'
                   '<tspan dx="6" font-size="26" font-weight="400" fill="#b0b9b1">（きのやま）</tspan></text>')
    c.text(694, 285, 'somedea.com', 24, c.muted, end=True)
    c.arrow(709, 284, green, 18)
    c.rule(310)
    c.text(32, 353, 'Swift  /  SwiftUI  /  Flutter  /  Firebase', 26, c.muted)
    c.text(32, 392, 'Next.js  /  TypeScript  /  Ruby on Rails  /  AWS', 26, c.muted)
    c.save('hero', shared=True)


def products():
    c = Card('dark', 112, 'Projects — Somedea LLC', '#000')
    c.text(32, 69, '01', 23, c.accent, 600, mono=True)
    c.text(91, 69, 'Projects', 39, weight=700)
    image(c, 'somedea.png', 440, 14, 252, 84)
    c.arrow(708, 69, c.muted, 18)
    c.save('projects', shared=True)

    c = Card('light', 425, '真戦メモ — 部隊編成とランキング', '#f3ecda')
    c.parts.append('<circle cx="619" cy="214" r="239" fill="#e7d8b6"/>')
    image(c, 'shinsen-icon.png', 34, 40, 86, 86, 18)
    c.text(140, 92, 'iOS / iPadOS / Android', 19, '#674e30')
    c.text(34, 192, '真戦メモ', 46, '#302312', 700)
    c.text(34, 238, '「三國志 真戦」の部隊編成、', 24, '#4c3b26')
    c.text(34, 276, '戦闘シミュレーション、', 24, '#4c3b26')
    c.text(34, 314, '戦報の記録をひとつに。', 24, '#4c3b26')
    c.text(34, 389, '累計 10,000 DL 突破', 26, '#8d471d', 700)
    c.arrow(340, 386, '#8d471d')
    for file, x, y, w in [('ranking.jpg', 585, 90, 190), ('formation.jpg', 386, 36, 218)]:
        h = round(w * 2086 / 960)
        c.rect(x-6, y-6, w+12, h+12, '#24231f', 37)
        image(c, file, x, y, w, h, 31)
    c.save('shinsen', shared=True)

    c = Card('dark', 378, 'マイ株価 — 世界の株価と為替の一覧画面', '#101921')
    c.parts.append('<circle cx="700" cy="228" r="341" fill="#1b2933"/>')
    image(c, 'kabuka-icon.png', 34, 39, 84, 84)
    c.text(34, 189, 'マイ株価', 46, weight=700)
    c.text(34, 238, '世界の株価指数と為替を、', 24, '#e2e9ef')
    c.text(34, 277, '好きな順に並べて一覧表示。', 24, '#e2e9ef')
    c.text(34, 342, 'Web', 26, '#ffca50', 600)
    c.arrow(340, 340, '#ffca50')
    c.rect(387, 39, 534, 333, '#41505d', 18)
    c.rect(389, 41, 530, 329, '#202c38', 16)
    for x in [407, 421, 435]:
        c.parts.append(f'<circle cx="{x}" cy="56" r="4" fill="#8395a1"/>')
    image(c, 'kabuka-board.png', 393, 72, 520, 293, 10)
    c.save('kabuka', shared=True)


def tools(theme):
    c = Card(theme, 94, 'Open Source')
    c.heading('Open Source', '02', 'Developer tools')
    c.save('tools')
    for key, title, lang, desc in [
        ('deck', 'visual-review-deck', 'HTML', '画面の変更点をスマホで一枚ずつレビュー'),
        ('bridge', 'claude-codex-bridge', 'JavaScript', 'Claude Code と Codex のセッションをつなぐ'),
    ]:
        c = Card(theme, 194, title, THEMES[theme][5])
        c.parts.append(f'<g stroke="{c.accent}" stroke-width="3" fill="{c.tile}">')
        if key == 'deck':
            for angle in [-22, -4, 14]:
                c.parts.append(f'<rect x="73" y="54" width="67" height="91" rx="10" '
                               f'transform="rotate({angle} 107 138)"/>')
            c.parts.append('<path d="M105 96l9 13 25-20" fill="none"/>')
        else:
            for x in [78, 118]:
                c.parts.append(f'<rect x="{x-24}" y="52" width="48" height="89" rx="24" '
                               f'transform="rotate(40 {x} 96)" fill="none"/>')
        c.parts.append('</g>')
        c.text(183, 50, lang, 22, c.muted, mono=True)
        c.text(183, 105, title, 38, weight=600)
        c.text(183, 151, desc, 23)
        c.arrow(703, 57)
        c.save(key)


def skills(theme):
    c = Card(theme, 584, 'Skills')
    c.heading('Skills', '03', 'Tools & technologies')
    icons = json.loads((MEDIA / 'logos.json').read_text())
    labels = {
        'swift': 'Swift', 'flutter-icon': 'Flutter', 'typescript-icon': 'TypeScript', 'react': 'React',
        'nextjs-icon': 'Next.js', 'rails': 'Ruby on Rails', 'firebase-icon': 'Firebase', 'postgresql': 'PostgreSQL',
        'aws': 'AWS', 'docker-icon': 'Docker', 'terraform-icon': 'Terraform', 'cloudflare-icon': 'Cloudflare',
    }
    for i, (name, label) in enumerate(labels.items()):
        icon = icons[name]
        row, col = divmod(i, 4)
        x, y = 119 + col*174, 165 + row*152
        w, h = icon['width'], icon['height']
        scale = min((105 if name == 'rails' else 76)/w, 60/h)
        if name == 'nextjs-icon' and theme == 'dark':
            c.parts.append(f'<circle cx="{x}" cy="{y}" r="32" fill="white"/>')
        body = icon['body']
        if name == 'aws' and theme == 'dark':
            body = body.replace('#252f3e', '#ffffff')
        c.parts.append(f'<g transform="translate({x} {y}) scale({scale}) translate({-w/2} {-h/2})">{body}</g>')
        c.text(x, y+68, label, 23, center=True)
        if row < 2 and col == 0:
            c.rule(y+94)
    c.save('skills')


def timeline(theme):
    c = Card(theme, 595, 'Timeline — 業務委託の実績')
    c.heading('Timeline', '05', '業務委託の実績')
    rows = [
        ('2026 – 現在', '鉄道会社の公式アプリ', 'iOS 開発'),
        ('2025 – 現在', '歯科医院向け SaaS', 'Web・AWS・AI を使った開発フローの整備'),
        ('2024 – 2026', '料理動画アプリ・ポイ活アプリ', 'iOS 開発'),
        ('2022 – 2023', '商業施設の公式アプリ', 'iOS 開発'),
    ]
    c.rect(214, 151, 2, 348, c.line)
    for i, (period, title, role) in enumerate(rows):
        y = 160 + 116*i
        c.rect(208, y-16, 14, 14, c.accent if i < 2 else c.muted)
        c.text(30, y, period, 24, c.muted)
        c.text(250, y, title, 28, weight=600)
        c.text(250, y+42, role, 22, c.muted)
    c.save('timeline')


def contact(theme):
    c = Card(theme, 145, 'お仕事のご相談 — somedea.com', '#0c2515' if theme == 'dark' else '#e5f5e3')
    c.text(32, 66, 'お仕事のご相談', 34, weight=600)
    c.text(32, 109, 'somedea.com', 25, c.muted)
    c.arrow(661, 97, size=53)
    c.save('contact')


if __name__ == '__main__':
    hero()
    products()
    for theme in THEMES:
        tools(theme)
        skills(theme)
        timeline(theme)
        contact(theme)
