# Regenerates the slug pages (/with-music/, /without-music/, /apple/, /google/ and combos)
# from index.html. Run after editing index.html:  python3 build-slugs.py
import os
src = open('index.html').read()
stores = {'apple': 'app-store', 'google': 'google-play'}
pages = [(m, s) for m in (None, 'with-music', 'without-music') for s in (None, 'apple', 'google') if m or s]
for m, s in pages:
    parts = [p for p in (m, s) if p]
    preset = {'root': '../' * len(parts)}
    if m: preset['music'] = 'on' if m == 'with-music' else 'off'
    if s: preset['store'] = s; preset['tab'] = stores[s]
    js = '{' + ','.join(f"{k}:'{v}'" for k, v in preset.items()) + '}'
    out = src.replace('<script>\n{', f'<script>window.PRESET={js}</script>\n<script>\n{{', 1)
    os.makedirs('/'.join(parts), exist_ok=True)
    open('/'.join(parts) + '/index.html', 'w').write(out)
    print('/' + '/'.join(parts) + '/')
