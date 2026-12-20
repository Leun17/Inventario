# Uso: python3 tools/hacer-catalogo.py respaldo.json
# Toma SOLO los productos (nombre y precio) de un respaldo de Caja Rápida y genera www/catalogo.js,
# que va dentro de la app para usarse sin internet. Ventas, clientes y fiado NO se incluyen.
import json,re,sys
P=json.load(open(sys.argv[1],encoding='utf-8')).get('productos',{})
base={}
try:
    s=open('www/catalogo.js',encoding='utf-8').read();base=json.loads(s[s.index('{'):s.rindex('}')+1])
except Exception: pass
n0=len(base)
for c,p in P.items():
    if not re.fullmatch(r'\d{6,14}',c):continue
    n=str(p.get('n','')).strip()[:60]
    if not n:continue
    pr=p.get('precio');pr=round(float(pr),2) if isinstance(pr,(int,float)) and pr>0 else None
    base[c]=[n,pr]
out='// Catálogo base incluido en la app (se usa sin internet). Se genera con tools/hacer-catalogo.py\nwindow.CATALOGO_BASE='+json.dumps(dict(sorted(base.items())),ensure_ascii=False,separators=(',',':'))+';\n'
open('www/catalogo.js','w',encoding='utf-8').write(out)
print(f'{len(base)} productos en el catálogo ({len(base)-n0} nuevos)')
