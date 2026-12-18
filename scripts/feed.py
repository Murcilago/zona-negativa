import urllib.request, xml.etree.ElementTree as ET, json
queries=["tecnologia","inteligência artificial","segurança da informação","meio ambiente","astronomia"]
out={}
for q in queries:
    url=f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    root=ET.fromstring(urllib.request.urlopen(req,timeout=30).read())
    out[q]=[{"titulo":i.findtext("title"),"link":i.findtext("link")} for i in root.iter("item")][:5]
json.dump(out,open("feed.json","w"),ensure_ascii=False,indent=1)
