# Aplica la marca AC3 al index.html compilado de overpass turbo. Uso: python3 marca_turbo.py <index.html> <logo.png>
import sys,base64
p,logo=sys.argv[1],sys.argv[2]
t=open(p).read()
if 'ac3-marca' in t: sys.exit('ya tiene la marca')
L='data:image/png;base64,'+base64.b64encode(open(logo,'rb').read()).decode()
css='''<style id="ac3-marca">
:root{--bulma-success-h:5deg;--bulma-success-s:100%;--bulma-success-l:68%;--bulma-success-invert-l:100%;
--bulma-link-h:231deg;--bulma-link-s:100%;--bulma-link-l:26%;--bulma-primary-h:231deg;--bulma-primary-s:100%;--bulma-primary-l:26%}
.navbar{border-bottom:3px solid #FF6B5D}
.button.is-success{color:#fff}
.navbar-brand a.navbar-item{color:#001487;font-weight:700}
.navbar .ac3-logo{height:26px;max-height:26px;margin-right:8px;opacity:1!important}
.ac3-logo-sep{color:#FF6B5D;margin:0 6px}
</style>'''
t=t.replace("script-src 'self';","script-src 'self' https://ac3colombia.github.io;",1)
t=t.replace('</head>',css+'\n<script src="https://ac3colombia.github.io/menu/ac3-menu.js" defer></script>\n</head>',1)
old='<a class="navbar-item" href="index.html">\n            overpass turbo'
assert t.count(old)==1,'no encuentro la marca'
t=t.replace(old,'<a class="navbar-item" href="https://www.ac3.org.co/" title="overpass turbo de AC3, Asociación de Cartografía Colaborativa de Colombia"><img class="ac3-logo" src="'+L+'" alt="AC3"></a>\n          <a class="navbar-item" href="index.html" style="display:none">\n            overpass turbo',1)
open(p,'w').write(t);print('ok')
