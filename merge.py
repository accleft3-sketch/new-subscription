import requests
with open("urls.txt","r",encoding="utf-8") as f:
    urls=[x.strip() for x in f if x.strip()]
cfg=[]
for u in urls:
    try:
        cfg+=requests.get(u,timeout=15).text.splitlines()
    except: pass
cfg=list(dict.fromkeys(cfg))
open("sub.txt","w",encoding="utf-8").write("\n".join(cfg))
