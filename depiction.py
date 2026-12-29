from pathlib import Path
from html import escape
index = Path('Packages')
blocks = index.read_text().split('\n\n')
for i, block in enumerate(blocks):
    if block.startswith('Package: com.fa8fkwv.fileprovidersandboxfix\nVersion: 1.0.0\n'):
        import re
        blocks[i] = re.sub(r'(?m)^Description: .*$', 'Description: Fixes errors when attaching photos and files on iOS 9 (32-bit, Carbon)', block) + '\nDepiction: https://hedge-funds.github.io/repo/fileprovider.html'
        continue
    if not block.startswith('Package: com.fa8fkwv.nsurlsession-recovery\n'):
        continue
    lines = block.splitlines()
    version = next(s[9:] for s in lines if s.startswith('Version: '))
    if version != '0.0.5':
        continue
    desc = block.split('\nDescription: ',1)[1].splitlines()
    body = []
    for line in desc[1:]:
        if not line.startswith(' '):
            break
        body.append(line.strip())
    en, ru = ' '.join(body).split(' . RU: ')
    page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NSURLSession Recovery</title>
<style>body{{margin:14px;font:15px/1.45 Helvetica,Arial;color:#252530;background:#fff}}
h2{{font-size:16px;color:#235a92;margin:0}}p{{margin:5px 0 18px}}</style></head>
<body><h2>Что нового в 0.0.5</h2><p>Если приложение зависло на заставке и завершилось через 12–45 секунд, твик теперь может проверить CoreTelephony, даже если система уже считала приложение открытым. После респринга отслеживание запусков начинается через 15 секунд вместо 60.</p><h2> lang="ru">Описание · {version}</h2><p lang="ru">{escape(ru)}</p>
<h2>What’s new in 0.0.5</h2><p>Apps that stall on the splash screen and exit after 12–45 seconds can now trigger a CoreTelephony check even after a foreground event. Launch tracking starts 15 seconds after respring instead of 60.</p><h2>English</h2><p>{escape(en)}</p></body></html>
"""
    Path('nsr-005.html').write_bytes(page.encode('ascii','xmlcharrefreplace'))
    blocks[i] += '\nDepiction: https://hedge-funds.github.io/repo/nsr-005.html'
index.write_text('\n\n'.join(blocks))
