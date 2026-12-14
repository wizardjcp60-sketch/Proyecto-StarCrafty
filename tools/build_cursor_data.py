#!/usr/bin/env python3
"""build_cursor_data.py - junta todos los cursores en js/cursores_data.js (1 descarga en vez de ~60).
Si cambias un cursor de assets/images/cursors/, vuelve a ejecutar:  python3 tools/build_cursor_data.py"""
import os, re, glob, base64, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = open(os.path.join(ROOT, 'js/config.js'), encoding='utf-8').read()
m = re.search(r'CURSORS\s*:\s*\{.*?\bscale\s*:\s*(\d)', cfg, re.S)
S = 1 if m and m.group(1) == '1' else 2   # solo el tamano que usa el juego
data = {os.path.relpath(f, ROOT).replace(os.sep, '/'): 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
        for f in sorted(glob.glob(os.path.join(ROOT, 'assets/images/cursors/x%d/*.png' % S)))}
with open(os.path.join(ROOT, 'js/cursores_data.js'), 'w', encoding='utf-8') as f:
    f.write('/* generado por tools/build_cursor_data.py - no editar a mano */\nwindow.CURSOR_EMBED=' + json.dumps(data, separators=(',', ':')) + ';\n')
print('OK  js/cursores_data.js  %d cursores' % len(data))
