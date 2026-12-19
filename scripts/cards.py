"""Shared 760-unit grid for the README graphics."""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets' / 'cards'
THEMES = {
    'dark': ('#101211', '#f5f7f4', '#b0b9b1', '#303630', '#51d149', '#181c19'),
    'light': ('#f8faf7', '#101711', '#495749', '#d7dfd6', '#167321', '#eff4ed'),
}


class Card:
    def __init__(self, theme, height, title, background=None):
        self.theme = theme
        self.bg, self.ink, self.muted, self.line, self.accent, self.tile = THEMES[theme]
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="760" height="{height}" viewBox="0 0 760 {height}">',
            f'<title>{escape(title)}</title>',
            '<g font-family="Arial, Helvetica, Hiragino Sans, Yu Gothic, Meiryo, sans-serif">',
        ]
        self.rect(0, 0, 760, height, background or self.bg)

    def rect(self, x, y, w, h, color, radius=0):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')

    def text(self, x, y, value, size=26, color=None, weight=400, end=False, mono=False, center=False):
        anchor = 'middle' if center else ('end' if end else 'start')
        font = ' font-family="Menlo, Consolas, monospace"' if mono else ''
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                          f'font-weight="{weight}" fill="{color or self.ink}"{font}>{escape(str(value))}</text>')

    def rule(self, y):
        self.rect(32, y, 696, 1, self.line)

    def arrow(self, x, y, color=None, size=22):
        self.parts.append(f'<path d="M{x} {y}l{size} -{size}m-{size} 0h{size}v{size}" '
                          f'stroke="{color or self.accent}" fill="none" stroke-width="3"/>')

    def heading(self, title, number, label=''):
        self.text(32, 65, number, 23, self.accent, 600, mono=True)
        self.text(91, 65, title, 39, weight=700)
        if label:
            self.text(728, 64, label, 23, self.muted, end=True)
        self.rule(91)

    def save(self, name, shared=False):
        ASSETS.mkdir(exist_ok=True)
        suffix = '' if shared else '-' + self.theme
        (ASSETS / f'{name}{suffix}.svg').write_text(
            '\n'.join(self.parts + ['</g></svg>', '']), encoding='utf-8')
