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



def table(name):
    with (ROOT / 'data' / f'{name}.csv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


ROWS = {r['model']: r for r in table('results')}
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
         [(name, float(r['average_tps']), f"{float(r['average_tps']):.0f}")
          for name, r in zip(('Old engine', 'Strata', 'Strata + MTP'), table('engine'))], 'tokens/s', 80, 2,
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
            text(48, 66, 'GTX 1080 TI IN 2026  •  11 GB  •  LOCAL AI BENCHMARK', 16, TEAL, 700),
            text(48, 122, '1080 Ti runs a 35B AI at 72 tokens/s', 46, weight=700),
            text(48, 160, 'A 2017 graphics card, sharing the work with normal PC memory. No monthly fee.', 20, SOFT)]
    for i, (big, small, line) in enumerate((('2.5x', 'faster', 'than our old AI engine'), ('15/15', 'tasks', 'coded by the best model'),
                                             ('256K', 'tokens', 'read in one go'), ('3', 'chats', 'answered together'))):
        x = 48 + i * 220
        body += [f'<rect x="{x}" y="194" width="206" height="122" rx="16" fill="#fff" fill-opacity=".07"/>',
                 text(x + 18, 246, big, 40, TEAL, 700),
                 text(x + 30 + len(big) * 24 - 11 * big.count('.') - 11 * big.count('/'), 246, small, 16, weight=700), text(x + 18, 286, line, 16, SOFT)]
    save('banner', 350, 'GTX 1080 Ti in 2026: a 35B AI at 72 tokens/s', '2.5x faster than our old engine, 15 of 15 coding tasks solved by the best model, 256K tokens read in one go, 3 chats answered together', body, heading=False)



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
    data = [(r['model'], *(int(r[k]) for k in ('exact', 'extra_words', 'cut_off', 'wrong'))) for r in table('puzzle_review')]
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
    rows = {(r['model'], r['thinking']): r for r in table('thinking')}
    names = ['ISTA Flash', 'Unsloth XS', 'Nu0p', 'Original Qwen4', 'Qwen3.6']
    body = legend([(MUTED, 'Thinking off'), (BLUE, 'Thinking on'), (TEAL, 'Extra right answers after a longer limit')])
    x0, scale = 240, 560 / 24
    body.append(f'<line x1="{x0}" y1="130" x2="{x0}" y2="{136 + len(names) * 72 - 12}" stroke="{AXIS}"/>')
    for i, label in enumerate(names):
        y = 136 + i * 72
        body.append(text(x0 - 14, y + 32, label, anchor='end'))
        for j, (mode, color) in enumerate((('off', MUTED), ('on', BLUE))):
            r = rows[label, mode]
            first, extra = int(r['right_24']), int(r['right_on_retry'] or 0)
            end = x0 + (first + extra) * scale
            if extra:
                body.append(bar(x0 + first * scale + 2, y + j * 26, extra * scale - 2, 24, TEAL))
            body += [bar(x0, y + j * 26, first * scale, 24, color),
                     text(end + 10, y + j * 26 + 18, f'{first} + {extra} = {first + extra} of 24' if extra else f'{first} of 24', 16, weight=600)]
    save('thinking', 542, 'Does "thinking" first help?', '24 harder puzzles. Longer bar = more right answers.', body,
         'First try: 2,048 tokens per reply. Cut-off replies of Nu0p and Unsloth XS got a second try with 4,096.')


def waiting():
    points = [(int(r['document_tokens']), float(r['first_word_s'])) for r in table('waiting')]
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


def clock(seconds):
    return f'{seconds:.0f} s' if seconds < 60 else f'{int(round(seconds)) // 60} min {int(round(seconds)) % 60:02d} s'


def chat_rows(where, model, context, kind, chats):
    """The first matching run, in the order the answers started."""
    rows = [r for r in table('chats') if (r['where'], r['model'], r['context_k'], r['kind'], r['chats']) == (where, model, str(context), kind, str(chats))]
    return [r for r in rows if r['run'] == rows[0]['run']]


def span(x0, scale, y, start, end, h, fill):
    return f'<rect x="{x0 + start * scale:.1f}" y="{y}" width="{max((end - start) * scale - 1, 2):.1f}" height="{h}" rx="3" fill="{fill}"/>'


def chats():
    body = legend([(MUTED, 'Waiting for the first word'), (TEAL, 'Answer appearing')])
    x0, scale, y = 240, 640 / 15, 146
    bottom = y + 3 * 34 + 3 * 34 + 2 * 16
    for t in (0, 5, 10, 15):
        body += [f'<line x1="{x0 + t * scale:.1f}" y1="134" x2="{x0 + t * scale:.1f}" y2="{bottom}" stroke="{AXIS if t == 0 else GRID}"/>',
                 text(x0 + t * scale, bottom + 24, f'{t} s', 16, SOFT, anchor='middle')]
    for n in (1, 2, 3):
        rows = chat_rows('live server', 'Nu0p Q4_K_M', 128, 'short', n)
        body.append(text(x0 - 14, y + 17 * n + 3, f'{n} chat{"s" if n > 1 else ""} at once', anchor='end', weight=600))
        for r in rows:
            first, end = float(r['first_word_s']), float(r['finished_s'])
            body += [span(x0, scale, y, 0, first, 24, MUTED), span(x0, scale, y, first, end, 24, TEAL),
                     text(x0 + end * scale + 8, y + 18, f'{end:.1f} s', 16, weight=600)]
            y += 34
        y += 16
    save('three-chats', bottom + 72, 'Three chats at once: nobody waits long to start', 'Three people press Enter together. Short questions, Nu0p model.', body,
         'Every answer was right. Sharing does not make the card faster: three chats together take two to three times as long as one.')


def queue():
    body = legend([(MUTED, 'Waiting in line'), (BLUE, 'Reading the document'), (TEAL, 'Writing the answer')])
    x0, scale, y = 240, 610 / 360, 170
    bottom = 170 + 2 * 3 * 34 + 44
    for t in range(0, 361, 60):
        body += [*(f'<line x1="{x0 + t * scale:.1f}" y1="{top}" x2="{x0 + t * scale:.1f}" y2="{top + 102}" stroke="{AXIS if t == 0 else GRID}"/>' for top in (166, 312)),
                 text(x0 + t * scale, bottom + 24, f'{t // 60} min', 16, SOFT, anchor='middle')]
    for context, size in ((128, '43,000'), (256, '87,000')):
        body.append(text(32, y - 10, f'{context}K setup: three documents of about {size} tokens', 17, SOFT, 600))
        ready = 0
        for i, r in enumerate(chat_rows('test copy', 'Nu0p Q4_K_M', context, 'long', 3)):
            first, end = float(r['first_word_s']), float(r['finished_s'])
            body += [text(x0 - 14, y + 18, f'Document {i + 1}', anchor='end')]
            if ready:
                body.append(span(x0, scale, y, 0, ready, 24, MUTED))
            body += [span(x0, scale, y, ready, first, 24, BLUE), span(x0, scale, y, first, end, 24, TEAL),
                     text(x0 + end * scale + 8, y + 18, clock(first), 16, weight=600)]
            ready = first
            y += 34
        y += 44
    save('long-queue', bottom + 72, 'Three long documents: they wait in line', 'The time beside each bar is when its first word appeared. Nu0p model.', body,
         'We measured the first word and the end. The split between waiting and reading is worked out from those times.')


def longest():
    data = []
    for name, model in (('Nu0p', 'Nu0p Q4_K_M'), ('Unsloth XS', 'Unsloth UD-IQ4_XS')):
        for context in (128, 256):
            r, = chat_rows('test copy', model, context, 'long', 1)
            data.append((f'{name}, {context}K', float(r['first_word_s']), clock(float(r['first_word_s']))))
    data.sort(key=lambda d: d[1])
    bars('longest-read', 'The biggest documents we could load', 'Wait for the first word when the memory is almost full. Shorter bar = better.', data, '', 560, 0,
         'About 130,600 tokens for 128K and 261,700 for 256K. All four found the three hidden codes.')


def context_memory():
    rows = [r for r in table('context_memory') if r['model'] == 'Nu0p Q4_K_M']
    body = legend([(BLUE, 'Memory for one chat'), (TEAL, 'Free for the AI model'), (ORANGE, 'Free, but not enough')])
    x0, scale = 170, 480 / 7
    for i, r in enumerate(rows):
        y, x, ok = 140 + i * 66, x0, r['result'].startswith('passed')
        size, free = float(r['gib_per_slot']) * scale, float(r['free_after_slots_gib']) * scale
        body.append(text(x0 - 16, y + 28, f"{r['context_k']}K", 21, weight=700, anchor='end'))
        for n in range(int(r['slots_that_fit'])):
            body += [f'<rect x="{x:.1f}" y="{y}" width="{size - 3:.1f}" height="42" rx="6" fill="{BLUE}"/>', text(x + size / 2 - 1, y + 27, f'chat {n + 1}', 16, weight=600, anchor='middle')]
            x += size
        body += [f'<rect x="{x:.1f}" y="{y}" width="{free - 3:.1f}" height="42" rx="6" fill="{TEAL if ok else ORANGE}"/>',
                 text(x + free / 2 - 1, y + 27, f"{float(r['free_after_slots_gib']):.1f}", 16, DARK, 700, 'middle'),
                 text(674, y + 27, {'passed': '✓ Works, 3 chats together', 'did not start': '✕ Did not start', 'started but requests failed': '✕ Started, then failed',
                                    'passed one at a time': '✓ Works, 1 chat at a time'}[r['result']], 17, TEAL if ok else '#ffab7a', 700)]
    save('context-memory', 460, 'Why 256K works, but 160K does not', 'Graphics card memory in GB (GiB), after the fixed parts of the model are loaded. Nu0p model.', body,
         'At 256K only one chat fits, so the engine turns sharing off. That leaves more room for the model itself.')


def shade(share):
    low, high = (28, 44, 78), (38, 116, 206)
    return '#' + ''.join(f'{round(a + (b - a) * max(0, min(1, share))):02x}' for a, b in zip(low, high))


SETUPS = [('Nu0p mtp', 'Nu0p + MTP'), ('OBLITERATED mtp', 'OBLITERATED + MTP'), ('Masterissix mtp', 'Masterissix + MTP'), ('Satellitedown mtp', 'Satellitedown + MTP'),
          ('UD-IQ4_NL MTP', 'Original Qwen4 + MTP'), ('OBLITERATED plain', 'OBLITERATED'), ('Satellitedown plain', 'Satellitedown'), ('Masterissix plain', 'Masterissix'),
          ('Nu0p plain', 'Nu0p'), ('Qwen3.6', 'Qwen3.6 + MTP'), ('ISTA Flash', 'ISTA Flash + MTP')]


def grid(name, title, subtitle, columns, note):
    """A table where a brighter cell means a better result. Each column: heading, key, best possible, suffix."""
    x0, cw, body = 250, 678 / len(columns), []
    for j, (head, *_) in enumerate(columns):
        body.append(text(x0 + cw * (j + .5), 122, head, 16, SOFT, 600, 'middle'))
    for i, (key, label) in enumerate(SETUPS):
        y = 134 + i * 40
        body.append(text(x0 - 14, y + 24, label, 17, anchor='end'))
        for j, (_, field, top, suffix) in enumerate(columns):
            value = ROWS[key][field]
            best = float(value) == max(float(r[field]) for r in ROWS.values())
            body += [f'<rect x="{x0 + cw * j + 1:.1f}" y="{y}" width="{cw - 2:.1f}" height="38" rx="5" fill="{shade(float(value) / top)}"{f" stroke={chr(34)}{TEAL}{chr(34)} stroke-width={chr(34)}2{chr(34)}" if best else ""}/>',
                     text(x0 + cw * (j + .5), y + 25, value + suffix, 17, weight=700 if best else 500, anchor='middle')]
    save(name, 134 + len(SETUPS) * 40 + 54, title, subtitle, body, note)


def speeds():
    grid('all-speeds', 'All 11 setups: speed in four kinds of work', 'Tokens per second. Brighter = faster. Green outline = best in that column.',
         [('Coding', 'coding_tps', 75, ''), ('Writing', 'writing_tps', 75, ''), ('16K document', 'doc16k_tps', 75, ''), ('60K document', 'doc60k_tps', 75, '')],
         'Most setups stay close to full speed with a long document. Qwen3.6 drops from 39 to 4.')


def scores():
    grid('all-scores', 'All 11 setups: how many answers were right', 'Brighter = more right. Green outline = best in that column (ties included).',
         [('Tools', 'tools_20', 20, '/20'), ('Code', 'code_15', 15, '/15'), ('Arabic', 'arabic_10', 10, '/10'), ('English', 'english_10', 10, '/10')],
         'Small tests: a gap of one or two answers may be luck. Arabic and English were scored strictly.')


def mtp():
    body = legend([(MUTED, 'Without MTP'), (TEAL, 'With MTP')])
    x0, scale = 240, 560 / 80
    body.append(f'<line x1="{x0}" y1="130" x2="{x0}" y2="{136 + 4 * 72 - 12}" stroke="{AXIS}"/>')
    pairs = [(n, *(float(ROWS[f'{n} {m}']['coding_tps']) for m in ('plain', 'mtp'))) for n in ('Nu0p', 'Masterissix', 'Satellitedown', 'OBLITERATED')]
    for i, (label, plain, fast) in enumerate(sorted(pairs, key=lambda p: -p[2] / p[1])):
        y = 136 + i * 72
        body += [text(x0 - 14, y + 32, label, anchor='end'), bar(x0, y, plain * scale, 24, MUTED), bar(x0, y + 26, fast * scale, 24, TEAL),
                 text(x0 + plain * scale + 10, y + 18, f'{plain}', 16, weight=600), text(x0 + fast * scale + 10, y + 44, f'{fast}  (+{100 * (fast / plain - 1):.0f}%)', 16, weight=700)]
    save('mtp', 470, 'Guessing ahead (MTP) made every model faster', 'Coding speed in tokens per second, same model with and without MTP.', body,
         'About 3 of every 4 guesses were kept. It did not clearly change how many answers were right.')


def cpu():
    rows = [r for r in table('cpu_models') if r['round'] == '2' and r['threads'] == '8']
    rows.sort(key=lambda r: -int(r['first_word_label_16']))
    colors = [TEAL, ORANGE, '#e7a83a', GREY]
    body = legend(list(zip(colors, ['Right', 'Missed a real problem', 'False alarm', 'Other mistake'])))
    x0, scale = 170, 520 / 16
    body.append(text(828, 113, 'Speed', 16, SOFT, 600, 'middle'))
    for i, r in enumerate(rows):
        y, x = 138 + i * 54, x0
        right, missed, false = (int(r[k]) for k in ('first_word_label_16', 'missed_serious', 'false_alarms'))
        body.append(text(x0 - 14, y + 22, r['model'], anchor='end'))
        for color, n in zip(colors, (right, missed, false, 16 - right - missed - false)):
            if n:
                body += [f'<rect x="{x:.1f}" y="{y}" width="{n * scale - 2:.1f}" height="32" rx="3" fill="{color}"/>',
                         text(x + n * scale / 2 - 1, y + 22, n, 16, INK if color == GREY else DARK, 700, 'middle')]
                x += n * scale
        body.append(text(828, y + 22, f"{float(r['tps']):.0f} tokens/s", 17, weight=600, anchor='middle'))
    save('cpu-helper', 392, 'Can a tiny AI on the processor watch the server?', '16 server messages to label. No graphics card used, 8 processor threads.', body,
         'Only Qwen3 4B missed no real problem, but it raised 4 false alarms. Simple rules still do the real watching.')


def screening():
    rows = table('screening')
    x0, scale, step = 270, 560 / 90, 42
    end = 126 + step * len(rows)
    body = [f'<line x1="{x0}" y1="116" x2="{x0}" y2="{end - 4}" stroke="{AXIS}"/>', f'<line x1="{x0 + 10 * scale}" y1="116" x2="{x0 + 10 * scale}" y2="{end - 4}" stroke="{INK}" stroke-dasharray="5 4"/>',
            text(x0 + 10 * scale, 110, 'our limit: 10', 15, INK, 600, 'middle')]
    for i, r in enumerate(rows):
        y, v = 126 + i * step, float(r['tps'])
        ok, w = v >= 10, max(v * scale, 2)
        status = f"  ✓ {r['checks_3']} of 3 checks" if ok else ('  timed out' if r['result'] == 'timed out' else '')
        lx = x0 + w + 10 if ok else x0 + 10 * scale + 10
        body += [text(x0 - 14, y + 20, r['model'], 17, anchor='end'), bar(x0, y, w, 28, TEAL if ok else MUTED), text(lx, y + 20, f"{r['tps']}{status}", 17, weight=600)]
    save('screening', end + 70, 'Ten more models: a quick speed check', 'Writing speed in tokens per second, using the llama.cpp engine.', body + [
        text(32, end + 24, 'The slow ones ran with only 2 or 3 layers on the graphics card. Better settings could make them faster.', 15, SOFT)],
         'So this shows what was easy to run here. It does not rank the models.')


def server():
    body = ['<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
    body += box(32, 178, 200, 132, 'Your apps', ['chat page', 'coding helper', 'other programs'], '#22304f', AXIS)
    body += box(300, 178, 220, 132, 'Front door', ['one address for all', 'up to 3 chats at once', 'the rest wait in line'], '#123f3a', TEAL)
    body += box(620, 112, 308, 112, 'Local N0', ['Nu0p model: the fastest', '128K, reads pictures'])
    body += box(620, 264, 308, 112, 'Local XS', ['Unsloth model: close to the original', '128K, reads pictures'])
    body += box(300, 400, 220, 104, 'CPU helper', ['Qwen3 4B, small jobs', 'no graphics card'], '#472a1f', ORANGE)
    body += [arrow(234, 244, 296, 244), arrow(522, 226, 616, 170), arrow(522, 262, 616, 318),
             f'<path d="M132 312V452H296" fill="none" stroke="{INK}" stroke-width="2.5" marker-end="url(#a)"/>',
             text(774, 249, 'one of the two is loaded at a time', 16, SOFT, anchor='middle')]
    save('our-server', 560, 'How our home AI server is put together', 'Your apps talk to one address. It picks the model and keeps order.', body,
         'The graphics card holds one big model at a time. The small helper runs beside it on the processor.')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for draw in (hero, cards, engine, duel, memory, reasoning, thinking, waiting, how, chats, queue, longest,
                 context_memory, speeds, scores, mtp, cpu, screening, server):
        draw()
