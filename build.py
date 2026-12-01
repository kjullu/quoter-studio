#!/usr/bin/env python3
"""Build dist/index.html: index.html with fonts and the GIF encoder inlined,
so the page works with no network access (needed for the local artifact host)."""
import base64, hashlib, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
GIFENC = "https://cdn.jsdelivr.net/npm/gifenc@1.0.3/dist/gifenc.esm.js"
GIFENC_SHA384 = "P7/5O5/b1yQQnqgcqktjBKyP5irxx5L0p6ft3eD1i3ASjVm03RkbLOmZkKr6qFHb"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def inline_fonts(css_url: str) -> str:
    css = get(css_url).decode()
    out = []
    # Google splits each face into subsets; keep only "latin" (covers English + Danish).
    for block in re.findall(r"@font-face\s*{[^}]*}", css):
        rng = re.search(r"unicode-range:\s*([^;]+);", block)
        if rng and not rng.group(1).strip().startswith("U+0000-00FF"):
            continue
        url = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
        data = base64.b64encode(get(url)).decode()
        out.append(block.replace(url, f"data:font/woff2;base64,{data}"))
    return "\n".join(out)


src = (ROOT / "index.html").read_text()
icon = base64.b64encode((ROOT / "icon.svg").read_bytes()).decode()
src = src.replace('href="icon.svg"', f'href="data:image/svg+xml;base64,{icon}"', 1)

links = re.findall(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">\n', src)
faces = "\n".join(inline_fonts(u.replace("&amp;", "&")) for u in links)
src = re.sub(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts\.[^"]+"[^>]*>\n', "", src)

gif_bytes = get(GIFENC)
if base64.b64encode(hashlib.sha384(gif_bytes).digest()).decode() != GIFENC_SHA384:
    raise ValueError("gifenc download does not match the expected SHA-384 digest")
gif = gif_bytes.decode()
gif = re.sub(r"//# sourceMappingURL=.*", "", gif)
exports = re.search(r"export\{([^}]*)\};?", gif)
names = ", ".join(
    f"{alias.strip()}: {local.strip()}"
    for local, alias in (pair.split(" as ") for pair in exports.group(1).split(","))
    if alias.strip() != "default"
)
gif = gif[: exports.start()] + gif[exports.end():]
gif_script = f"<script>\nwindow.gifenc = (() => {{\n{gif}\nreturn {{ {names} }};\n}})();\n</script>\n"

src = src.replace("<style>", f"<style>\n{faces}\n</style>\n{gif_script}<style>", 1)
notices = (ROOT / "THIRD_PARTY_NOTICES.txt").read_text()
src = src.replace("</head>", f"<!--\n{notices}-->\n</head>", 1)

(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist" / "index.html").write_text(src)
print(f"dist/index.html: {len(src) / 1024:.0f} KB, {faces.count('@font-face')} font faces")
