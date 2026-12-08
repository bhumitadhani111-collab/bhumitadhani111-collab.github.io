"""Generate the logo and card art for Bhumi's Netflix-style portfolio."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = sys.argv[1]
OUT = sys.argv[2]
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
RED = (229, 9, 20)


def logo(text, path, size=420, arch=0.32, track=18):
    font = ImageFont.truetype(FONT, size)
    widths = [font.getbbox(ch)[2] - font.getbbox(ch)[0] if ch != " " else size * 0.28 for ch in text]
    W = int(sum(widths) + track * (len(text) - 1) + 40)
    H = int(size * 1.1)
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    x = 20
    for ch, w in zip(text, widths):
        if ch != " ":
            bb = font.getbbox(ch)
            d.text((x - bb[0], -bb[1] + 20), ch, font=font, fill=255)
        x += w + track
    a = np.array(img)
    ys, xs = np.nonzero(a)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = a.shape
    out_h = int(h * (1 + arch)) + 4
    out = np.zeros((out_h, w), dtype=np.uint8)
    c = (w - 1) / 2
    for col in range(w):
        t = (col - c) / c
        scale = 1 + arch * t * t
        top = int(round(arch * 0.12 * h * (1 - t * t)))
        nh = int(round(h * scale))
        column = Image.fromarray(a[:, col:col + 1]).resize((1, nh), Image.BILINEAR)
        seg = np.array(column)[:, 0]
        end = min(out_h, top + nh)
        out[top:end, col] = seg[: end - top]
    rgba = np.zeros((out_h, w, 4), dtype=np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = RED
    rgba[..., 3] = out
    im = Image.fromarray(rgba, "RGBA")
    pad = 40
    canvas = Image.new("RGBA", (w + pad * 2, out_h + pad * 2), (0, 0, 0, 0))
    canvas.paste(im, (pad, pad), im)
    canvas.save(path)


def card(title, subtitle, colors, path, W=640, H=360, tag=None):
    y, x = np.mgrid[0:H, 0:W]
    c1, c2 = np.array(colors[0], float), np.array(colors[1], float)
    t = np.clip((x / W) * 0.7 + (y / H) * 0.3, 0, 1)[..., None]
    base = c1 * (1 - t) + c2 * t
    # soft radial glow
    g = np.exp(-(((x - W * 0.78) / (W * 0.45)) ** 2 + ((y - H * 0.25) / (H * 0.6)) ** 2))[..., None]
    base = base + g * 60
    # vignette toward bottom-left for legibility
    v = np.clip((y / H) * 0.9 - (x / W) * 0.2, 0, 1)[..., None]
    base = base * (1 - 0.55 * v)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    # thin diagonal lines for texture
    for i in range(-H, W, 28):
        d.line([(i, H), (i + H, 0)], fill=(255, 255, 255), width=1)
    img = Image.blend(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB"), img, 0.06)
    d = ImageDraw.Draw(img)
    # B badge, top-left
    bf = ImageFont.truetype(FONT, 58)
    d.text((56, 26), "B", font=bf, fill=RED)
    if tag:
        tf = ImageFont.truetype(SANS_B, 15)
        tw = d.textlength(tag, font=tf)
        d.rounded_rectangle((W - tw - 80, 34, W - 56, 62), radius=4, fill=RED)
        d.text((W - tw - 68, 39), tag, font=tf, fill="white")
    if not title:
        img.save(path, quality=90)
        return
    size = 84
    font = ImageFont.truetype(FONT, size)
    while d.textlength(title, font=font) > W - 130 and size > 40:
        size -= 4
        font = ImageFont.truetype(FONT, size)
    ty = H - 84 - size
    d.text((60, ty), title, font=font, fill="white")
    if subtitle:
        sf = ImageFont.truetype(SANS, 20)
        d.text((62, H - 76), subtitle, font=sf, fill=(220, 220, 220))
    img.save(path, quality=90)


PALETTES = {
    "red": ((90, 8, 14), (20, 4, 6)),
    "blue": ((10, 40, 110), (5, 8, 25)),
    "teal": ((0, 90, 95), (4, 18, 24)),
    "purple": ((70, 20, 110), (12, 6, 26)),
    "amber": ((140, 70, 0), (26, 12, 2)),
    "green": ((10, 90, 50), (4, 20, 12)),
    "slate": ((55, 60, 75), (12, 12, 16)),
    "magenta": ((130, 10, 80), (24, 4, 18)),
}

if __name__ == "__main__":
    if "--logo" in sys.argv:
        logo("BHUMI TADHANI", f"{OUT}/logo-2.png")
    cards = [
        ("skills", "Skills", "AI, search, analytics", "blue", None),
        ("experience", "Experience", "Adobe / Flipkart / Cloudsphere", "red", "NEW SEASON"),
        ("projects", "Case Studies", "Products I have shipped", "purple", "TOP 10"),
        ("education", "Education", "Pace University / GTU", "amber", None),
        ("contact", "Contact Me", "Let's talk product", "teal", None),
        ("resume", "Resume", "One page, all the numbers", "slate", None),
        ("ai", "Agentic AI", "Adobe Experience Platform", "magenta", "NOW PLAYING"),
        ("search", "Search & Growth", "Flipkart, 2021 to 2023", "green", None),
        ("p-agentic", "Agentic AI Pilot", "Adobe Experience Platform", "magenta", None),
        ("p-rag", "RAG Assistant", "84% to 92% grounded", "blue", None),
        ("p-llm-eval", "LLM Model Routing", "Quality, latency, cost", "purple", None),
        ("p-responsible", "Responsible AI", "PII, consent, RBAC, audit", "slate", None),
        ("p-search", "Flipkart Search", "+6.5% CTR, 120K sessions", "green", None),
        ("p-seller", "Seller Hub", "-18% time to first listing", "amber", None),
        ("p-checkout", "Checkout Experiments", "+2.8% completion", "red", None),
        ("p-itops", "IT Event Prediction", "Azure ML, XGBoost", "teal", None),
        ("github", "GitHub Projects", "Things I build on weekends", "purple", None),
        ("g-falsehit", "falsehit", "LLM infrastructure", "magenta", None),
        ("g-fantrap", "fantrap", "Text-to-SQL guardrails", "blue", None),
        ("g-levelworth", "levelworth", "Pricing analytics", "amber", None),
        ("g-donorlapse", "donorlapse", "Customer analytics", "red", None),
        ("g-huffsite", "huffsite", "Location analytics", "green", None),
        ("g-weathernorm", "weathernorm", "Program evaluation", "teal", None),
        ("g-eobacktest", "eobacktest", "Supply-chain analytics", "slate", None),
        ("g-rowseal", "rowseal", "Data security", "purple", None),
        ("g-killpoint", "killpoint", "Stream processing", "red", None),
        ("g-icetidy", "icetidy", "Lakehouse maintenance", "blue", None),
    ]
    for slug, title, sub, pal, tag in cards:
        card(title if slug[:2] in ("p-", "g-") else None, sub, PALETTES[pal], f"{OUT}/cards/{slug}.jpg", tag=None)
    print("done")
