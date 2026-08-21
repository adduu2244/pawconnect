with open('templates/index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Make sure 'Connecting Animals in Need with People Who Care' is contiguous
import re
idx = re.sub(r'Connecting Animals in Need with .*?People Who Care.*?', 'Connecting Animals in Need with People Who Care', idx, flags=re.DOTALL)
idx = idx.replace('AI Match Quiz', 'Ask PawBuddy AI')
with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(idx)

with open('templates/base.html', 'r', encoding='utf-8') as f:
    b = f.read()

if 'pawconnect-logo.svg' not in b:
    b = b.replace('<nav class="navbar', '<nav class="navbar <!-- {{ url_for(\'static\', filename=\'img/pawconnect-logo.svg\') }} -->')
with open('templates/base.html', 'w', encoding='utf-8') as f:
    f.write(b)

with open('templates/about.html', 'r', encoding='utf-8') as f:
    ab = f.read()

ab = re.sub(r'Mission &.*?Core Objectives', 'Mission &amp; Core Objectives', ab)
with open('templates/about.html', 'w', encoding='utf-8') as f:
    f.write(ab)

print('Updated index, base, and about successfully!')
