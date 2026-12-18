"""Shared SVG primitives for the profile README. All dimensions use a 760-unit grid."""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
THEMES = {
    'dark': ('#0a0e0f', '#f0f4f4', '#afbabc', '#2a3234', '#93d7df', '#141a1c', '#222a2c'),
    'light': ('#f8faf9', '#111819', '#4f6064', '#d2dddf', '#087781', '#eef3f3', '#dee8e8'),
}


class Card:
    def __init__(self, theme, height, title, background=None):
        self.theme = theme
        self.bg, self.ink, self.muted, self.line, self.accent, self.tile, self.ghost = THEMES[theme]
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" viewBox="0 0 760 {height}">',
            f'<title>{escape(title)}</title>',
            '<g font-family="Arial, Helvetica, Hiragino Sans, Yu Gothic, Meiryo, sans-serif">',
        ]
        self.rect(0, 0, 760, height, background or self.bg)

    def rect(self, x, y, w, h, color):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')

    def text(self, x, y, value, size=26, color=None, weight=400, end=False, mono=False):
        anchor = 'end' if end else 'start'
        font = ' font-family="Menlo, Consolas, monospace"' if mono else ''
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                          f'font-weight="{weight}" fill="{color or self.ink}"{font}>{escape(str(value))}</text>')

    def rule(self, y):
        self.rect(30, y, 700, 1, self.line)

    def heading(self, title, label):
        self.text(30, 70, title, 40, weight=600)
        self.text(730, 70, label, 24, self.muted, end=True)
        self.rule(96)

    def save(self, name):
        ASSETS.mkdir(exist_ok=True)
        (ASSETS / f'{name}-{self.theme}.svg').write_text(
            '\n'.join(self.parts + ['</g></svg>', '']), encoding='utf-8')
