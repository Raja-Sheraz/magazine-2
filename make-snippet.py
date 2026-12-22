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
# Email only: a small "View in browser" link at the very top that opens the clean browser page
# (GitHub Pages). The browser page itself (index.html) does not show it.
VIEW_URL = "https://raja-sheraz.github.io/magazine-2/?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=issue-02"
VIB = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;background:#FFFFFF;">'
       '<tr><td align="center" style="padding:10px 12px 6px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:16px;color:#6B7280;">'
       '<a href="' + VIEW_URL + '" target="_blank" style="color:#6B7280;text-decoration:underline;font-style:normal;">View in browser</a>'
       '</td></tr></table>\n')
pre_end = out.index("</div>", out.index("display:none;max-height:0")) + len("</div>\n")
out = out[:pre_end] + VIB + out[pre_end:]
out = out.replace('src="img/', 'src="' + BASE)
out = out.replace('background="img/', 'background="' + BASE)
out = out.replace("url('img/", "url('" + BASE)
assert "img/" not in out.replace(BASE, ""), "a local img/ path is left in the snippet"
(here / "beehiiv-snippet.html").write_text(out)
print("beehiiv-snippet.html written,", len(out.encode()), "bytes")
