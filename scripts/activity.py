"""Render the four README charts from GitHub's visitor-visible calendar."""
import json
import sys
from pathlib import Path
from string import Template

MEDIA = Path(__file__).resolve().parent / 'media'
ASSETS = MEDIA.parents[1] / 'assets' / 'arcade'
DIGITS = json.loads((MEDIA / 'digits.json').read_text())
THEMES = {
    'light': dict(background='#faf3da', ink='#10162e', muted='#47516a', accent='#205e40',
                  panel='#fffcf2', grid='#d6cda9', border='#10162e', shadow='#dfd6b7',
                  low='#6fc396', high='#389461'),
    'dark': dict(background='#0d1730', ink='#fff9dc', muted='#b4c3e1', accent='#bcff53',
                 panel='#253760', grid='#425988', border='#5c719a', shadow='#060c1b',
                 low='#48b699', high='#bcff53'),
}


def summarize(calendar):
    weeks = calendar['weeks']
    days = {day['date']: day['contributionCount'] for week in weeks for day in week['contributionDays']}
    total = calendar['totalContributions']
    counts = [sum(d['contributionCount'] for d in week['contributionDays']) for week in weeks]
    if not days or sum(days.values()) != total or sum(counts) != total:
        raise ValueError('Incomplete contribution calendar')
    longest = current = 0
    for day in sorted(days):
        current = current + 1 if days[day] else 0
        longest = max(current, longest)
    return total, counts, (sum(v > 0 for v in days.values()), longest, max(counts))


def number(value, x, y, size, *, center=False):
    """Jersey 10 outlines keep the numbers aligned without loading external fonts."""
    glyphs = [DIGITS[c] for c in f'{value:,}']
    scale = size / 1400
    if center:
        x -= sum(width for width, _ in glyphs) * scale / 2
    shapes = [f'<g transform="translate({x:.3f} {y}) scale({scale} {-scale})">']
    offset = 0
    for width, path in glyphs:
        shapes.append(f'<path transform="translate({offset} 0)" d="{path}"/>')
        offset += width
    return ''.join(shapes) + '</g>'


def render(layout, colors, total, counts, stats):
    mobile = layout == 'mobile'
    left, width, baseline, step, gap = (15, 302, 161, 5, 1) if mobile else (28, 652, 211, 7, 3)
    pitch = width / len(counts)
    peak = max(counts) or 1
    parts = [f'<g fill="{colors["ink"]}">',
             number(total, left, 56 if mobile else 80, 56 if mobile else 82)]
    for i, value in enumerate(stats):
        x = left + (i + .5) * width / 3
        parts.append(number(value, x, 208 if mobile else 271, 36 if mobile else 48, center=True))
    parts.append('</g>')
    for i, count in enumerate(counts):
        if not count:
            continue
        x = left + i * pitch
        # A column contains up to 16 blocks, relative to the busiest week.
        for level in range(max(1, round(16 * count / peak))):
            color = '#ffdc55' if level >= 12 else colors['high' if level >= 7 else 'low']
            y = baseline - (level + 1) * step
            parts.append(f'<rect x="{x:.3f}" y="{y}" width="{pitch-gap:.3f}" '
                         f'height="{step-1}" fill="{color}"/>')
    title = (f'{total:,} contributions in the last year, {stats[0]} active days, '
             f'{stats[1]} day longest streak, {stats[2]} contributions in the busiest week')
    template = Template((MEDIA / f'activity-{layout}.svg.in').read_text())
    return template.substitute(colors, title=title, chart='\n'.join(parts))


if __name__ == '__main__':
    data = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
    summary = summarize(data)
    for layout in ('desktop', 'mobile'):
        for theme, palette in THEMES.items():
            path = ASSETS / f'github-{layout}-{theme}.svg'
            path.write_text(render(layout, palette, *summary))
