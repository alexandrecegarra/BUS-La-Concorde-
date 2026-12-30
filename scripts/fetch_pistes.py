"""Fetch Crans-Montana pistes and lifts from OpenStreetMap (ODbL) into data/pistes_osm.json."""
import json, pathlib, sys, time, urllib.parse, urllib.request
BBOX = "46.29,7.41,46.39,7.57"
Q = f"""[out:json][timeout:90];
(way["piste:type"="downhill"]({BBOX});relation["piste:type"="downhill"]({BBOX});
way["aerialway"]({BBOX});way["railway"="funicular"]({BBOX});
node["aerialway"="station"]({BBOX});nwr["amenity"="restaurant"](46.315,7.41,46.39,7.57););
out body geom;"""
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "pistes_osm.json"
for url in ("https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter"):
    for wait in (0, 30):
        time.sleep(wait)
        try:
            r = urllib.request.Request(url, urllib.parse.urlencode({"data": Q}).encode(),
                {"User-Agent": "la-concorde-guest-site/1.0 (github.com/alexandrecegarra)"})
            d = json.load(urllib.request.urlopen(r, timeout=120))
            if len(d["elements"]) > 30:
                OUT.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
                print("ok", url, len(d["elements"])); sys.exit(0)
            print("too few", url, d.get("remark"))
        except Exception as e:
            print("failed", url, e)
sys.exit("no source answered; previous file kept")
