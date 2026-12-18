"""Read GitHub's visitor-visible contribution calendar via the repository token."""
import json
import sys
from collections import Counter
from datetime import date
from cards import Card, THEMES


def draw(theme, calendar):
    weeks = calendar['weeks']
    days = {day['date']: day['contributionCount'] for week in weeks for day in week['contributionDays']}
    total = calendar['totalContributions']
    if not days or sum(days.values()) != total:
        raise ValueError('Incomplete contribution calendar')
    activity = Counter()
    longest = current = 0
    for day, count in sorted(days.items()):
        current = current + 1 if count else 0
        longest = max(current, longest)
        activity[date.fromisoformat(day).weekday()] += count
    counts = [sum(d['contributionCount'] for d in week['contributionDays']) for week in weeks]
    c = Card(theme, 625, f'{total:,} GitHub contributions in the last year')
    c.heading('GitHub', '@hisaya-sugita')
    c.text(30, 150, 'Contributions in the last year')
    c.text(730, 150, f'{total:,}', 34, weight=600, end=True, mono=True)
    peak = max(counts) or 1
    step = 700 / len(counts)
    last_month = None
    last_label = -3
    for i, (week, count) in enumerate(zip(weeks, counts)):
        x = round(30 + step * i)
        height = max(2, round(125 * count / peak)) if count else 2
        c.rect(x, 302 - height, round(step * .7), height, c.accent if count else c.line)
        month = int(week['contributionDays'][0]['date'][5:7])
        if month != last_month and i < len(weeks) - 2 and i - last_label >= 3:
            c.text(x, 335, month, 22, c.muted, mono=True)
            last_month = month
            last_label = i
    c.rule(365)
    for x, label, value in [(30, 'Active days', sum(v > 0 for v in days.values())),
                            (272, 'Longest streak', longest), (530, 'Peak week', max(counts))]:
        c.text(x, 411, label, 24, c.muted)
        c.text(x, 462, f'{value:,}', 40, mono=True)
    c.rule(489)
    c.text(30, 540, 'Contributions by weekday', 24)
    weekend = activity[5] + activity[6]
    c.text(730, 540, f'Mon–Fri  {total-weekend:,}    Sat–Sun  {weekend:,}', 23, c.muted, end=True)
    cutoff = round(700 * (total - weekend) / total) if total else 0
    c.rect(30, 568, 700, 12, c.muted)
    c.rect(30, 568, cutoff, 12, c.accent)
    c.save('github')


if __name__ == '__main__':
    data = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
    for theme in THEMES:
        draw(theme, data)
