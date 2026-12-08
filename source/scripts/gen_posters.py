"""Card art for Bhumi's Netflix-style portfolio.

Every card gets its own illustration (no baked-in text: titles are drawn by the
page). Usage: python gen_posters.py <out_dir>   (writes <out_dir>/<slug>.jpg)
"""
import math
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
OUT_W, OUT_H = 960, 540
MONO = "C:/Windows/Fonts/consola.ttf"
MONOB = "C:/Windows/Fonts/consolab.ttf"


def hexc(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def rgba(c, a):
    return (c[0], c[1], c[2], a)


class Canvas:
    def __init__(self, c1, c2, glow, gx=0.66, gy=0.42, gk=0.45):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        self.y, self.x = y, x
        c1 = np.array(hexc(c1)[:3], np.float32)
        c2 = np.array(hexc(c2)[:3], np.float32)
        gc = np.array(hexc(glow)[:3], np.float32)
        t = np.clip(x / W * 0.6 + y / H * 0.4, 0, 1)[..., None]
        self.a = c1 * (1 - t) + c2 * t
        g = np.exp(-(((x - W * gx) / (W * 0.38)) ** 2 + ((y - H * gy) / (H * 0.6)) ** 2))[..., None]
        self.a += g * gc * gk

    def blob(self, cx, cy, r, col, k=1.0):
        g = np.exp(-(((self.x - cx) ** 2 + (self.y - cy) ** 2) / (r * r)))[..., None]
        self.a += g * np.array(hexc(col)[:3], np.float32) * k

    def add(self, layer, glow=(), sharp=True):
        arr = np.asarray(layer, np.float32)
        al = arr[..., 3:] / 255
        if glow:
            pm = Image.fromarray(np.clip(arr[..., :3] * al, 0, 255).astype(np.uint8), "RGB")
            for r, k in glow:
                self.a += np.asarray(pm.filter(ImageFilter.GaussianBlur(r)), np.float32) * k
        if sharp:
            self.a = self.a * (1 - al) + arr[..., :3] * al

    def finish(self, path):
        x, y = self.x, self.y
        v = 1 - 0.55 * np.clip(((x - W * 0.6) / (W * 0.8)) ** 2 + ((y - H * 0.45) / (H * 0.85)) ** 2, 0, 1)
        # quieter bottom-left, where the page puts the title
        q = 1 - 0.38 * np.clip((y / H - 0.5) / 0.5, 0, 1) * np.clip(1 - x / (W * 0.62), 0, 1)
        a = self.a * (v * q)[..., None]
        a += np.random.default_rng(7).normal(0, 3.5, (H, W, 1))
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")
        img.resize((OUT_W, OUT_H), Image.LANCZOS).save(path, quality=88, optimize=True, progressive=True)


def layer():
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return l, ImageDraw.Draw(l)


def paste_rot(dst, sub, angle, cx, cy):
    r = sub.rotate(angle, resample=Image.BICUBIC, expand=True)
    tmp = Image.new("RGBA", dst.size, (0, 0, 0, 0))
    tmp.paste(r, (int(cx - r.width / 2), int(cy - r.height / 2)))
    return Image.alpha_composite(dst, tmp)


def circ(d, cx, cy, r, **kw):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), **kw)


def dashed_circle(d, cx, cy, r, fill, width, n=48, duty=0.55):
    for i in range(n):
        a0 = 360 * i / n
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 / n * duty, fill=fill, width=width)


def bez(p0, p1, p2, p3, n=80):
    out = []
    for t in np.linspace(0, 1, n):
        u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


def dashed(d, pts, fill, width, dash=16, gap=12):
    on, left = True, dash
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        pos = 0.0
        while pos < seg:
            step = min(left, seg - pos)
            if on:
                t0, t1 = pos / seg, (pos + step) / seg
                d.line((x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1), fill=fill, width=width)
            pos += step
            left -= step
            if left <= 0:
                on = not on
                left = dash if on else gap


def heart(cx, cy, s):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 60):
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 16, cy - y * s / 16))
    return pts


def ellipse_pts(cx, cy, a, b, rot, n=120):
    c, s = math.cos(rot), math.sin(rot)
    return [(cx + a * math.cos(t) * c - b * math.sin(t) * s, cy + a * math.cos(t) * s + b * math.sin(t) * c)
            for t in np.linspace(0, 2 * math.pi, n)]


def arrowhead(d, tip, angle, size, fill):
    a1, a2 = angle + math.radians(150), angle - math.radians(150)
    d.polygon([tip, (tip[0] + size * math.cos(a1), tip[1] + size * math.sin(a1)),
               (tip[0] + size * math.cos(a2), tip[1] + size * math.sin(a2))], fill=fill)


# ---------------------------------------------------------------- GitHub repos

def falsehit(path):
    c = Canvas("#5a0a3c", "#120410", "#ff2d8a")
    cx, cy = W * 0.66, H * 0.45
    l, d = layer()
    for r in range(70, 460, 52):
        circ(d, cx, cy, r, outline=(255, 120, 190, 60), width=2)
    d.line((cx - 520, cy, cx + 520, cy), fill=(255, 150, 200, 45), width=2)
    d.line((cx, cy - 360, cx, cy + 360), fill=(255, 150, 200, 45), width=2)
    c.add(l, [(6, 0.6)])
    l, d = layer()
    dashed_circle(d, cx, cy, 196, (90, 240, 255, 255), 5, n=60)
    c.add(l, [(16, 1.4), (4, 0.8)])
    rng = random.Random(3)
    hits, miss, bad = layer(), layer(), layer()
    for _ in range(190):
        r = abs(rng.gauss(0, 175))
        a = rng.uniform(0, 2 * math.pi)
        x, y = cx + r * math.cos(a) * 1.15, cy + r * math.sin(a) * 0.95
        if r < 180:
            circ(hits[1], x, y, rng.uniform(3, 6.5), fill=(130, 245, 255, 255))
        else:
            circ(miss[1], x, y, rng.uniform(2.5, 5), fill=(255, 140, 200, 170))
    for _ in range(7):
        r, a = rng.uniform(50, 170), rng.uniform(0, 2 * math.pi)
        x, y = cx + r * math.cos(a) * 1.15, cy + r * math.sin(a) * 0.95
        s = 11
        bad[1].line((x - s, y - s, x + s, y + s), fill=(255, 60, 90, 255), width=5)
        bad[1].line((x - s, y + s, x + s, y - s), fill=(255, 60, 90, 255), width=5)
    c.add(miss[0], [(6, 0.8)])
    c.add(hits[0], [(10, 1.3)])
    c.add(bad[0], [(14, 2.0)])
    l, d = layer()
    circ(d, cx, cy, 9, fill=(255, 255, 255, 255))
    c.add(l, [(28, 3.0), (8, 2.0)])
    c.finish(path)


def fantrap(path):
    c = Canvas("#0a2470", "#040918", "#2f7bff")
    cx, cy = W * 0.68, H * 0.46
    rng = random.Random(5)
    toks = ["SELECT", "FROM", "WHERE", "JOIN", "GROUP BY", "SUM(amount)", "ar_balance", "invoice_id",
            "ORDER BY", "LIMIT 100", "HAVING", "customer", "aging_days", "ON", "AND", ">= 90",
            "COUNT(*)", "CASE", "WHEN", "END", "ledger", "due_date"]
    f = ImageFont.truetype(MONO, 22)
    l, d = layer()
    for col_x in range(int(W * 0.30), W, 118):
        y = rng.uniform(-200, 0)
        head = rng.uniform(0.2, 0.9)
        while y < H:
            t = abs((y / H) - head)
            a = int(max(25, 170 - t * 260))
            d.text((col_x, y), rng.choice(toks), font=f, fill=(110, 180, 255, a))
            y += 34
    c.add(l, [(3, 0.6)])
    shield = [(cx, cy - 175), (cx + 150, cy - 120), (cx + 138, cy + 25), (cx + 70, cy + 120),
              (cx, cy + 178), (cx - 70, cy + 120), (cx - 138, cy + 25), (cx - 150, cy - 120)]
    l, d = layer()
    d.polygon(shield, fill=(6, 16, 44, 238))
    c.add(l)
    l, d = layer()
    d.line(shield + [shield[0]], fill=(120, 225, 255, 255), width=7, joint="curve")
    d.line([(cx - 55, cy + 5), (cx - 12, cy + 50), (cx + 65, cy - 45)], fill=(120, 225, 255, 255), width=16, joint="curve")
    c.add(l, [(22, 1.6), (6, 1.0)])
    fb = ImageFont.truetype(MONOB, 26)
    l, d = layer()
    for (tx, ty, s) in [(cx - 330, cy - 100, "DROP TABLE"), (cx - 300, cy + 70, "DELETE *"), (cx + 175, cy + 150, "; --")]:
        d.text((tx, ty), s, font=fb, fill=(255, 80, 100, 255))
        w = d.textlength(s, font=fb)
        d.line((tx - 4, ty + 16, tx + w + 4, ty + 16), fill=(255, 210, 215, 255), width=3)
    c.add(l, [(12, 1.6)])
    c.finish(path)


def levelworth(path):
    c = Canvas("#6b3a00", "#140a02", "#ffae2a", gy=0.35)
    base, x0, bw, gap, depth = H * 0.82, W * 0.36, 66, 30, 22
    hs = [90, 130, 175, 220, 265, 310, 355, 400]
    l, d = layer()
    for i, h in enumerate(hs):
        x = x0 + i * (bw + gap)
        hot = i == 5
        a = 255 if hot else 120 + i * 12
        front = (255, 196, 90, a) if hot else (230, 140, 40, a)
        d.polygon([(x + bw, base - h), (x + bw + depth, base - h - depth), (x + bw + depth, base - depth), (x + bw, base)],
                  fill=(150, 80, 20, a))
        d.polygon([(x, base - h), (x + depth, base - h - depth), (x + bw + depth, base - h - depth), (x + bw, base - h)],
                  fill=(255, 220, 150, a))
        d.rectangle((x, base - h, x + bw, base), fill=front)
    c.add(l, [(18, 0.5)])
    pts = []
    for t in np.linspace(-0.3, 7.6, 120):
        px = x0 + t * (bw + gap) + bw / 2
        py = base - 120 - 300 * math.exp(-((t - 5) / 2.3) ** 2)
        pts.append((px, py))
    l, d = layer()
    d.line(pts, fill=(255, 235, 170, 255), width=6, joint="curve")
    px, py = x0 + 5 * (bw + gap) + bw / 2, base - 120 - 300
    circ(d, px, py, 14, fill=(255, 255, 255, 255))
    circ(d, px, py, 32, outline=(255, 230, 160, 255), width=4)
    fb = ImageFont.truetype(MONOB, 70)
    d.text((px - 20, py - 112), "$", font=fb, fill=(255, 225, 140, 255))
    c.add(l, [(20, 1.4), (5, 0.8)])
    c.finish(path)


def donorlapse(path):
    c = Canvas("#62081a", "#140306", "#ff3355")
    rng = random.Random(11)
    cols, rows, x0, y0, sx, sy = 11, 6, W * 0.37, H * 0.16, 72, 76
    lit, dim = layer(), layer()
    surv = [math.exp(-i / 5.5) for i in range(cols)]
    order = [rng.random() for _ in range(rows)]
    for i in range(cols):
        for j in range(rows):
            hx, hy = x0 + i * sx, y0 + j * sy
            if order[j] < surv[i] + 0.06:
                lit[1].polygon(heart(hx, hy, 24), fill=(255, 85, 120, 255))
            else:
                dim[1].line(heart(hx, hy, 24) + [heart(hx, hy, 24)[0]], fill=(255, 130, 150, 80), width=2)
    c.add(dim[0], [(4, 0.4)])
    c.add(lit[0], [(14, 1.2), (4, 0.6)])
    l, d = layer()
    pts = [(x0 - 30 + t * sx, y0 - 30 + (1 - math.exp(-t / 5.5)) * (rows * sy)) for t in np.linspace(0, cols - 0.4, 100)]
    d.line(pts, fill=(255, 230, 235, 255), width=5, joint="curve")
    c.add(l, [(16, 1.3)])
    c.finish(path)


def huffsite(path):
    c = Canvas("#0b4a2a", "#04140c", "#3dff8f")
    big = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    rng = random.Random(2)
    for i in range(0, W * 2, 58):
        major = i % (58 * 5) == 0
        d.line((i, 0, i + rng.randint(-20, 20), H * 2), fill=(140, 255, 190, 70 if major else 30), width=5 if major else 2)
    for j in range(0, H * 2, 58):
        major = j % (58 * 4) == 0
        d.line((0, j, W * 2, j + rng.randint(-20, 20)), fill=(140, 255, 190, 70 if major else 30), width=5 if major else 2)
    l, _ = layer()
    l = paste_rot(l, big, -16, W * 0.6, H * 0.5)
    river = bez((W * 0.25, H * 0.05), (W * 0.55, H * 0.55), (W * 0.75, H * 0.0), (W * 1.05, H * 0.6))
    ImageDraw.Draw(l).line(river, fill=(50, 160, 150, 120), width=26, joint="curve")
    c.add(l, [(3, 0.3)])
    for x, y, r, col in [(0.54, 0.34, 150, "#4dff7a"), (0.80, 0.55, 190, "#d6ff3a"), (0.66, 0.78, 120, "#30ffb0")]:
        c.blob(W * x, H * y, r, col, 0.55)
    pins = [(0.54, 0.34, False), (0.66, 0.78, False), (0.42, 0.62, False), (0.92, 0.25, False), (0.80, 0.55, True)]
    for x, y, hot in pins:
        px, py = W * x, H * y
        l, d = layer()
        s = 30 if hot else 20
        col = (210, 255, 90, 255) if hot else (150, 255, 190, 210)
        d.polygon([(px - s * 0.85, py - s * 1.4), (px + s * 0.85, py - s * 1.4), (px, py)], fill=col)
        circ(d, px, py - s * 1.7, s, fill=col)
        circ(d, px, py - s * 1.7, s * 0.42, fill=(10, 40, 20, 255))
        if hot:
            for k, rr in enumerate([40, 70, 100]):
                d.ellipse((px - rr * 1.6, py - rr * 0.5, px + rr * 1.6, py + rr * 0.5), outline=(210, 255, 90, 200 - k * 60), width=3)
        c.add(l, [(14 if hot else 8, 1.4 if hot else 0.7)])
    c.finish(path)


def weathernorm(path):
    c = Canvas("#04454a", "#03141a", "#2ee6d6", gy=0.35)
    l, d = layer()
    for phase, col, yc in [(0, (255, 140, 60, 110), 0.24), (math.pi, (80, 220, 255, 110), 0.30)]:
        top = [(x, H * yc + 48 * math.sin(2 * math.pi * x / 560 + phase)) for x in range(0, W + 10, 8)]
        d.polygon(top + [(x, y + 26) for x, y in reversed(top)], fill=col)
    c.add(l, [(18, 0.9)])
    hx, hb = W * 0.70, H * 0.76
    body = (hx - 120, hb - 175, hx + 120, hb)
    roof = [(hx - 150, hb - 170), (hx, hb - 285), (hx + 150, hb - 170)]
    l, d = layer()
    d.rectangle(body, fill=(6, 26, 30, 255))
    d.polygon(roof, fill=(6, 26, 30, 255))
    c.add(l)
    l, d = layer()
    d.rectangle(body, outline=(140, 240, 235, 255), width=5)
    d.line(roof, fill=(140, 240, 235, 255), width=6, joint="curve")
    c.add(l, [(14, 1.1)])
    l, d = layer()
    for wx in (hx - 85, hx + 25):
        d.rectangle((wx, hb - 140, wx + 60, hb - 85), fill=(255, 210, 120, 255))
    d.rectangle((hx - 18, hb - 75, hx + 18, hb), fill=(255, 190, 100, 200))
    c.add(l, [(20, 1.6)])
    xs = np.linspace(W * 0.38, W * 0.98, 80)
    basel = [(x, H * 0.86 - (x - W * 0.38) * 0.03) for x in xs]
    actual = [(x, y + 10 + (x - W * 0.38) * 0.10 + 8 * math.sin(x / 30)) for x, y in basel]
    l, d = layer()
    d.polygon(basel + list(reversed(actual)), fill=(80, 240, 220, 55))
    c.add(l)
    l, d = layer()
    dashed(d, basel, (240, 250, 255, 200), 3)
    d.line(actual, fill=(90, 245, 230, 255), width=5, joint="curve")
    c.add(l, [(10, 1.0)])
    c.finish(path)


def eobacktest(path):
    c = Canvas("#2a3444", "#090b10", "#ff8a3d", gk=0.3)
    ox, oy, cw = W * 0.68, H * 0.40, 52

    def iso(x, y, z):
        return (ox + (x - y) * cw * 0.866, oy + (x + y) * cw * 0.5 - z * cw)

    rng = random.Random(4)
    heights = {(x, y): rng.randint(1, 4) for x in range(4) for y in range(4)}
    l, d = layer()
    for x, y in sorted(heights, key=lambda p: (p[0] + p[1], p[0])):
        for z in range(heights[(x, y)]):
            top = [iso(x, y, z + 1), iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x, y + 1, z + 1)]
            left = [iso(x, y + 1, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x, y + 1, z)]
            right = [iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x + 1, y, z)]
            warm = (x + y + z) % 3 == 0
            d.polygon(top, fill=(255, 185, 110, 245) if warm else (190, 205, 225, 235), outline=(255, 235, 210, 140))
            d.polygon(left, fill=(210, 110, 50, 245) if warm else (110, 125, 150, 235), outline=(255, 220, 190, 90))
            d.polygon(right, fill=(140, 65, 25, 245) if warm else (65, 75, 95, 235), outline=(255, 220, 190, 90))
    c.add(l, [(20, 0.35)])
    l, d = layer()
    ty = H * 0.13
    d.line((W * 0.32, ty, W * 0.97, ty), fill=(220, 225, 235, 150), width=3)
    for x in range(int(W * 0.32), int(W * 0.97), 36):
        d.line((x, ty - 8, x, ty + 8), fill=(220, 225, 235, 110), width=2)
    for x0 in (W * 0.36, W * 0.56, W * 0.76):
        d.line([(x0 + 14, ty - 26), (x0, ty - 26), (x0, ty + 26), (x0 + 14, ty + 26)], fill=(255, 150, 70, 255), width=5)
        d.line([(x0 + 166, ty - 26), (x0 + 180, ty - 26), (x0 + 180, ty + 26), (x0 + 166, ty + 26)], fill=(255, 150, 70, 255), width=5)
    c.add(l, [(10, 1.2)])
    l, d = layer()
    dashed(d, [(W * 0.60, H * 0.06), (W * 0.60, H * 0.95)], (255, 255, 255, 230), 3, 12, 10)
    circ(d, W * 0.60, ty, 9, fill=(255, 255, 255, 255))
    c.add(l, [(12, 1.4)])
    c.finish(path)


def rowseal(path):
    c = Canvas("#3a0f6b", "#0c0618", "#a060ff")
    rng = random.Random(8)
    f = ImageFont.truetype(MONO, 19)
    l, d = layer()
    for row in range(0, H, 30):
        x = W * 0.30 + (row % 60)
        while x < W:
            d.text((x, row), "%02x" % rng.randint(0, 255), font=f, fill=(190, 150, 255, rng.randint(20, 70)))
            x += 34
    c.add(l)
    cx, cy = W * 0.68, H * 0.46
    for (w, h, a, wd) in [(600, 370, 90, 3), (450, 280, 150, 4), (310, 195, 255, 5)]:
        l, d = layer()
        box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        if a == 255:
            d.rounded_rectangle(box, 18, fill=(16, 8, 34, 240))
        d.rounded_rectangle(box, 18, outline=(185, 140, 255, a), width=wd)
        d.line([(box[0] + 8, box[1] + 8), (cx, cy + h * 0.05), (box[2] - 8, box[1] + 8)], fill=(185, 140, 255, a), width=wd, joint="curve")
        c.add(l, [(14, 0.7)])
    l, d = layer()
    for a0, a1 in ((200, 320), (20, 140)):
        d.arc((cx - 175, cy - 175, cx + 175, cy + 175), a0, a1, fill=(120, 230, 255, 255), width=6)
        t = math.radians(a1)
        arrowhead(d, (cx + 175 * math.cos(t), cy + 175 * math.sin(t)), t + math.pi / 2, 22, (120, 230, 255, 255))
    c.add(l, [(12, 1.2)])
    l, d = layer()
    d.arc((cx - 38, cy - 82, cx + 38, cy + 4), 180, 360, fill=(255, 205, 100, 255), width=13)
    d.line((cx - 32, cy - 40, cx - 32, cy - 8), fill=(255, 205, 100, 255), width=13)
    d.line((cx + 32, cy - 40, cx + 32, cy - 8), fill=(255, 205, 100, 255), width=13)
    d.rounded_rectangle((cx - 58, cy - 14, cx + 58, cy + 72), 14, fill=(255, 205, 100, 255))
    circ(d, cx, cy + 22, 11, fill=(40, 20, 10, 255))
    d.rectangle((cx - 4, cy + 26, cx + 4, cy + 48), fill=(40, 20, 10, 255))
    c.add(l, [(24, 1.4), (6, 0.6)])
    c.finish(path)


def killpoint(path):
    c = Canvas("#5a1206", "#140504", "#ff5a1f")
    rng = random.Random(9)
    crash = W * 0.56
    lanes = [H * (0.20 + 0.115 * i) for i in range(6)]
    l, d = layer()
    for y in lanes:
        d.line((W * 0.26, y, W, y), fill=(255, 150, 90, 55), width=2)
    c.add(l)
    pre, post, ghost = layer(), layer(), layer()
    for y in lanes:
        x = W * 0.27 + rng.uniform(0, 40)
        while x < W - 20:
            if abs(x - crash) > 40:
                tgt = pre if x < crash else post
                col = (255, 165, 60, 255) if x < crash else (255, 235, 160, 255)
                tgt[1].rounded_rectangle((x, y - 8, x + 36, y + 8), 5, fill=col)
                if x < crash and crash - x < 170 and rng.random() < 0.5:
                    ghost[1].rounded_rectangle((x + 90, y - 8, x + 126, y + 8), 5, outline=(255, 120, 100, 150), width=2)
            x += rng.uniform(62, 110)
    c.add(ghost[0])
    c.add(pre[0], [(8, 0.9)])
    c.add(post[0], [(8, 0.9)])
    l, d = layer()
    zz = [(crash + (18 if i % 2 else -18), H * 0.08 + i * H * 0.07) for i in range(13)]
    d.line(zz, fill=(255, 60, 40, 255), width=6, joint="curve")
    c.add(l, [(22, 1.8), (6, 1.0)])
    l, d = layer()
    for fx in (W * 0.64, W * 0.80):
        d.line((fx, H * 0.08, fx, H * 0.88), fill=(255, 240, 200, 90), width=2)
        d.polygon([(fx, H * 0.06), (fx + 42, H * 0.09), (fx, H * 0.12)], fill=(255, 240, 200, 255))
    c.add(l, [(8, 0.8)])
    bx, by = W * 0.88, H * 0.44
    bolt = [(bx + 20, by - 175), (bx - 70, by + 20), (bx - 8, by + 20), (bx - 40, by + 175), (bx + 78, by - 35), (bx + 14, by - 35), (bx + 58, by - 175)]
    l, d = layer()
    d.polygon(bolt, fill=(255, 225, 90, 255))
    c.add(l, [(30, 1.6), (8, 1.0)])
    c.finish(path)


def icetidy(path):
    c = Canvas("#0a3a66", "#030c1a", "#5cc8ff", gy=0.25)
    wl = H * 0.40
    under = c.y > wl
    c.a[under] = c.a[under] * 0.62 + np.array([0, 30, 70], np.float32)
    l, d = layer()
    for i, x in enumerate(np.linspace(W * 0.35, W * 1.0, 7)):
        d.polygon([(x - 18, 0), (x + 18, 0), (x + 120 + i * 10, H), (x + 40 + i * 10, H)], fill=(170, 225, 255, 16))
    c.add(l, [(10, 0.5)])
    cx = W * 0.70
    rng = random.Random(6)
    l, d = layer()
    rows, rh = 11, 29
    for r in range(rows):
        y = wl + 10 + r * (rh + 4)
        half = 150 + 120 * math.sin(math.pi * (r + 1) / (rows + 1)) - r * 4
        x = cx - half
        depth = r / rows
        col = (int(150 - 100 * depth), int(215 - 90 * depth), 255, 235)
        while x < cx + half - 30:
            bw = min(rng.uniform(70, 130), cx + half - x)
            d.rounded_rectangle((x, y, x + bw - 6, y + rh), 4, fill=col, outline=(210, 240, 255, 140), width=2)
            x += bw
    c.add(l, [(16, 0.5)])
    peak = [(cx - 170, wl), (cx - 110, wl - 100), (cx - 60, wl - 80), (cx - 8, wl - 205), (cx + 50, wl - 125),
            (cx + 105, wl - 160), (cx + 175, wl)]
    l, d = layer()
    d.polygon(peak, fill=(228, 246, 255, 255))
    d.polygon([(cx - 8, wl - 205), (cx + 50, wl - 125), (cx + 105, wl - 160), (cx + 175, wl), (cx + 20, wl)], fill=(165, 210, 240, 255))
    c.add(l, [(24, 0.8)])
    l, d = layer()
    d.line((0, wl, W, wl), fill=(200, 240, 255, 150), width=3)
    for _ in range(26):
        x, y = rng.uniform(W * 0.30, W * 0.50), rng.uniform(wl + 30, H * 0.85)
        s = rng.uniform(7, 16)
        d.rectangle((x, y, x + s, y + s * 0.7), fill=(190, 235, 255, 170))
        dashed(d, [(x + s + 6, y + s * 0.35), (x + s + 40, y + s * 0.35)], (190, 235, 255, 90), 2, 6, 6)
    c.add(l, [(8, 0.8)])
    c.finish(path)


# ---------------------------------------------------------------- section cards

def skills(path):
    c = Canvas("#0b2a78", "#050a1c", "#3d7dff")
    rng = random.Random(12)
    nodes = [(rng.uniform(W * 0.32, W * 0.97), rng.uniform(H * 0.08, H * 0.88)) for _ in range(36)]
    l, d = layer()
    for i, (x, y) in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: (nodes[j][0] - x) ** 2 + (nodes[j][1] - y) ** 2)[1:3]
        for j in near:
            d.line((x, y, *nodes[j]), fill=(130, 180, 255, 110), width=2)
    c.add(l, [(6, 0.5)])
    l, d = layer()
    for i, (x, y) in enumerate(nodes):
        hub = i % 7 == 0
        circ(d, x, y, rng.uniform(11, 16) if hub else rng.uniform(4, 7), fill=(200, 225, 255, 255) if hub else (140, 190, 255, 230))
    c.add(l, [(14, 1.3), (4, 0.6)])
    c.finish(path)


def film_frame(kind):
    f = Image.new("RGBA", (250, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((0, 0, 249, 149), 8, fill=(60, 8, 16, 255))
    wc = (255, 220, 225, 230)
    if kind == 0:
        for i, h in enumerate([40, 70, 55, 95, 115]):
            d.rectangle((40 + i * 36, 130 - h, 64 + i * 36, 130), fill=wc)
    elif kind == 1:
        d.line([(30, 115), (80, 80), (120, 95), (170, 45), (220, 30)], fill=wc, width=6, joint="curve")
    else:
        d.arc((80, 30, 170, 120), 0, 270, fill=wc, width=14)
        d.arc((80, 30, 170, 120), 270, 360, fill=(255, 60, 70, 255), width=14)
    return f


def experience(path):
    c = Canvas("#5c0710", "#130305", "#ff2a3a")
    strip = Image.new("RGBA", (1500, 250), (0, 0, 0, 0))
    d = ImageDraw.Draw(strip)
    d.rectangle((0, 0, 1500, 250), fill=(16, 5, 7, 245))
    for x in range(10, 1500, 44):
        d.rounded_rectangle((x, 12, x + 22, 32), 4, fill=(230, 210, 210, 200))
        d.rounded_rectangle((x, 218, x + 22, 238), 4, fill=(230, 210, 210, 200))
    for i in range(5):
        fr = film_frame(i % 3)
        strip.paste(fr, (40 + i * 290, 50), fr)
        if i == 2:
            d.rounded_rectangle((36 + i * 290, 46, 294 + i * 290, 204), 10, outline=(255, 60, 70, 255), width=6)
    l, _ = layer()
    l = paste_rot(l, strip, 11, W * 0.70, H * 0.46)
    c.add(l, [(18, 0.6)])
    c.finish(path)


def mini_card(kind):
    f = Image.new("RGBA", (400, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((0, 0, 399, 259), 18, fill=(30, 14, 52, 245), outline=(200, 150, 255, 230), width=4)
    d.rounded_rectangle((26, 24, 170, 40), 6, fill=(200, 160, 255, 160))
    col = (215, 180, 255, 255)
    if kind == 0:
        for i, h in enumerate([50, 90, 70, 130, 160]):
            d.rounded_rectangle((40 + i * 66, 230 - h, 86 + i * 66, 230), 6, fill=col)
    elif kind == 1:
        d.line([(30, 210), (110, 150), (190, 175), (270, 90), (370, 60)], fill=col, width=8, joint="curve")
        for p in [(110, 150), (270, 90), (370, 60)]:
            circ(d, *p, 10, fill=(255, 255, 255, 255))
    else:
        d.arc((130, 70, 270, 210), 0, 250, fill=col, width=26)
        d.arc((130, 70, 270, 210), 250, 360, fill=(255, 90, 160, 255), width=26)
    return f


def projects(path):
    c = Canvas("#3e1470", "#0d0619", "#9b5cff")
    l, _ = layer()
    for kind, ang, dx, dy in [(2, 14, -150, 20), (1, 4, 0, -10), (0, -9, 150, 40)]:
        l = paste_rot(l, mini_card(kind), ang, W * 0.66 + dx, H * 0.46 + dy)
    c.add(l, [(22, 0.6)])
    c.finish(path)


def github(path):
    c = Canvas("#0f2a1c", "#05090a", "#2bd46a")
    rng = random.Random(14)
    levels = [(30, 52, 40), (14, 90, 50), (0, 135, 60), (38, 180, 75), (90, 235, 110)]
    l, d = layer()
    gx, gy, cell, gap = W * 0.34, H * 0.42, 28, 7
    for i in range(23):
        for j in range(7):
            p = min(1, 0.15 + i / 26 + rng.uniform(-0.3, 0.3))
            lv = max(0, min(4, int(p * 5 - rng.random())))
            d.rounded_rectangle((gx + i * (cell + gap), gy + j * (cell + gap), gx + i * (cell + gap) + cell, gy + j * (cell + gap) + cell), 5,
                                fill=levels[lv] + (255,))
    c.add(l, [(12, 0.7)])
    l, d = layer()
    y0 = H * 0.22
    d.line((W * 0.34, y0, W * 0.98, y0), fill=(200, 255, 215, 230), width=5)
    br = bez((W * 0.46, y0), (W * 0.52, H * 0.06), (W * 0.70, H * 0.06), (W * 0.76, y0))
    d.line(br, fill=(90, 235, 120, 255), width=5, joint="curve")
    for x in (0.38, 0.46, 0.62, 0.76, 0.86, 0.94):
        circ(d, W * x, y0, 11, fill=(10, 30, 18, 255), outline=(200, 255, 215, 255), width=4)
    for t in (0.35, 0.65):
        px, py = br[int(t * (len(br) - 1))]
        circ(d, px, py, 10, fill=(90, 235, 120, 255))
    c.add(l, [(14, 1.1)])
    c.finish(path)


def contact(path):
    c = Canvas("#03545a", "#03161a", "#26e0d0")
    cx, cy = W * 0.74, H * 0.38
    l, d = layer()
    trail = bez((W * 0.30, H * 0.86), (W * 0.42, H * 0.40), (W * 0.56, H * 0.95), (cx - 150, cy + 70))
    dashed(d, trail, (160, 250, 240, 200), 4, 14, 12)
    c.add(l, [(8, 0.8)])
    l, d = layer()
    d.polygon([(cx - 160, cy + 20), (cx + 170, cy - 120), (cx - 40, cy + 62)], fill=(235, 255, 252, 255))
    d.polygon([(cx - 40, cy + 62), (cx + 170, cy - 120), (cx + 10, cy + 150)], fill=(165, 230, 225, 255))
    d.polygon([(cx - 40, cy + 62), (cx + 10, cy + 150), (cx - 18, cy + 80)], fill=(110, 190, 185, 255))
    c.add(l, [(26, 1.0), (6, 0.4)])
    rng = random.Random(15)
    l, d = layer()
    for _ in range(18):
        x, y, s = rng.uniform(W * 0.40, W * 0.98), rng.uniform(H * 0.05, H * 0.9), rng.uniform(2, 5)
        circ(d, x, y, s, fill=(200, 255, 250, 220))
    c.add(l, [(6, 1.0)])
    c.finish(path)


def page_img(alpha=255):
    p = Image.new("RGBA", (330, 430), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, 329, 429), 12, fill=(236, 239, 245, alpha))
    circ(d, 52, 54, 26, fill=(150, 160, 178, alpha))
    d.rounded_rectangle((92, 36, 260, 52), 5, fill=(40, 46, 60, alpha))
    d.rounded_rectangle((92, 62, 210, 74), 5, fill=(130, 140, 160, alpha))
    y = 112
    rng = random.Random(alpha)
    for i in range(11):
        if i in (0, 5):
            d.rounded_rectangle((28, y, 140, y + 12), 4, fill=(229, 9, 20, alpha))
        else:
            d.rounded_rectangle((28, y, 28 + rng.randint(180, 272), y + 9), 4, fill=(170, 178, 192, alpha))
        y += 27
    d.rounded_rectangle((26, 218, 290, 236), 4, fill=(255, 210, 60, int(alpha * 0.55)))
    return p


def resume(path):
    c = Canvas("#353b4a", "#0c0d12", "#e50914", gk=0.25)
    l, _ = layer()
    l = paste_rot(l, page_img(150), 9, W * 0.76, H * 0.50)
    sh = Image.new("RGBA", (360, 460), (0, 0, 0, 200))
    l = paste_rot(l, sh.filter(ImageFilter.GaussianBlur(4)), -5, W * 0.665, H * 0.50)
    c.add(l.filter(ImageFilter.GaussianBlur(1)))
    l, _ = layer()
    l = paste_rot(l, page_img(255), -5, W * 0.65, H * 0.48)
    c.add(l, [(30, 0.25)])
    c.finish(path)


def education(path):
    c = Canvas("#6a3b02", "#140b02", "#ffb43a")
    cx, cy = W * 0.68, H * 0.42
    l, d = layer()
    d.polygon([(cx - 125, cy + 5), (cx + 125, cy + 5), (cx + 115, cy + 115), (cx - 115, cy + 115)], fill=(28, 16, 4, 255))
    d.ellipse((cx - 115, cy + 90, cx + 115, cy + 140), fill=(28, 16, 4, 255))
    top = [(cx, cy - 115), (cx + 240, cy - 25), (cx, cy + 60), (cx - 240, cy - 25)]
    d.polygon(top, fill=(36, 20, 6, 255))
    c.add(l)
    l, d = layer()
    d.line(top + [top[0]], fill=(255, 200, 110, 255), width=6, joint="curve")
    d.arc((cx - 115, cy + 90, cx + 115, cy + 140), 0, 180, fill=(255, 200, 110, 255), width=5)
    d.line([(cx, cy - 25), (cx + 175, cy - 5), (cx + 180, cy + 120)], fill=(255, 210, 120, 255), width=5)
    d.polygon([(cx + 168, cy + 118), (cx + 192, cy + 118), (cx + 198, cy + 175), (cx + 162, cy + 175)], fill=(255, 210, 120, 255))
    circ(d, cx, cy - 25, 11, fill=(255, 220, 140, 255))
    c.add(l, [(18, 1.3)])
    rng = random.Random(16)
    l, d = layer()
    for _ in range(14):
        x, y, s = rng.uniform(W * 0.36, W * 0.98), rng.uniform(H * 0.05, H * 0.9), rng.uniform(6, 16)
        d.polygon([(x, y - s), (x + s * 0.25, y - s * 0.25), (x + s, y), (x + s * 0.25, y + s * 0.25), (x, y + s),
                   (x - s * 0.25, y + s * 0.25), (x - s, y), (x - s * 0.25, y - s * 0.25)], fill=(255, 220, 150, 230))
    c.add(l, [(8, 1.2)])
    c.finish(path)


def ai(path):
    c = Canvas("#5c0a4e", "#120412", "#ff3dbd")
    cx, cy = W * 0.68, H * 0.45
    c.blob(cx, cy, 120, "#ff5fd0", 0.8)
    c.blob(cx, cy, 45, "#ffffff", 1.0)
    rng = random.Random(17)
    l, d = layer()
    nodes = []
    for a, b, rot in [(330, 110, 0.25), (270, 150, -0.6), (200, 200, 1.2)]:
        pts = ellipse_pts(cx, cy, a, b, rot)
        d.line(pts, fill=(255, 150, 220, 120), width=3)
        for k in range(3):
            nodes.append(pts[rng.randrange(len(pts))])
    for (x, y) in nodes:
        d.line((cx, cy, x, y), fill=(255, 190, 235, 50), width=2)
    c.add(l, [(6, 0.6)])
    l, d = layer()
    for (x, y) in nodes:
        circ(d, x, y, rng.uniform(8, 14), fill=(255, 220, 245, 255))
    circ(d, cx, cy, 34, outline=(255, 255, 255, 255), width=5)
    c.add(l, [(16, 1.5)])
    c.finish(path)


def search(path):
    c = Canvas("#0b5230", "#04140c", "#2bff88")
    l, d = layer()
    base = H * 0.84
    for i, h in enumerate([90, 130, 120, 180, 230, 270, 340]):
        x = W * 0.40 + i * 80
        d.rounded_rectangle((x, base - h, x + 52, base), 6, fill=(60, 220, 130, 120 + i * 18))
    c.add(l, [(14, 0.5)])
    l, d = layer()
    pts = [(W * 0.40 + i * 80 + 26, base - h - 30) for i, h in enumerate([90, 130, 120, 180, 230, 270, 340])]
    d.line(pts, fill=(220, 255, 230, 255), width=5, joint="curve")
    arrowhead(d, pts[-1], math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]), 30, (220, 255, 230, 255))
    c.add(l, [(12, 1.1)])
    gx, gy, r = W * 0.62, H * 0.40, 120
    l, d = layer()
    circ(d, gx, gy, r, fill=(160, 255, 200, 40))
    c.add(l)
    l, d = layer()
    circ(d, gx, gy, r, outline=(230, 255, 240, 255), width=16)
    d.line((gx + r * 0.72, gy + r * 0.72, gx + r * 1.55, gy + r * 1.55), fill=(230, 255, 240, 255), width=30)
    c.add(l, [(20, 1.0)])
    c.finish(path)


# ---------------------------------------------------------------- case studies

def p_agentic(path):
    c = Canvas("#5c0a4e", "#120412", "#ff5a8a")
    root = (W * 0.44, H * 0.48)
    l1 = [(W * 0.64, H * y) for y in (0.20, 0.48, 0.76)]
    l2 = [(W * 0.86, H * y) for y in (0.10, 0.28, 0.42, 0.56, 0.70, 0.88)]
    l, d = layer()
    links = [(root, p) for p in l1] + [(l1[i // 2], p) for i, p in enumerate(l2)]
    for a, b in links:
        pts = bez(a, ((a[0] + b[0]) / 2, a[1]), ((a[0] + b[0]) / 2, b[1]), b)
        d.line(pts, fill=(255, 140, 180, 170), width=4, joint="curve")
        for t in (0.3, 0.6):
            px, py = pts[int(t * (len(pts) - 1))]
            circ(d, px, py, 5, fill=(255, 230, 200, 255))
    c.add(l, [(10, 0.9)])
    l, d = layer()
    circ(d, *root, 38, fill=(255, 90, 150, 255))
    circ(d, *root, 54, outline=(255, 200, 220, 255), width=4)
    for p in l1:
        circ(d, *p, 26, fill=(40, 6, 30, 255), outline=(255, 140, 120, 255), width=6)
    for p in l2:
        circ(d, *p, 16, fill=(255, 175, 90, 255))
    c.add(l, [(18, 1.3)])
    c.finish(path)


def p_rag(path):
    c = Canvas("#0a2a70", "#040a1a", "#3d8bff")
    dx, dy = W * 0.46, H * 0.48
    l, d = layer()
    for k in range(4):
        x, y = dx - 75 + k * 16, dy - 105 + k * 16
        d.rounded_rectangle((x, y, x + 150, y + 195), 10, fill=(18, 36, 80, 250), outline=(140, 190, 255, 200), width=3)
        for j in range(6):
            d.rounded_rectangle((x + 20, y + 30 + j * 24, x + 20 + (110 if j % 3 else 70), y + 38 + j * 24), 3, fill=(140, 190, 255, 120))
    c.add(l, [(14, 0.4)])
    bx, by = W * 0.80, H * 0.40
    l, d = layer()
    for off in (-40, 0, 40):
        pts = bez((dx + 120, dy + off), (dx + 230, dy + off - 60), (bx - 200, by + off), (bx - 120, by + off * 0.3))
        for t in np.linspace(0, 1, 9):
            px, py = pts[int(t * (len(pts) - 1))]
            circ(d, px, py, 4 + 3 * t, fill=(130, 220, 255, int(120 + 135 * t)))
    c.add(l, [(8, 1.0)])
    l, d = layer()
    d.arc((bx - 160, by - 160, bx + 160, by + 160), 0, 360, fill=(120, 180, 255, 60), width=10)
    d.arc((bx - 160, by - 160, bx + 160, by + 160), -90, -90 + 331, fill=(110, 230, 255, 255), width=10)
    d.rounded_rectangle((bx - 105, by - 70, bx + 105, by + 60), 22, outline=(220, 240, 255, 255), width=6)
    d.polygon([(bx - 50, by + 57), (bx - 75, by + 100), (bx - 15, by + 57)], fill=(220, 240, 255, 255))
    for j, w in enumerate((140, 110, 80)):
        d.rounded_rectangle((bx - 75, by - 40 + j * 30, bx - 75 + w, by - 30 + j * 30), 4, fill=(220, 240, 255, 220))
    c.add(l, [(16, 1.2)])
    c.finish(path)


def p_llm_eval(path):
    c = Canvas("#3a1470", "#0c0619", "#9b5cff")
    rx, ry = W * 0.44, H * 0.48
    models = [(W * 0.86, H * 0.18, 26), (W * 0.84, H * 0.48, 44), (W * 0.86, H * 0.80, 62)]
    l, d = layer()
    for i, (mx, my, r) in enumerate(models):
        pts = bez((rx + 50, ry), (rx + 220, ry), (mx - 260, my), (mx - r - 10, my))
        hot = i == 1
        d.line(pts, fill=(220, 180, 255, 255 if hot else 110), width=10 if hot else 4, joint="curve")
        if hot:
            for t in (0.2, 0.45, 0.7):
                px, py = pts[int(t * (len(pts) - 1))]
                d.rounded_rectangle((px - 14, py - 8, px + 14, py + 8), 5, fill=(255, 255, 255, 255))
    c.add(l, [(14, 1.0)])
    l, d = layer()
    d.polygon([(rx, ry - 62), (rx + 62, ry), (rx, ry + 62), (rx - 62, ry)], fill=(30, 12, 60, 255), outline=(230, 200, 255, 255), width=6)
    circ(d, rx, ry, 14, fill=(230, 200, 255, 255))
    for i, (mx, my, r) in enumerate(models):
        circ(d, mx, my, r, fill=(30, 12, 60, 255), outline=(200, 150, 255, 255) if i != 1 else (255, 255, 255, 255), width=6)
        circ(d, mx, my, r * 0.45, fill=(200, 150, 255, 255) if i != 1 else (255, 255, 255, 255))
    c.add(l, [(18, 1.2)])
    c.finish(path)


def p_responsible(path):
    c = Canvas("#2e3646", "#0a0c12", "#3ddc84", gk=0.3)
    f = ImageFont.truetype(MONO, 24)
    rows = ["j*****@*****.com", "+1 (***) ***-4821", "SSN ***-**-****", "consent: granted", "role: analyst",
            "dob: ****-**-**", "audit_id 7f3a91", "region: us-east", "pii: masked"]
    rng = random.Random(18)
    l, d = layer()
    for i in range(14):
        y = H * 0.04 + i * 50
        x = W * 0.32 + (i % 3) * 30
        while x < W:
            s = rng.choice(rows)
            d.text((x, y), s, font=f, fill=(190, 205, 225, rng.randint(30, 75)))
            x += d.textlength(s, font=f) + 50
    c.add(l)
    cx, cy = W * 0.70, H * 0.46
    shield = [(cx, cy - 180), (cx + 150, cy - 125), (cx + 138, cy + 25), (cx + 70, cy + 120),
              (cx, cy + 180), (cx - 70, cy + 120), (cx - 138, cy + 25), (cx - 150, cy - 125)]
    l, d = layer()
    d.polygon(shield, fill=(14, 22, 30, 245))
    c.add(l)
    l, d = layer()
    d.line(shield + [shield[0]], fill=(90, 240, 150, 255), width=7, joint="curve")
    d.line([(cx - 60, cy), (cx - 15, cy + 48), (cx + 68, cy - 50)], fill=(90, 240, 150, 255), width=17, joint="curve")
    c.add(l, [(22, 1.4)])
    c.finish(path)


def p_search(path):
    c = Canvas("#0b5230", "#04140c", "#2bff88", gy=0.3)
    l, d = layer()
    x0, x1, y0 = W * 0.40, W * 0.96, H * 0.10
    d.rounded_rectangle((x0, y0, x1, y0 + 78), 39, fill=(8, 34, 20, 250), outline=(200, 255, 220, 255), width=4)
    circ(d, x0 + 46, y0 + 36, 16, outline=(200, 255, 220, 255), width=5)
    d.line((x0 + 58, y0 + 48, x0 + 72, y0 + 62), fill=(200, 255, 220, 255), width=6)
    for k, w in enumerate((80, 120, 60)):
        xs = x0 + 100 + sum((80, 120, 60)[:k]) + k * 16
        d.rounded_rectangle((xs, y0 + 32, xs + w, y0 + 46), 5, fill=(200, 255, 220, 200))
    d.rectangle((x0 + 418, y0 + 22, x0 + 422, y0 + 56), fill=(90, 255, 150, 255))
    c.add(l, [(12, 0.8)])
    l, d = layer()
    for i, w in enumerate((520, 450, 390, 330, 270)):
        y = H * 0.34 + i * 78
        hot = i == 0
        d.rounded_rectangle((x0, y, x0 + w, y + 50), 12, fill=(70, 235, 140, 255) if hot else (60, 160, 110, 150 - i * 15))
        circ(d, x0 - 30, y + 25, 10, fill=(200, 255, 220, 255 if hot else 120))
    d.polygon([(x0 + 560, H * 0.34 + 42), (x0 + 585, H * 0.34 + 6), (x0 + 610, H * 0.34 + 42)], fill=(200, 255, 220, 255))
    c.add(l, [(16, 0.9)])
    c.finish(path)


def p_seller(path):
    c = Canvas("#6a3b02", "#140b02", "#ffb43a")
    cx, cy = W * 0.66, H * 0.56
    l, d = layer()
    d.rectangle((cx - 190, cy - 90, cx + 190, cy + 150), fill=(30, 18, 6, 255), outline=(255, 190, 90, 255), width=5)
    d.rectangle((cx - 150, cy - 40, cx - 10, cy + 70), fill=(255, 210, 130, 200))
    d.rectangle((cx + 40, cy - 40, cx + 140, cy + 150), fill=(60, 34, 10, 255), outline=(255, 190, 90, 255), width=4)
    n = 7
    sw = 380 / n
    for i in range(n):
        x = cx - 190 + i * sw
        col = (255, 170, 60, 255) if i % 2 == 0 else (255, 240, 215, 255)
        d.rectangle((x, cy - 160, x + sw, cy - 105), fill=col)
        d.pieslice((x, cy - 135, x + sw, cy - 75), 0, 180, fill=col)
    c.add(l, [(18, 0.7)])
    l, d = layer()
    ax, ay = W * 0.88, H * 0.22
    d.line((W * 0.80, H * 0.50, ax, ay), fill=(255, 220, 140, 255), width=14)
    arrowhead(d, (ax + 12, ay - 18), math.atan2(ay - H * 0.50, ax - W * 0.80), 52, (255, 220, 140, 255))
    c.add(l, [(20, 1.3)])
    c.finish(path)


def p_checkout(path):
    c = Canvas("#5c0710", "#130305", "#ff2a3a")
    cx = W * 0.66
    l, d = layer()
    tops = [(H * 0.10, 260), (H * 0.24, 205), (H * 0.38, 150), (H * 0.52, 95)]
    for i, (y, half) in enumerate(tops):
        nxt = tops[i + 1][1] if i + 1 < len(tops) else 60
        d.polygon([(cx - half, y), (cx + half, y), (cx + nxt, y + H * 0.12), (cx - nxt, y + H * 0.12)],
                  fill=(255, 70 + i * 25, 80 + i * 20, 90 + i * 40))
    c.add(l, [(16, 0.8)])
    rng = random.Random(19)
    l, d = layer()
    for i, (y, half) in enumerate(tops):
        for _ in range(14 - i * 3):
            circ(d, cx + rng.uniform(-half * 0.8, half * 0.8), y + rng.uniform(10, H * 0.10), 5, fill=(255, 235, 235, 230))
    c.add(l, [(6, 1.0)])
    l, d = layer()
    bx, by = cx - 70, H * 0.74
    d.line([(bx - 40, by - 20), (bx, by - 20), (bx + 25, by + 60), (bx + 145, by + 60), (bx + 165, by + 5), (bx + 12, by + 5)],
           fill=(255, 240, 240, 255), width=9, joint="curve")
    circ(d, bx + 45, by + 85, 13, fill=(255, 240, 240, 255))
    circ(d, bx + 125, by + 85, 13, fill=(255, 240, 240, 255))
    c.add(l, [(14, 1.1)])
    c.finish(path)


def p_itops(path):
    c = Canvas("#04454a", "#03141a", "#2ee6d6")
    rng = random.Random(20)
    l, d = layer()
    for k in range(3):
        x = W * 0.66 + k * 120
        d.rounded_rectangle((x, H * 0.10, x + 100, H * 0.90), 10, fill=(8, 30, 34, 250), outline=(120, 230, 220, 200), width=3)
        for j in range(12):
            y = H * 0.13 + j * 44
            d.rounded_rectangle((x + 10, y, x + 90, y + 32), 4, fill=(16, 50, 56, 255))
            red = k == 1 and j == 7
            circ(d, x + 24, y + 16, 5, fill=(255, 80, 80, 255) if red else (80, 255, 200, 255 if rng.random() < 0.7 else 90))
    c.add(l, [(10, 0.5)])
    l, d = layer()
    ys = H * 0.50
    pts = []
    for x in np.linspace(W * 0.30, W * 0.62, 70):
        pts.append((x, ys + 14 * math.sin(x / 11) + (-110 if abs(x - W * 0.48) < 8 else 0)))
    d.line(pts, fill=(120, 255, 230, 255), width=5, joint="curve")
    fc = [(W * 0.62, pts[-1][1]), (W * 0.66, ys - 60), (W * 0.70, ys - 140)]
    dashed(d, fc, (255, 150, 110, 255), 5, 12, 10)
    circ(d, *fc[-1], 12, fill=(255, 120, 100, 255))
    c.add(l, [(14, 1.2)])
    c.finish(path)


CARDS = {
    "g-falsehit": falsehit, "g-fantrap": fantrap, "g-levelworth": levelworth, "g-donorlapse": donorlapse,
    "g-huffsite": huffsite, "g-weathernorm": weathernorm, "g-eobacktest": eobacktest, "g-rowseal": rowseal,
    "g-killpoint": killpoint, "g-icetidy": icetidy,
    "skills": skills, "experience": experience, "projects": projects, "github": github, "contact": contact,
    "resume": resume, "education": education, "ai": ai, "search": search,
    "p-agentic": p_agentic, "p-rag": p_rag, "p-llm-eval": p_llm_eval, "p-responsible": p_responsible,
    "p-search": p_search, "p-seller": p_seller, "p-checkout": p_checkout, "p-itops": p_itops,
}

if __name__ == "__main__":
    out = sys.argv[1]
    only = sys.argv[2:]
    for slug, fn in CARDS.items():
        if not only or slug in only:
            fn(f"{out}/{slug}.jpg")
            print(slug)
