p = 'style.css'
with open(p, encoding='utf-8') as f:
    lines = f.read().split('\n')

# Lines to remove (1-based), bottom-up so indices stay valid
ranges = [
    (3104, 3110),  # .project-card--featured { grid-column: span 1; } + .project-card--featured .project-thumb { height: 220px; }
    (2977, 2979),  # .project-card--featured { grid-column: span 2; }
    (1720, 1722),  # .project-card--featured .thumb-initials { font-size: 4.4rem; }
    (1683, 1685),  # .project-card--featured .project-thumb { height: 280px; }
    (1650, 1652),  # .project-card--featured { grid-column: span 2; }
]

# Verify contents before deleting
for start, end in ranges:
    print('Range', start, '-', end)
    for i in range(start - 1, end):
        print('   ', repr(lines[i]))
    # assert featured mentioned
    blob = '\n'.join(lines[start - 1:end])
    assert 'project-card--featured' in blob

# Delete bottom-up
for start, end in sorted(ranges, reverse=True):
    del lines[start - 1:end]

with open(p, 'w', encoding='utf-8', newline='') as f:
    f.write('\n'.join(lines))

# Collapse >2 blank lines
import re
content = open(p, encoding='utf-8').read()
content = re.sub(r'\n{3,}', '\n\n', content)
with open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(content)

print('OK: featured CSS rules removed')
