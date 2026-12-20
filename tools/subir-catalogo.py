# Uso: python3 tools/subir-catalogo.py
# Sube a Firestore (caja_catalogo) los productos de www/catalogo.js que todavía no existan.
# Solo crea; nunca cambia ni borra los que ya están (las reglas tampoco lo permiten).
import json,urllib.request,urllib.error,re
KEY=re.search(r"const FB=\{key:'([^']+)'",open('www/index.html',encoding='utf-8').read()).group(1);PROJ='entrenos-e6ea3'
s=open('www/catalogo.js',encoding='utf-8').read();cat=json.loads(s[s.index('{'):s.rindex('}')+1])
url=f'https://firestore.googleapis.com/v1/projects/{PROJ}/databases/(default)/documents:commit?key={KEY}'
ok=ya=mal=0;items=list(cat.items())
for i in range(0,len(items),1):
    c,(n,p)=items[i]
    w={'writes':[{'update':{'name':f'projects/{PROJ}/databases/(default)/documents/caja_catalogo/{c}','fields':{'n':{'stringValue':n},'p':{'doubleValue':p or 0}}},'updateTransforms':[{'fieldPath':'t','setToServerValue':'REQUEST_TIME'}],'currentDocument':{'exists':False}}]}
    rq=urllib.request.Request(url,data=json.dumps(w).encode(),headers={'Content-Type':'application/json'},method='POST')
    try:urllib.request.urlopen(rq,timeout=20);ok+=1
    except urllib.error.HTTPError as e:
        b=e.read().decode()[:200]
        if e.code==409 or 'ALREADY_EXISTS' in b:ya+=1
        else:
            mal+=1
            if mal<=3:print('error',c,e.code,b)
print(f'subidos {ok} · ya existían {ya} · con error {mal}')
