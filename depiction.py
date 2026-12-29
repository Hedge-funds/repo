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
    if version != '0.0.6':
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
<body><h2>Что нового в 0.0.6</h2><p>Теперь watchdog параллельно проверяет CommCenterClassic и containermanagerd за 8 секунд и перезапускает только службу, проверка которой превысила лимит. Между перезапусками каждой службы проходит минимум 60 секунд. Пауза между запросами сокращена с 60 до 25 секунд, ThrottleInterval — с 60 до 20 секунд.</p><h2 lang="ru">Описание · {version}</h2><p lang="ru">{escape(ru)}</p>
<h2>What’s new in 0.0.6</h2><p>The watchdog now checks CommCenterClassic and containermanagerd in parallel with a shared 8-second timeout. Only a service whose check times out is restarted, with separate 60-second cooldowns. The trigger cooldown drops from 60 to 25 seconds and ThrottleInterval from 60 to 20 seconds.</p><h2>English</h2><p>{escape(en)}</p></body></html>
"""
    Path('nsr-006.html').write_bytes(page.encode('ascii','xmlcharrefreplace'))
    blocks[i] += '\nDepiction: https://hedge-funds.github.io/repo/nsr-006.html'
index.write_text('\n\n'.join(blocks))
