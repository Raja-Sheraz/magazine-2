# Builds beehiiv-snippet.html from index.html:
# drops <html>/<head>/<body> wrappers (beehiiv wants the body only) and
# points img/ at the live server folder. Run: python3 make-snippet.py
import re, pathlib
BASE = "https://console.trvler.co/email/welcome/r5/"
here = pathlib.Path(__file__).parent
s = (here / "index.html").read_text()
style = re.search(r"<style>.*?</style>", s, re.S).group(0)
body = re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1).strip("\n")
out = style + "\n" + body + "\n"
out = out.replace('src="img/', 'src="' + BASE)
(here / "beehiiv-snippet.html").write_text(out)
print("beehiiv-snippet.html written,", len(out.encode()), "bytes")
