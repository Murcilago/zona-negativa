# Gerador do feed de Notícias — Zona Negativa
# Busca 24 temas no Google Notícias (RSS) e grava feed.json (5 itens por tema).
# Executado sozinho pelo GitHub Actions a cada 6 horas; ver DOCUMENTACAO.md.
import urllib.request, urllib.error, xml.etree.ElementTree as ET, json, time, os
queries=["tecnologia","inteligência artificial","segurança da informação","telecomunicações","redes de computadores","meio ambiente","sustentabilidade","gestão ambiental","reciclagem","astronomia","ciência","filosofia","música","heavy metal","idade antiga","arqueologia","ufologia","ocultismo","literatura","poesia","astronautas antigos","música minimalista","cultura do café","Viamão"]
out={}
if os.path.exists("feed.json"):
    try: out=json.load(open("feed.json"))
    except Exception: out={}
for q in queries:
    url=f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
    for attempt in range(3):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
            root=ET.fromstring(urllib.request.urlopen(req,timeout=30).read())
            out[q]=[{"titulo":i.findtext("title"),"link":i.findtext("link")} for i in root.iter("item")][:5]
            break
        except Exception as e:
            print(q,"falhou",e)
            time.sleep(5*(attempt+1))
    time.sleep(2)
json.dump(out,open("feed.json","w"),ensure_ascii=False,indent=1)
