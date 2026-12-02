import json,base64,os,shutil
b=json.load(open("bundle.json"))
out="_site"
shutil.rmtree(out,ignore_errors=True)
def w(p,data):
    d=os.path.join(out,p); os.makedirs(os.path.dirname(d) or out,exist_ok=True); open(d,"wb").write(data)
for p,v in b.items():
    if "b64" in v: w(p,base64.b64decode(v["b64"]))
for p,v in b.items():
    if "same" in v: w(p,open(os.path.join(out,v["same"]),"rb").read())
for f in ["admin.html","rep.html","index.html","zxing.min.js","leaflet.js"]:
    shutil.copy(f,os.path.join(out,f))
for d in ["admin","accountant","cashier","manager","orderclerk","storekeeper"]:
    shutil.copy("admin.html",os.path.join(out,d,"index.html"))
open(os.path.join(out,".nojekyll"),"w").close()
