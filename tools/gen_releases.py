"""Écrit Resources/releases.json : dernière release de chaque appli du catalogue, lue par `gh` (compte connecté, 5 000 appels/h).
mHUB s'en sert au premier lancement, pour ne pas dépasser les 60 appels anonymes par heure de l'API GitHub."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Resources")
cat = json.load(open(os.path.join(R, "catalogue.json"), encoding="utf-8"))

def lire(a):
    p = subprocess.run(["gh", "api", f"repos/{cat['owner']}/{a['repo']}/releases/latest"], capture_output=True, text=True, timeout=60)
    if p.returncode: return a["id"], None
    j = json.loads(p.stdout)
    zips = [x for x in j["assets"] if x["name"].endswith(".zip")]
    z = next((x for x in zips if "arm64" in x["name"]), zips[0] if zips else None)
    if not z: return a["id"], None
    return a["id"], {"tag": j["tag_name"], "version": j["tag_name"].strip("vV "), "asset": z["browser_download_url"], "size": z["size"], "date": j["published_at"]}

with ThreadPoolExecutor(8) as e: res = list(e.map(lire, [a for a in cat["apps"] if a.get("repo")]))
ko = [i for i, r in res if not r]
if ko: print("Sans release lisible :", ", ".join(ko), file=sys.stderr)
if len(ko) > len(res) // 2: sys.exit("GitHub n'a presque rien renvoyé : releases.json laissé tel quel.")
with open(os.path.join(R, "releases.json"), "w", encoding="utf-8") as f:
    json.dump({i: r for i, r in sorted(res) if r}, f, ensure_ascii=False, indent=1); f.write("\n")
print(len(res) - len(ko), "releases")
