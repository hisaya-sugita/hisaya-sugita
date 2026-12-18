"""Run python3 scripts/profile.py to rebuild the static profile panels."""
from cards import Card, THEMES


def hero(theme):
    c = Card(theme, 487, 'KINOYAMA / Hisaya Sugita — iOS & Web Engineer')
    # Custom geometric wordmark. The open peaks of the two As echo "yama".
    c.parts.append(f'''<g transform="translate(37 59) scale(.85 1.06)"
        fill="none" stroke="{c.ink}" stroke-width="15" stroke-linejoin="miter">
      <path d="M0 0V148 M0 90L87 4 M39 52L90 144 M117 0V148
               M151 148V8H153L240 140H242V0
               M317 5C252 5 252 143 317 143S382 5 317 5Z
               M386 3L431 79L476 3 M431 79V148
               M460 146L511 8H513L564 146 M483 94H541
               M588 148V8H590L639 91L688 8H690V148
               M714 146L765 8H767L818 146"/>
      <path d="M737 94H795" stroke="{c.accent}"/>
    </g>''')
    c.rule(267)
    c.text(30, 320, 'Hisaya Sugita  /  きのやま', 31, weight=600)
    c.text(730, 320, 'somedea.com ↗', 26, c.muted, end=True)
    c.text(30, 363, 'iOS & Web Engineer', 29)
    c.rule(396)
    c.text(30, 450, 'Swift  /  SwiftUI  /  Next.js  /  TypeScript  /  AWS', 27, c.muted)
    c.save('hero')


def section(theme, name, title, label):
    c = Card(theme, 110, title)
    c.heading(title, label)
    c.save(name)


def project(theme, name, title, sub, platform, category, backdrop):
    c = Card(theme, 270, title, THEMES[theme][5])
    c.text(342, 198, backdrop, 159, c.ghost, 700)
    c.parts.append(f'<circle cx="34" cy="38" r="5" fill="{c.accent}"/>')
    c.text(51, 47, category, 24)
    c.text(730, 47, platform, 24, c.muted, end=True)
    c.text(30, 179, sub, 25)
    c.text(30, 239, title, 46, weight=600)
    c.text(730, 236, '↗', 36, c.accent, end=True)
    c.save(name)


def skills(theme):
    c = Card(theme, 653, 'Skills')
    c.heading('Skills', 'Tools & technologies')
    rows = [
        ('iOS', ['Swift, SwiftUI, UIKit, Swift Concurrency', 'SwiftData, StoreKit, XCTest, fastlane']),
        ('Web', ['TypeScript, Next.js, React, PostgreSQL', 'Drizzle ORM, Firebase']),
        ('Infrastructure', ['AWS (ECS, RDS, S3, CloudFront)', 'Terraform, Docker, Cloudflare']),
        ('Automation', ['GitHub Actions, Claude Code, Codex', 'MCP, Agent Skills, LLM APIs']),
    ]
    for i, (name, lines) in enumerate(rows):
        y = 152 + i * 133
        c.text(30, y, name, 25, c.muted)
        for j, line in enumerate(lines):
            c.text(236, y + j*41, line, 25)
        if i < len(rows)-1:
            c.rule(y+82)
    c.save('skills')


def timeline(theme):
    c = Card(theme, 595, 'Timeline — 業務委託の実績')
    c.heading('Timeline', '業務委託の実績')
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


for theme in THEMES:
    hero(theme)
    section(theme, 'projects', 'Projects', 'Somedea LLC ↗')
    project(theme, 'shinsen', '真戦メモ', '「三國志 真戦」の編成・戦闘シミュレーション・戦報記録',
            'iOS / iPadOS / Android', '累計 10,000 DL 突破', 'Shinsen')
    project(theme, 'kabuka', 'マイ株価', '世界の株価指数と為替を、好きな順に並べて一覧表示',
            'Web', 'Live', 'Kabuka')
    section(theme, 'tools', 'Open Source', 'Developer tools')
    project(theme, 'deck', 'visual-review-deck', '画面の変更点をスマホで一枚ずつレビュー',
            'HTML', 'GitHub', 'Review')
    project(theme, 'bridge', 'claude-codex-bridge', 'Claude Code と Codex のセッションをつなぐ',
            'JavaScript', 'GitHub', 'Bridge')
    skills(theme)
    timeline(theme)
    section(theme, 'contact', 'お仕事のご相談', 'somedea.com ↗')
