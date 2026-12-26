import re

html = open('index.html', encoding='utf-8').read()

cards = re.findall(r'class="project-card[^"]*"', html)
print('Total project-card articles:', len(cards))

gh = re.findall(r'href="(https://github.com/[^"]+)"', html)
print('GitHub links:')
for g in gh:
    print('  ', g)

imgs = re.findall(r'class="project-img"', html)
print('Project images:', len(imgs))

nums = re.findall(r'<div class="project-number">(\d+)</div>', html)
print('Project numbers:', nums)

placeholders = re.findall(r'href="#"[^>]*aria-label="GitHub repository', html)
print('Remaining placeholder GitHub links:', len(placeholders))
