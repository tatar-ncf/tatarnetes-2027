"""Die-cut pipeline for plotter-ready stickers.

The sticker art is rasterised, its alpha becomes a mask, and the mask is grown
into one solid shape: a white border around the union of every element, small
gaps closed, holes filled. That shape must be a single piece with no thin necks.
The cut line runs 1.5 mm outside the white border and is traced as exactly one
closed contour; the white print area runs a further 2 mm past it (bleed).

Outputs per sticker: a 512 px WebP for Telegram, and an SVG and a PDF for print
where the cut line is a separate path in the spot colour CutContour
(100% magenta, hairline). Sheets pack the stickers on A4 and A3.
"""

import base64
import io
import zlib

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage import measure

# physical scale: 512 art units = 60 mm
MM = 512 / 60            # art units per millimetre
SCALE = 2.5              # raster pixels per art unit (about 540 dpi)
PX_MM = MM * SCALE       # raster pixels per millimetre

BORDER_MM = 1.2
CLOSE_MM = 2.5
CUT_MM = 1.5
BLEED_MM = 2.0
NECK_MM = 3.0            # narrowest allowed bridge (diameter)

MARGIN = 72              # art units around the 512 box in the render viewBox
VIEW = 512 + 2 * MARGIN


class DieCutError(Exception):
    pass


def dilate(m, r):
    return ndi.distance_transform_edt(~m) <= r


def erode(m, r):
    return ndi.distance_transform_edt(m) > r


def shapes(alpha):
    """alpha: HxW uint8. Returns (border, cut, bleed) boolean masks."""
    art = alpha > 24
    border = dilate(art, BORDER_MM * PX_MM)
    rc = CLOSE_MM * PX_MM
    border = erode(dilate(border, rc), rc) | border
    border = ndi.binary_fill_holes(border)
    cut = ndi.binary_fill_holes(dilate(border, CUT_MM * PX_MM))
    bleed = dilate(cut, BLEED_MM * PX_MM)
    return border, cut, bleed


def check(name, border, cut):
    """Fail unless the sticker is one piece without islands, holes or thin necks."""
    n = ndi.label(border)[1]
    if n != 1:
        raise DieCutError(f"{name}: white border has {n} separate pieces")
    rn = NECK_MM / 2 * PX_MM
    opened = dilate(erode(cut, rn), rn)
    lab, n = ndi.label(opened)
    if n > 1:
        sizes = sorted(ndi.sum(opened, lab, range(1, n + 1)), reverse=True)
        # tiny fragments are pointy tips, not necks; a second big blob means a neck
        if sizes[1] > (rn * 3) ** 2:
            raise DieCutError(f"{name}: neck narrower than {NECK_MM} mm splits the sticker")
    pad = np.pad(cut, 2).astype(float)
    contours = measure.find_contours(pad, 0.5)
    closed = [c for c in contours if np.allclose(c[0], c[-1])]
    if len(contours) != 1 or len(closed) != 1:
        raise DieCutError(f"{name}: cut path has {len(contours)} contours ({len(closed)} closed), expected exactly 1")
    c = measure.approximate_polygon(contours[0], tolerance=0.8) - 2
    return c[:, ::-1]  # (x, y) in pixels


def render(alpha_rgba, name):
    """alpha_rgba: PIL RGBA image of the art at VIEW*SCALE px. Returns a dict of results."""
    rgba = np.asarray(alpha_rgba)
    a = rgba[..., 3] > 24
    if a[0].any() or a[-1].any() or a[:, 0].any() or a[:, -1].any():
        raise DieCutError(f"{name}: artwork runs off the canvas, the outline would be cut flat")
    border, cut, bleed = shapes(rgba[..., 3])
    poly = check(name, border, cut)
    ys, xs = np.nonzero(bleed)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    # print raster: white over the bleed area, art on top
    base = np.zeros_like(rgba)
    base[bleed] = (255, 255, 255, 255)
    printed = Image.alpha_composite(Image.fromarray(base), alpha_rgba).crop((x0, y0, x1, y1))
    # Telegram raster: white sticker shape with a soft edge line and shadow
    tg = np.zeros_like(rgba)
    edge = cut & ~erode(cut, 1.6 * SCALE)
    tg[cut] = (255, 255, 255, 255)
    tg[edge] = (205, 205, 205, 255)
    shadow = np.zeros_like(rgba)
    dy, dx = int(3 * SCALE), int(2 * SCALE)
    sh = np.zeros_like(cut)
    sh[dy:, dx:] = cut[:-dy, :-dx]
    sh &= ~cut
    shadow[sh] = (0, 0, 0, 60)
    tgimg = Image.alpha_composite(Image.alpha_composite(Image.fromarray(shadow), Image.fromarray(tg)), alpha_rgba)
    ys, xs = np.nonzero(cut | sh)
    tgimg = tgimg.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    tgimg.thumbnail((512, 512), Image.LANCZOS)
    if max(tgimg.size) < 512:
        k = 512 / max(tgimg.size)
        tgimg = tgimg.resize((round(tgimg.size[0] * k), round(tgimg.size[1] * k)), Image.LANCZOS)
    cut_mm = [((x - x0) / PX_MM, (y - y0) / PX_MM) for x, y in poly]
    return {
        "print": printed,
        "telegram": tgimg,
        "cut_mm": cut_mm,
        "size_mm": ((x1 - x0) / PX_MM, (y1 - y0) / PX_MM),
        "area_ok": True,
    }


# ---------------------------------------------------------------------------
# SVG and PDF writers
# ---------------------------------------------------------------------------

def _path_d(pts):
    return "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in pts) + " Z"


def write_svg(path, res):
    w, h = res["size_mm"]
    buf = io.BytesIO()
    res["print"].save(buf, "PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{w:.3f}mm" height="{h:.3f}mm" viewBox="0 0 {w:.3f} {h:.3f}">'
           f'<g id="Artwork"><image width="{w:.3f}" height="{h:.3f}" xlink:href="data:image/png;base64,{b64}"/></g>'
           f'<g id="CutContour"><path id="CutContour-path" d="{_path_d(res["cut_mm"])}" fill="none" '
           f'stroke="#ff00ff" stroke-width="0.1"/></g></svg>')
    with open(path, "w") as f:
        f.write(svg)


PT = 72 / 25.4


class PDF:
    """Minimal PDF writer: RGB images with soft masks and a CutContour separation."""

    def __init__(self):
        self.objs = []
        self.pages = []

    def add(self, data):
        self.objs.append(data)
        return len(self.objs)

    def stream(self, dict_, data):
        return self.add(b"<< " + dict_.encode() + f" /Length {len(data)} >>\nstream\n".encode() + data + b"\nendstream")

    def image(self, img):
        rgb = np.asarray(img.convert("RGBA"))
        w, h = img.size
        smask = self.stream(f"/Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace /DeviceGray "
                            f"/BitsPerComponent 8 /Filter /FlateDecode", zlib.compress(rgb[..., 3].tobytes(), 6))
        return self.stream(f"/Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace /DeviceRGB "
                           f"/BitsPerComponent 8 /SMask {smask} 0 R /Filter /FlateDecode",
                           zlib.compress(rgb[..., :3].tobytes(), 6))

    def page(self, w_mm, h_mm, items):
        """items: list of (res, x_mm, y_mm) placed with top-left at x, y."""
        W, H = w_mm * PT, h_mm * PT
        cs = self.add(b"[/Separation /CutContour /DeviceCMYK << /FunctionType 2 /Domain [0 1] "
                      b"/C0 [0 0 0 0] /C1 [0 1 0 0] /N 1 >>]")
        xobj, ops = [], []
        for k, (res, x, y) in enumerate(items):
            im = self.image(res["print"])
            xobj.append(f"/Im{k} {im} 0 R")
            w, h = res["size_mm"]
            ops.append(f"q {w*PT:.3f} 0 0 {h*PT:.3f} {x*PT:.3f} {H-(y+h)*PT:.3f} cm /Im{k} Do Q")
        for k, (res, x, y) in enumerate(items):
            pts = res["cut_mm"]
            d = [f"{(x+px)*PT:.3f} {H-(y+py)*PT:.3f}" for px, py in pts]
            ops.append("q /CS0 CS 1 SCN 0.25 w 1 j " + d[0] + " m " + " ".join(p + " l" for p in d[1:]) + " h S Q")
        content = self.stream("", "\n".join(ops).encode())
        res_ = self.add(f"<< /XObject << {' '.join(xobj)} >> /ColorSpace << /CS0 {cs} 0 R >> >>".encode())
        self.pages.append((content, res_, W, H))

    def save(self, path):
        pages_id = len(self.objs) + len(self.pages) + 1
        kids = []
        for content, res_, W, H in self.pages:
            kids.append(self.add(f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {W:.3f} {H:.3f}] "
                                 f"/TrimBox [0 0 {W:.3f} {H:.3f}] /Resources {res_} 0 R /Contents {content} 0 R >>".encode()))
        assert self.add(f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>".encode()) == pages_id
        cat = self.add(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())
        out = io.BytesIO()
        out.write(b"%PDF-1.6\n%\xe2\xe3\xcf\xd3\n")
        offs = []
        for i, o in enumerate(self.objs, 1):
            offs.append(out.tell())
            out.write(f"{i} 0 obj\n".encode() + o + b"\nendobj\n")
        x = out.tell()
        out.write(f"xref\n0 {len(self.objs)+1}\n0000000000 65535 f \n".encode())
        for o in offs:
            out.write(f"{o:010d} 00000 n \n".encode())
        out.write(f"trailer\n<< /Size {len(self.objs)+1} /Root {cat} 0 R >>\nstartxref\n{x}\n%%EOF\n".encode())
        with open(path, "wb") as f:
            f.write(out.getvalue())


def write_pdf(path, res):
    p = PDF()
    w, h = res["size_mm"]
    p.page(w, h, [(res, 0, 0)])
    p.save(path)


def sheets(results, path, paper):
    """Pack stickers in a grid on A4 or A3 pages (5 mm margins, 2 mm gaps)."""
    W, H = {"A4": (210, 297), "A3": (297, 420)}[paper]
    cw = max(r["size_mm"][0] for r in results) + 2
    ch = max(r["size_mm"][1] for r in results) + 2
    cols, rows = int((W - 10) // cw), int((H - 10) // ch)
    per = cols * rows
    p = PDF()
    for i in range(0, len(results), per):
        items = []
        for k, r in enumerate(results[i:i + per]):
            c, rr = k % cols, k // cols
            x = 5 + c * cw + (cw - r["size_mm"][0]) / 2
            y = 5 + rr * ch + (ch - r["size_mm"][1]) / 2
            items.append((r, x, y))
        p.page(W, H, items)
    p.save(path)
    return per
