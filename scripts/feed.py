# Gerador do feed de Notícias — Zona Negativa
# Busca 24 temas no Google Notícias (RSS) e grava feed.json (5 itens por tema).
# Executado sozinho pelo GitHub Actions a cada 6 horas; ver DOCUMENTACAO.md.
import urllib.request, xml.etree.ElementTree as ET, json
queries=["tecnologia","inteligência artificial","segurança da informação","telecomunicações","redes de computadores","meio ambiente","sustentabilidade","gestão ambiental","reciclagem","astronomia","ciência","filosofia","música","heavy metal","idade antiga","arqueologia","ufologia","ocultismo","literatura","poesia","astronautas antigos","música minimalista","cultura do café","Viamão"]
out={}
for q in queries:
    url=f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    root=ET.fromstring(urllib.request.urlopen(req,timeout=30).read())
    out[q]=[{"titulo":i.findtext("title"),"link":i.findtext("link")} for i in root.iter("item")][:5]
json.dump(out,open("feed.json","w"),ensure_ascii=False,indent=1)
