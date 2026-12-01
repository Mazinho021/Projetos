"""Gera filme/index.html e filme/compositions/assinatura.html a partir dos modelos,
embutindo os traçados do logo (assim o render não depende de buscar arquivos)."""
import json
L = json.load(open('assets/logo-paths.json'))
w = L['wordmark']
idx = open('tools/modelos/index.html').read().replace('__LOGO__', json.dumps(L, separators=(',', ':')))
open('filme/index.html', 'w').write(idx)
a = open('tools/modelos/assinatura.html').read()
for k, v in {'__WORD__': w['word'], '__ACC_OUT__': w['accentOutline'], '__ACC_IN__': w['accentFill'],
             '__CREATIVE__': w['creative'], '__DOT__': w['dot']}.items():
    a = a.replace(k, v)
open('filme/compositions/assinatura.html', 'w').write(a)
print('ok')
