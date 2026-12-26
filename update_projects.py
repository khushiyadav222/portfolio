import re, io

# ── 1. index.html: remove cards #01-#03 and renumber ──
p = 'index.html'
with io.open(p, encoding='utf-8') as f:
    lines = f.read().split('\n')

start = None
end = None
for idx, line in enumerate(lines):
    if '<!-- Featured project -->' in line:
        start = idx
    if '<!-- Project 4 -->' in line:
        end = idx
        break

assert start is not None and end is not None, 'markers not found'
removed = lines[start:end]
assert '<div class="project-number">01</div>' in '\n'.join(removed)
assert '<div class="project-number">02</div>' in '\n'.join(removed)
assert '<div class="project-number">03</div>' in '\n'.join(removed)
assert '<div class="project-number">04</div>' not in '\n'.join(removed)

lines = lines[:start] + lines[end:]

html = '\n'.join(lines)

# Renumber cards: 04->01, 05->02, 06->03, 07->04, 08->05
renum = {'04': '01', '05': '02', '06': '03', '07': '04', '08': '05'}
for old, new in renum.items():
    html = html.replace(
        '<div class="project-number">%s</div>' % old,
        '<div class="project-number">%s</div>' % new)

# Update comments
comments = {'<!-- Project 4 -->': '<!-- Project 1 -->',
            '<!-- Project 5 -->': '<!-- Project 2 -->',
            '<!-- Project 6 -->': '<!-- Project 3 -->',
            '<!-- Project 7 -->': '<!-- Project 4 -->',
            '<!-- Project 8 -->': '<!-- Project 5 -->'}
for old, new in comments.items():
    html = html.replace(old, new)

with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(html)

# ── 2. style.css: remove project-card--featured rules ──
p = 'style.css'
with io.open(p, encoding='utf-8') as f:
    css = f.read()

rules = [
    '.project-card--featured {\n  grid-column: span 2;\n}\n\n',
    '.project-card--featured .project-thumb {\n  height: 280px;\n}\n\n',
    '.project-card--featured .thumb-initials {\n  font-size: 4.4rem;\n}\n\n',
    '.project-card--featured {\n    grid-column: span 2;\n  }\n\n',
    '.project-card--featured {\n    grid-column: span 1;\n  }\n\n',
    '.project-card--featured .project-thumb {\n    height: 220px;\n  }\n\n',
]
for r in rules:
    assert r in css, 'rule not found: %r' % r
    css = css.replace(r, '')

# Collapse any accidental triple blank lines
css = re.sub(r'\n{3,}', '\n\n', css)

with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(css)

print('OK: cards removed & renumbered; featured CSS rules removed')
