"""Ve se o canal do El Gato esta ao vivo no YouTube e grava status.json so quando muda."""
import datetime, json, sys, urllib.request

def ao_vivo(canal):
    # A aba "Ao vivo" do canal mostra um selo LIVE na transmissao que esta no ar
    req = urllib.request.Request(f"https://www.youtube.com/{canal}/streams", headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x64) AppleWebKit/537.36 Chrome/140 Safari/537.36",
        "Accept-Language": "en", "Cookie": "SOCS=CAI"})
    h = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    if '"externalId":"UC' not in h:
        raise SystemExit("YouTube nao respondeu como esperado; status mantido")
    return "THUMBNAIL_OVERLAY_BADGE_STYLE_LIVE" in h or "BADGE_STYLE_TYPE_LIVE_NOW" in h

if __name__ == "__main__":
    canal = sys.argv[1] if len(sys.argv) > 1 else "@RodrigoF"
    agora = ao_vivo(canal)
    print(canal, "ao vivo" if agora else "fora do ar")
    if len(sys.argv) == 1:
        if json.load(open("status.json"))["youtube"] != agora:
            json.dump({"youtube": agora, "desde": datetime.datetime.now(datetime.timezone.utc).isoformat()}, open("status.json", "w"))
