import re, io

p = 'index.html'
with io.open(p, encoding='utf-8') as f:
    html = f.read()

# Find the grid open and close
grid_start = html.index('<div class="projects-grid">')
grid_end = html.index('</div>', grid_start)  # this finds the closing </div> of the grid
# Actually there may be nested divs, but project-card doesn't contain </div> alone on its own line with indentation? 
# Let's just find the closing </div> that comes right before projects-note
grid_close_marker = '<p class="projects-note"'
note_pos = html.index(grid_close_marker, grid_start)
grid_section_end = html.rindex('</div>', grid_start, note_pos)
print(f'Grid section: {grid_start} to {grid_section_end}')

# Extract grid content between <div class="projects-grid"> and </div>
grid_open = '<div class="projects-grid">'
grid_close_tag = '</div>'
grid_content = html[grid_start + len(grid_open):grid_section_end]

# Split into blocks by comment markers <!-- Project N -->
# Each block: comment + article card
blocks = []
# Find all comment positions
comments = list(re.finditer(r'<!-- Project \d+ -->', grid_content))
for i, m in enumerate(comments):
    cstart = m.start()
    cend = comments[i + 1].start() if i + 1 < len(comments) else len(grid_content)
    block = grid_content[cstart:cend]
    blocks.append(block)
    print(f'Block {i+1}: starts with {block[:60]!r} ... ends with ...{block[-60:]}')
    print(f'  Number div: {re.search(r"<div class=\"project-number\">(\\d+)</div>", block).group(1) if re.search(r\"<div class=\"project-number\">(\\d+)</div>\", block) else \"NOT FOUND\"}')

