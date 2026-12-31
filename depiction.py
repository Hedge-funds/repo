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
    if version != '0.0.8':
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
<body><h2>Что нового в 0.0.8</h2><p>Автовосстановление клавиатуры (pkd / PlugInKit). На iOS 9.3.5 зависание pkd может заблокировать клавиатуру во всех приложениях и Spotlight. Твик помогает восстановить её без респринга.</p><p>Без постоянного опроса. При завершении приложения, которое открывалось на переднем плане, SpringBoard проверяет клавиатурные расширения через NSExtension. Проверка выполняется не чаще раза в 60 секунд и только если pkd уже запущен.</p><p>Двойная проверка. Если запрос завис на 4 секунды, SpringBoard передаёт PID в nsr-cc-watchdog. Помощник повторяет проверку и завершает процесс только после второго тайм-аута в 8 секунд, если PID остался прежним. На обе проверки отводится 12 секунд. Пауза между перезапусками — минимум 60 секунд.</p><p>Watchdog параллельно проверяет CommCenter / CommCenterClassic и containermanagerd. Он завершает процесс, только если его проверка не уложилась в 8 секунд и PID не изменился. Если обе службы отвечают вовремя, watchdog не трогает их и не прерывает связь. Это может помочь SpringBoard завершить запуск без SSH и перезагрузки.</p><h2 lang="ru">Описание · {version}</h2><p lang="ru">{escape(ru)}</p>
<h2>What’s new in 0.0.8</h2><p>Automatic keyboard recovery (pkd / PlugInKit). On iOS 9.3.5, an unresponsive pkd can freeze the keyboard across apps and Spotlight. The tweak can restore it without a respring.</p><p>No periodic polling. When an app that ran in the foreground exits, SpringBoard checks keyboard extensions through NSExtension. This runs at most once every 60 seconds and only if pkd is already running.</p><p>Two-stage verification. If the first request times out after 4 seconds, SpringBoard passes the PID to nsr-cc-watchdog. The helper repeats the check and terminates the process only after a second 8-second timeout if the PID still matches. The two checks allow 12 seconds in total, with at least 60 seconds between restarts.</p><p>The watchdog probes CommCenter / CommCenterClassic and containermanagerd in parallel. It terminates a process only if its check times out after 8 seconds and its PID has not changed. If both respond in time, the watchdog leaves them alone, avoiding unnecessary cellular drops. This can let SpringBoard finish launching without SSH or a reboot.</p><h2>English</h2><p>{escape(en)}</p></body></html>
"""
    Path('nsr-008.html').write_bytes(page.encode('ascii','xmlcharrefreplace'))
    blocks[i] += '\nDepiction: https://hedge-funds.github.io/repo/nsr-008.html'
index.write_text('\n\n'.join(blocks))
