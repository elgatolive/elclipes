"""Rode depois de mexer nos scripts do index.html: refaz a lista de scripts permitidos (CSP)."""
import base64, hashlib, re
s = open("index.html", encoding="utf-8").read()
h = " ".join("'sha256-%s'" % base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()
             for x in re.findall(r"<script>(.*?)</script>", s, re.S))
csp = ("default-src 'none'; script-src " + h + " https://gc.zgo.at/count.v5.js; "
       "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' https://victorelclipes.goatcounter.com; "
       "connect-src 'self' https://kick.com/api/ https://raw.githubusercontent.com/elgatolive/ https://victorelclipes.goatcounter.com; "
       "base-uri 'none'; form-action 'none'")
tag = '<meta http-equiv="Content-Security-Policy" content="%s">' % csp
s = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', "", s)
s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + tag + "\n", 1)
assert tag in s
open("index.html", "w", encoding="utf-8").write(s)
