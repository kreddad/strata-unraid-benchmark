"""Draws every picture in images/. Python 3 standard library only.

Run from the repository folder:  python scripts/make_charts.py
"""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'images'
INK, SOFT, GRID, AXIS = '#f3f6fc', '#a9b7d0', '#26344f', '#3d4f73'
BLUE, PALE, ORANGE, GREY = '#338ced', '#9dc8f7', '#e76624', '#55658a'
MUTED, TEAL, DARK = '#4a6496', '#2fd6b0', '#0d1526'
W = 960

ROWS = {r['model']: r for r in csv.DictReader((ROOT / 'data/results.csv').open(encoding='utf-8'))}
# Everyday names for the four models in the main guide.
MAIN = [('Nu0p', 'Nu0p mtp'), ('Original Qwen4', 'UD-IQ4_NL MTP'),
        ('Qwen3.6', 'Qwen3.6'), ('ISTA Flash', 'ISTA Flash')]


def text(x, y, s, size=18, fill=INK, weight=400, anchor='start'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')


def bar(x, y, w, h, fill):
    """A bar with a square start and a rounded end."""
    r = min(4, w / 2)
    return (f'<path d="M{x:.1f} {y}h{w - r:.1f}q{r} 0 {r} {r}v{h - 2 * r}q0 {r} -{r} {r}h-{w - r:.1f}z" '
            f'fill="{fill}"/>')


DEFS = (f'<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="{DARK}"/><stop offset="1" stop-color="#1a2747"/></linearGradient>'
        f'<linearGradient id="win"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>'
        '<radialGradient id="glow"><stop stop-color="#2fd6b0" stop-opacity=".28"/><stop offset="1" stop-color="#2fd6b0" stop-opacity="0"/></radialGradient></defs>')


def save(name, height, title, subtitle, body, note='', heading=True):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img">',
             f'<title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',
             DEFS, f'<rect width="{W}" height="{height}" rx="22" fill="url(#bg)"/>',
             '<g font-family="Segoe UI, Helvetica, Arial, sans-serif">',
             *([text(32, 52, title, 29, weight=700), text(32, 83, subtitle, 17, SOFT)] if heading else []), *body]
    if note:
        parts.append(text(32, height - 22, note, 15, SOFT))
    (OUT / f'{name}.svg').write_text('\n'.join(parts + ['</g></svg>\n']), encoding='utf-8', newline='\n')


def bars(name, title, subtitle, data, unit, top, best, note='', limit=None):
    x0, width, step = 240, 560, 54
    end = 118 + step * len(data)
    body = [f'<line x1="{x0}" y1="108" x2="{x0}" y2="{end - 6}" stroke="{AXIS}"/>']
    for i, (label, value, shown) in enumerate(data):
        y = 118 + i * step
        body += [text(x0 - 14, y + 22, label, anchor='end', weight=700 if i == best else 400), bar(x0, y, width * value / top, 32, 'url(#win)' if i == best else MUTED),
                 text(x0 + width * value / top + 10, y + 21, f'{shown} {unit}'.strip(), 20, TEAL if i == best else INK, 700)]
    if limit:
        lx = x0 + width * limit[0] / top
        body += [f'<line x1="{lx:.1f}" y1="112" x2="{lx:.1f}" y2="{end - 6}" stroke="{INK}" stroke-dasharray="5 4"/>',
                 text(lx, 106, limit[1], 15, INK, 600, 'middle')]
    save(name, end + (48 if note else 18), title, subtitle, body, note)


def legend(items, y=112, x=32):
    out = []
    for color, label in items:
        out += [f'<rect x="{x}" y="{y - 13}" width="15" height="15" rx="3" fill="{color}"/>', text(x + 22, y, label, 16)]
        x += 52 + len(label) * 8.3
    return out


def engine():
    bars('engine-speed', 'A new engine made the same PC about 2.5x faster',
         'Average writing speed in tokens per second. A token is about 3/4 of a word.',
         [('Old engine', 27.07, '27'), ('Strata', 57.67, '58'), ('Strata + MTP', 68.60, '69')], 'tokens/s', 80, 2,
         'The old engine used a slightly different model file, so this compares two setups, not only two engines.')


def duel():
    body = []
    for x, head, sub, key, top, best, unit in ((32, 'Speed', 'tokens per second', 'coding_tps', 80, 0, ''),
                                               (500, 'Working code', 'tasks solved out of 15', 'code_15', 15, 3, '/15')):
        body += [f'<rect x="{x}" y="108" width="428" height="336" rx="16" fill="#fff" fill-opacity=".05"/>',
                 text(x + 24, 144, head, 22, weight=700), text(x + 24, 168, sub, 16, SOFT)]
        for i, (name, row) in enumerate(MAIN):
            y, value = 192 + i * 62, float(ROWS[row][key])
            win = i == best
            body += [text(x + 24, y + 14, name, 17, weight=700 if win else 400),
                     bar(x + 24, y + 22, 290 * value / top, 20, 'url(#win)' if win else MUTED),
                     text(x + 34 + 290 * value / top, y + 39, f'{ROWS[row][key]}{unit}', 20, TEAL if win else INK, 700)]
    save('speed-vs-correct', 498, 'Fast is not the same as right', 'The fastest model solved the fewest tasks. The slowest solved them all.', body,
         'Middle result of three tries. We ran every program to see if it worked.')


def hero():
    body = ['<circle cx="800" cy="60" r="330" fill="url(#glow)"/>',
            text(48, 66, 'LOCAL AI BENCHMARK  •  11 GB  •  PASCAL  •  2017', 16, TEAL, 700),
            text(48, 122, 'GTX 1080 Ti: 72 tokens/s', 48, weight=700),
            text(48, 160, 'Running 35B AI models at home with Strata: speed, correct code and long documents.', 20, SOFT)]
    for i, (big, small, line) in enumerate((('2.5x', 'faster', 'after changing the AI engine'), ('15/15', 'coding tasks', 'solved by the best model'),
                                             ('~175', 'book pages', 'read in one go'))):
        x = 48 + i * 294
        body += [f'<rect x="{x}" y="194" width="276" height="122" rx="16" fill="#fff" fill-opacity=".07"/>',
                 text(x + 22, 250, big, 44, TEAL, 700), text(x + 34 + len(big) * 26 - 12 * big.count('.') - 12 * big.count('/'), 250, small, 18, weight=700), text(x + 22, 288, line, 17, SOFT)]
    save('banner', 350, 'GTX 1080 Ti: 72 tokens/s', '2.5x faster after changing the engine, 15 of 15 coding tasks solved by the best model, about 175 book pages read in one go', body, heading=False)


def cards():
    body = []
    data = [('Nu0p', 'EVERYDAY CHAT', 'Fastest writer', TEAL), ('ISTA Flash', 'HARD PROBLEMS', 'Most correct', BLUE),
            ('Qwen3.6', 'LESS MEMORY', 'Slow with long files', '#e7a83a'), ('Original Qwen4', 'STANDARD CHOICE', 'Tested the longest', '#9887ef')]
    keys = dict(MAIN)
    for i, (name, tag, line, color) in enumerate(data):
        x, row = 32 + i * 227, ROWS[keys[name]]
        body += [f'<rect x="{x}" y="108" width="215" height="272" rx="16" fill="#fff" fill-opacity=".06"/>',
                 f'<rect x="{x + 20}" y="128" width="40" height="5" rx="2.5" fill="{color}"/>',
                 text(x + 20, 160, tag, 14, SOFT, 700), text(x + 20, 192, name, 23, weight=700), text(x + 20, 219, line, 16, SOFT)]
        for j, (label, value) in enumerate((('Speed', f"{float(row['coding_tps']):.0f} tok/s"), ('Code', f"{row['code_15']} of 15"),
                                            ('PC memory', f"{int(row['ram_mib']) / 1024:.0f} GB"))):
            y = 266 + j * 40
            body += [f'<line x1="{x + 20}" y1="{y - 26}" x2="{x + 195}" y2="{y - 26}" stroke="{AXIS}"/>',
                     text(x + 20, y, label, 16, SOFT), text(x + 195, y, value, 17, weight=700, anchor='end')]
    save('which-model', 412, 'Which model fits you?', 'Four good choices, each with a different strength.', body)


def memory():
    bars('memory', 'How much normal PC memory (RAM) was in use?', 'Highest whole-PC reading during the test, in GB (GiB). Shorter bar = more room for other apps.',
         [(n, int(ROWS[k]['ram_mib']) / 1024, f"{int(ROWS[k]['ram_mib']) / 1024:.0f}") for n, k in MAIN], 'GB', 135, 2,
         'Every model also nearly filled the 11 GB graphics card.', (125, 'this PC: 125 GB'))


def reasoning():
    # (exact, wordy, cut off, wrong) out of 60 answers, from the second look at saved replies.
    data = [('Nu0p', 6, 37, 0, 17), ('Original Qwen4', 12, 18, 18, 12), ('Qwen3.6', 43, 0, 0, 17), ('ISTA Flash', 47, 0, 0, 13)]
    colors = [BLUE, PALE, GREY, ORANGE]
    body = legend(list(zip(colors, ['Right, exact format', 'Right, extra words', 'Saved reply cut off', 'Wrong'])))
    x0, scale = 240, 660 / 60
    for i, (label, *values) in enumerate(data):
        y, x = 138 + i * 54, x0
        body.append(text(x0 - 14, y + 21, label, anchor='end'))
        for color, value in zip(colors, values):
            if value:
                body += [f'<rect x="{x:.1f}" y="{y}" width="{value * scale - 2:.1f}" height="30" rx="3" fill="{color}"/>',
                         text(x + value * scale / 2 - 1, y + 21, value, 16, INK if color in (BLUE, GREY) else DARK, 600, 'middle')]
                x += value * scale
    save('reasoning', 392, 'Puzzles: wrong answer, or just too many words?', '20 puzzles, 3 tries each = 60 answers per model.', body,
         'The first scoring counted only the first blue part. "Cut off" means we cannot tell.')


def thinking():
    data = [('Nu0p', 11, 14), ('Original Qwen4', 11, 12), ('Qwen3.6', 3, 1), ('ISTA Flash', 3, 17)]
    body = legend([(MUTED, 'Thinking off'), (TEAL, 'Thinking on')])
    x0, scale = 240, 560 / 24
    body.append(f'<line x1="{x0}" y1="130" x2="{x0}" y2="{136 + 4 * 72 - 12}" stroke="{AXIS}"/>')
    for i, (label, off, on) in enumerate(data):
        y = 136 + i * 72
        body.append(text(x0 - 14, y + 32, label, anchor='end'))
        for j, (value, color) in enumerate(((off, MUTED), (on, TEAL))):
            body += [bar(x0, y + j * 26, value * scale, 24, color), text(x0 + value * scale + 10, y + j * 26 + 18, f'{value} of 24', 16, weight=600)]
    save('thinking', 470, 'Does "thinking" first help?', '24 harder puzzles, one try each. Longer bar = more right answers.', body,
         'Replies were limited to 2,048 tokens. Many ran out of room, so treat this as a first look.')


def waiting():
    points = [(29527, 33.48), (44267, 50.98), (59017, 69.04), (73757, 89.12), (88507, 110.60), (103247, 132.32), (117997, 156.69)]
    x0, y0, w, h = 90, 400, 800, 260
    px = lambda t: x0 + w * t / 125000
    py = lambda s: y0 - h * s / 180
    body = []
    for s in (0, 60, 120, 180):
        body += [f'<line x1="{x0}" y1="{py(s):.1f}" x2="{x0 + w}" y2="{py(s):.1f}" stroke="{AXIS if s == 0 else GRID}"/>',
                 text(x0 - 12, py(s) + 6, f'{s // 60} min', 16, SOFT, anchor='end')]
    for t in (0, 25000, 50000, 75000, 100000, 125000):
        body.append(text(px(t), y0 + 26, f'{t // 1000}K' if t else '0', 16, SOFT, anchor='middle'))
    body.append(text(x0 + w / 2, y0 + 52, 'Size of the document, in tokens (100K is roughly a 150-page book)', 16, SOFT, anchor='middle'))
    body.append(f'<polyline points="{" ".join(f"{px(t):.1f},{py(s):.1f}" for t, s in points)}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    body += [f'<circle cx="{px(t):.1f}" cy="{py(s):.1f}" r="6" fill="{TEAL}" stroke="{DARK}" stroke-width="2"/>' for t, s in points]
    body += [text(px(29527) + 12, py(33.48) + 20, '33 seconds', 16, weight=600), text(px(88507) + 12, py(110.6) + 20, '1 min 51 s', 16, weight=600),
             text(px(117997) - 14, py(156.69) - 10, '2 min 37 s', 16, weight=600, anchor='end')]
    save('waiting', 500, 'Bigger document, longer wait before the first word', 'Original Qwen4 model reading a document for the first time.', body,
         'Follow-up questions are much quicker because the document is already read.')


def box(x, y, w, h, title, lines, fill='#17395f', edge=BLUE):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{edge}" stroke-width="2"/>',
           text(x + w / 2, y + 36, title, 20, weight=700, anchor='middle')]
    return out + [text(x + w / 2, y + 66 + i * 24, s, 16, SOFT, anchor='middle') for i, s in enumerate(lines)]


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2.5" marker-end="url(#a)"/>'


def how():
    body = ['<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
    body += box(32, 170, 190, 120, 'You', ['ask a question'], '#22304f', AXIS)
    body += box(340, 112, 280, 118, 'Graphics card (11 GB)', ['the small, fast desk', 'holds the busiest parts'])
    body += box(340, 290, 280, 118, 'PC memory (125 GB)', ['the big, slower bookshelf', 'holds the rest of the model'], '#472a1f', ORANGE)
    body += box(738, 170, 190, 120, 'Answer', ['appears word by word'], '#22304f', AXIS)
    body += [arrow(224, 216, 336, 190), arrow(622, 190, 734, 216),
             f'<line x1="480" y1="234" x2="480" y2="286" stroke="{INK}" stroke-width="2.5" marker-start="url(#a)" marker-end="url(#a)"/>',
             text(496, 266, 'they share the work', 16)]
    save('how-it-works', 470, 'How does a big AI fit on an old graphics card?', 'The model is split between two kinds of memory.', body,
         'These models are made of many small "experts". Only a few are needed for each word.')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for draw in (hero, cards, engine, duel, memory, reasoning, thinking, waiting, how):
        draw()
