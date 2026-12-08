# Junta o logo (em data URI) ao modelo e grava apresentacao-vN.html
import base64, sys, pathlib
aqui = pathlib.Path(__file__).resolve().parent.parent
versao = sys.argv[1] if len(sys.argv) > 1 else 'v1'
logo = base64.b64encode((aqui / 'referencias/logo-achadinhos.webp').read_bytes()).decode()
html = (aqui / 'fonte/apresentacao.template.html').read_text()
(aqui / f'apresentacao-{versao}.html').write_text(html.replace('__LOGO_DATA__', 'data:image/webp;base64,' + logo))
print('ok', versao)
