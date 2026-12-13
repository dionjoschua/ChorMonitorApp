# Baut die zwei getrennten Seiten: chor/ und technik/
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
app = (R/"src/app.html").read_text(encoding="utf-8")
for role, label, title in [("chor","Chor","ChorMonitor Chor"),("technik","Technik","ChorMonitor Technik")]:
    d = R/role; d.mkdir(exist_ok=True)
    (d/"index.html").write_text(app.replace("__ROLE__",role).replace("__LABEL__",label).replace("__TITLE__",title), encoding="utf-8")
    m = {"id":"./","name":title,"short_name":label,"description":"Live-Rückmeldung vom Chor an die Technik","start_url":"./","scope":"./",
         "display":"standalone","background_color":"#14161a","theme_color":"#14161a","lang":"de",
         "icons":[{"src":"../icon-192.png","sizes":"192x192","type":"image/png"},{"src":"../icon-512.png","sizes":"512x512","type":"image/png"},
                  {"src":"../icon-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
    (d/"manifest.webmanifest").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
