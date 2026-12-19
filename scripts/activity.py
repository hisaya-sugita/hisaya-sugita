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
    c = Card(theme, 632, f'{total:,} GitHub contributions in the last year')
    c.heading('GitHub', '04', '@hisaya-sugita')
    c.text(32, 166, f'{total:,}', 54, weight=700)
    c.text(728, 163, 'Contributions in the last year', 25, c.muted, end=True)
    peak = max(counts) or 1
    step = 696 / len(counts)
    last_month = None
    last_label = -4
    for y in [206, 278, 350]:
        c.rule(y)
    for i, (week, count) in enumerate(zip(weeks, counts)):
        x = round(32 + step * i)
        height = max(2, round(144 * count / peak)) if count else 0
        if height:
            color = c.accent if count == peak else ('#399950' if theme == 'dark' else '#48a761')
            c.rect(x, 350 - height, max(1, round(step * .72)), height, color, 2)
        month = int(week['contributionDays'][0]['date'][5:7])
        if month != last_month and i < len(weeks) - 2 and i - last_label >= 3:
            c.text(x, 383, f'{month:02}', 20, c.muted, mono=True)
            last_month = month
            last_label = i
    c.rule(413)
    for x, label, value in [(32, 'Active days', sum(v > 0 for v in days.values())),
                            (275, 'Longest streak', longest), (524, 'Peak week', max(counts))]:
        c.text(x, 466, f'{value:,}', 38, weight=700)
        c.text(x, 503, label, 24, c.muted)
    for x in [245, 494]:
        c.rect(x, 438, 1, 68, c.line)
    weekend = activity[5] + activity[6]
    c.text(32, 566, f'Mon–Fri   {total-weekend:,}', 24)
    c.text(728, 566, f'Sat–Sun   {weekend:,}', 24, c.muted, end=True)
    cutoff = round(696 * (total - weekend) / total) if total else 0
    c.rect(32, 586, 696, 10, c.muted, 5)
    c.rect(32, 586, cutoff, 10, c.accent, 5)
    c.save('github')


if __name__ == '__main__':
    data = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
    for theme in THEMES:
        draw(theme, data)
