#!/usr/bin/env python3
"""Rebuild out/ from src/ and data/.

    python3 build.py                 # everything
    python3 build.py stickers        # one part: characters | stickers | emoji | backgrounds | january | february | phrases
    python3 build.py january 1 2 31  # only these days

Needs rsvg-convert, magick (ImageMagick 7) and cwebp on PATH, and the
Python packages from requirements.txt (the script re-runs itself under
.venv/bin/python when they are missing).
"""

import csv
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

try:
    import numpy  # noqa: F401
except ImportError:
    venv = os.path.join(ROOT, ".venv", "bin", "python")
    if os.path.exists(venv) and sys.executable != venv:
        os.execv(venv, [venv, *sys.argv])
    raise SystemExit("missing Python packages: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt")

from PIL import Image  # noqa: E402

import characters as C  # noqa: E402
import kit  # noqa: E402
import stickers as S  # noqa: E402
import wallpaper  # noqa: E402
import diecut  # noqa: E402
import emoji as E  # noqa: E402
import pattern as P  # noqa: E402
import slack as SL  # noqa: E402

OUT = os.path.join(ROOT, "out")
import fonts  # noqa: E402
FONT = fonts.LABEL_TTF  # labels on contact sheets
JOBS = int(os.environ.get("JOBS", "3"))


def run(*cmd):
    subprocess.run(cmd, check=True, env=fonts.env())


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def characters():
    d = os.path.join(OUT, "characters")
    names = list(C.ALL)
    for n in names:
        svg = kit.svg_doc(400, 400, C.ALL[n]())
        write(os.path.join(d, f"{n}.svg"), svg)
        run("rsvg-convert", "-w", "512", "-h", "512", os.path.join(d, f"{n}.svg"), "-o", os.path.join(d, f"{n}.png"))
    run("magick", "montage", "-font", FONT, "-label", "%t", *[os.path.join(d, f"{n}.png") for n in names],
        "-tile", "5x", "-geometry", "300x300+10+10", "-background", "#eef3e6", os.path.join(OUT, "preview-characters.png"))


def _sticker(i):
    name, title, svg = S.sticker_svg(i, diecut.MARGIN)
    d = os.path.join(OUT, "stickers")
    tmp = os.path.join(OUT, ".tmp")
    write(os.path.join(d, "svg", f"{name}.svg"), svg)
    raw = os.path.join(tmp, f"{name}-raw.png")
    px = str(round(diecut.VIEW * diecut.SCALE))
    run("rsvg-convert", "-w", px, "-h", px, os.path.join(d, "svg", f"{name}.svg"), "-o", raw)
    res = diecut.render(Image.open(raw).convert("RGBA"), name)
    png = os.path.join(d, f"{name}.png")
    res["telegram"].save(png)
    run("cwebp", "-quiet", "-lossless", "-exact", png, "-o", os.path.join(d, f"{name}.webp"))
    pd = os.path.join(OUT, "print")
    os.makedirs(pd, exist_ok=True)
    diecut.write_svg(os.path.join(pd, f"{name}.svg"), res)
    diecut.write_pdf(os.path.join(pd, f"{name}.pdf"), res)
    return name, png, res


def _sticker_videos():
    import json
    import stickers_anim as A
    import numpy as np
    from scipy import ndimage as ndi
    frames_by_number = {}
    for n in A.ANIMATED:
        name = S.STICKERS[n-1][0]
        folder = os.path.join(OUT, '.tmp', name)
        os.makedirs(folder, exist_ok=True)
        raw = []
        for k in range(72):
            path = os.path.join(folder, f'{k:03d}')
            write(path+'.svg', kit.svg_doc(diecut.VIEW, diecut.VIEW, A.scene(n,k/72),
                  vb=f'{-diecut.MARGIN} {-diecut.MARGIN} {diecut.VIEW} {diecut.VIEW}'))
            run('rsvg-convert','-w','656','-h','656',path+'.svg','-o',path+'.png')
            raw.append(Image.open(path+'.png').convert('RGBA'))
        union = np.maximum.reduce([np.array(im)[...,3] for im in raw]) > 24
        mask = ndi.binary_fill_holes(ndi.binary_closing(ndi.distance_transform_edt(~union)<24, iterations=12))
        assert ndi.label(mask)[1] == 1, f'{name}: animated border is disconnected'
        assert not (mask[0].any() or mask[-1].any() or mask[:,0].any() or mask[:,-1].any()), name
        base = np.zeros((656,656,4),dtype=np.uint8)
        base[mask] = 255
        frames=[]
        for k,im in enumerate(raw):
            im=Image.alpha_composite(Image.fromarray(base),im).resize((512,512),Image.Resampling.LANCZOS)
            im.save(os.path.join(folder,f'{k:03d}.png')); frames.append(im)
        frames_by_number[n]=frames
        dest=os.path.join(OUT,'stickers',name+'.webm')
        for crf in (32,40,48,56):
            run('nice','-n','0','ffmpeg','-v','error','-y','-framerate','24','-i',os.path.join(folder,'%03d.png'),
                '-frames:v','72','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf',str(crf),'-an','-threads','2',dest)
            if os.path.getsize(dest)<=256*1024: break
        probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',dest]))
        v=probe['streams'][0]; duration=float(probe['format']['duration'])
        from fractions import Fraction
        assert len(probe['streams'])==1 and v['codec_name']=='vp9' and v['width']==512 and v['height']==512
        assert 0<duration<=3 and 24<=float(Fraction(v['avg_frame_rate']))<=30 and os.path.getsize(dest)<=256*1024
        assert v.get('tags',{}).get('alpha_mode')=='1'
        print(f"  {name}.webm: {os.path.getsize(dest)} bytes, {duration}s")
    montage=[]
    for k in range(72):
        canvas=Image.new('RGB',(600,400),'#8fb39a')
        for j,n in enumerate(A.ANIMATED):
            im=frames_by_number[n][k].resize((200,200),Image.Resampling.LANCZOS)
            canvas.paste(im,((j%3)*200,(j//3)*200),im)
        montage.append(canvas)
    montage[0].save(os.path.join(OUT,'preview-stickers-animated.gif'),save_all=True,append_images=montage[1:],duration=[40,40,40,40,40,50]*12,loop=0)


def stickers():
    """Stickers: Telegram WebP plus print SVG/PDF with a CutContour path; fails on any non-one-piece sticker."""
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    errors, done = [], []
    with ThreadPoolExecutor(JOBS) as ex:
        for f in [ex.submit(_sticker, i) for i in range(len(S.STICKERS))]:
            try:
                done.append(f.result())
            except diecut.DieCutError as e:
                errors.append(str(e))
    if errors:
        raise SystemExit("die-cut check failed:\n  " + "\n  ".join(errors))
    _sticker_videos()
    done.sort()
    pngs = [p for _, p, _ in done]
    pd = os.path.join(OUT, "print")
    results = [r for _, _, r in done]
    diecut.sheets(results, os.path.join(pd, "sheet-A4.pdf"), "A4")
    diecut.sheets(results, os.path.join(pd, "sheet-A3.pdf"), "A3")
    for name, _, r in done:
        w, h = r["size_mm"]
        print(f"  {name}: one piece, 1 closed cut path, {w:.1f} x {h:.1f} mm")
    # contact sheet: each sticker on a Telegram-like chat background at 512, plus a 100px row
    big = os.path.join(tmp, "stickers-big.png")
    run("magick", "montage", "-font", FONT, "-pointsize", "18", "-label", "%t", *pngs, "-tile", "4x",
        "-geometry", "400x400+16+16", "-background", "#8fb39a", big)
    small = os.path.join(tmp, "stickers-small.png")
    run("magick", "montage", *pngs, "-font", FONT, "-tile", "16x", "-geometry", "100x100+10+10", "-background", "#8fb39a", small)
    run("magick", big, small, "-background", "#8fb39a", "-gravity", "center", "-append", "-depth", "8",
        os.path.join(OUT, "preview-stickers.png"))


def load_days(month="2027-01"):
    with open(os.path.join(ROOT, "data", f"days-{month}.tsv"), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


MONTH_DIRS = {"2027-01": "january", "2027-02": "february", "2027-03": "march", "2027-04": "april", "2027-05": "may", "2027-06": "june",
              "2027-07": "july", "2027-08": "august", "2027-09": "september", "2027-10": "october", "2027-11": "november", "2027-12": "december"}


def _render_day(day):
    out = []
    folder = MONTH_DIRS[day["date"][:7]]
    for fmt, size in (("desktop", ("-w", "3840")), ("phone", ("-w", "1290"))):
        svg = os.path.join(OUT, folder, fmt, "svg", f"{day['date']}.svg")
        png = os.path.join(OUT, folder, fmt, f"{day['date']}.png")
        write(svg, wallpaper.sheet(day, fmt))
        run("rsvg-convert", *size, svg, "-o", png)
        out.append(png)
    return out


def month(key, only=None):
    """Render one month of wallpapers and its contact sheet out/preview-<month>.png."""
    folder = MONTH_DIRS[key]
    if not os.path.exists(os.path.join(ROOT, "data", f"days-{key}.tsv")):
        return
    days = load_days(key)
    if only:
        days = [d for d in days if int(d["date"][-2:]) in only]
    with ThreadPoolExecutor(JOBS) as ex:
        list(ex.map(_render_day, days))
    if only:
        return
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    pngs = {}
    for fmt in ("desktop", "phone"):
        d = os.path.join(OUT, folder, fmt)
        pngs[fmt] = sorted(os.path.join(d, f"{x['date']}.png") for x in load_days(key))
    a = os.path.join(tmp, f"{folder}-desktop.png")
    b = os.path.join(tmp, f"{folder}-phone.png")
    run("magick", "montage", "-font", FONT, "-pointsize", "22", "-fill", "#ffffff", "-label", "%t", *pngs["desktop"], "-tile", "6x",
        "-geometry", "480x270+8+8", "-background", "#20302a", a)
    run("magick", "montage", "-font", FONT, "-pointsize", "16", "-fill", "#ffffff", "-label", "%t", *pngs["phone"], "-tile", "16x",
        "-geometry", "180x390+6+6", "-background", "#20302a", b)
    run("magick", a, b, "-background", "#20302a", "-gravity", "center", "-append", "-depth", "8",
        os.path.join(OUT, f"preview-{folder}.png"))


def january(only=None):
    month("2027-01", only)


def february(only=None):
    month("2027-02", only)


def march(only=None):
    month("2027-03", only)


MONTH_PARTS = {v: (lambda k: (lambda only=None: month(k, only)))(k) for k, v in MONTH_DIRS.items()}


TATAR = set("әөүҗңһӘӨҮҖҢҺ")


def _rows_from(path, pattern):
    import re
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    return src, re.compile(pattern)


def phrases():
    """Regenerate data/phrases-review.md: every Tatar phrase on the images with its meaning.

    Notes in the last column of the existing file are kept, matched by the Tatar text.
    """
    import re
    path = os.path.join(ROOT, "data", "phrases-review.md")
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    notes = {}
    for ln in old.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[3] and cells[0] not in ("Татарский", "---"):
            notes[cells[0]] = cells[3]
    rows, seen = [], {}

    def add(tt, ru, where):
        tt = tt.replace("\\n", " ").replace("|", " ").strip()
        if tt in seen:
            if where not in rows[seen[tt]][2]:
                rows[seen[tt]][2] += "; " + where
            return
        seen[tt] = len(rows)
        rows.append([tt, ru, where, notes.get(tt, "")])

    days = [d for k in MONTH_DIRS if os.path.exists(os.path.join(ROOT, "data", f"days-{k}.tsv")) for d in load_days(k)]
    key2date = {d["scene"].split("|")[0]: d["date"] for d in days}
    for d in days:
        add(d["blessing_tt"], d["blessing_ru"], f"обои {d['date']}, пожелание")
        add(d["holiday_tt"], d["holiday_ru"], f"обои {d['date']}, праздник")
    gsrc = "".join(open(os.path.join(ROOT, "src", f), encoding="utf-8").read() for f in sorted(os.listdir(os.path.join(ROOT, "src"))) if f.startswith("gags"))
    for m in re.finditer(r"^def g_(\w+)\(v\):(.*?)(?=^def |\Z)", gsrc, re.S | re.M):
        key, body = m.group(1), m.group(2)
        for b in re.finditer(r'bubble\([^"]*"([^"]+)"(.*?)\)\)', body):
            tr = re.search(r'tr="([^"]*)"', b.group(2))
            tt = b.group(1)
            if (tr and tr.group(1)) or TATAR & set(tt):
                add(tt, tr.group(1) if tr else "", f"реплика в сценке {key2date.get(key, key)}")
    ssrc = open(os.path.join(ROOT, "src", "stickers.py"), encoding="utf-8").read()
    for m in re.finditer(r'\("(\d\d)-[^"]+", "[^"]*", lambda:(.*?)(?=\n    \("\d\d-|\n\]\n)', ssrc, re.S):
        num, body = m.group(1), m.group(2)
        for pm in re.finditer(r'plate\("([^"]+)", [^,]+, [^,"]+(?:, "([^"]*)")?', body):
            tt, tr = pm.group(1), pm.group(2) or ""
            if tr or TATAR & set(tt):
                add(tt.capitalize() if tt.isupper() else tt, tr, f"стикер {num}")
    add("гыйнвар", "январь", "обои, шапка листка и дата")
    add("дүшәмбе / сишәмбе / чәршәмбе / пәнҗешәмбе / җомга / шимбә / якшәмбе", "понедельник … воскресенье", "обои, день недели")
    add("Чәй вакыты:", "Время чая:", "обои, окна чаепития по формуле teatime.sh")
    add("Әйе / Юк", "Да / Нет", "карточки голосования эчпочмаков (стикер 12, обои 9)")
    head = """# Татарские фразы набора — на проверку носителю

Здесь все татарские слова и фразы, которые есть на картинках: пожелания и праздники на январских листках, реплики в сценках и подписи шестнадцати стикеров. Файл собирается командой `python3 build.py phrases` из `days-2027-01.tsv`, `src/gags.py` и `src/stickers.py`; замечания в последней колонке при пересборке сохраняются. Исправленная фраза попадает в картинки после пересборки обоев или стикеров.

Источники словаря: глоссарий проекта (`tatarnetes/docs/terminology.tt.md`: кузак, төен, сер, капка, тамга), `tatarnetes/data/foods.tt` (өчпочмак, чәкчәк, бәлеш, катык, кыстыбый), `lib/catalog.sh` (Чәй вакыты, туганкай) и `CONCEPT.md`. Остальное — общеупотребительная лексика и формула пожелания «…ың/ең … булсын!». Сомнительные места отмечены в последней колонке.

Дата на листке выводится в трёх письменностях по правилам `tatarnetes/lib/alif.sh` (порт в `src/alif.py` даёт тот же результат). Латиница там ближе к Заманәлифу (например, «gıynwar», «comga»), чем к Яңалифу 1927 года; если нужен именно Яңалиф, правила стоит поправить в самом `alif.sh`, чтобы командная строка и картинки совпадали.

| Татарский | По-русски | Где | Что проверить |
|---|---|---|---|
"""
    body = "".join(f"| {a} | {b} | {c} | {d} |\n" for a, b, c, d in rows)
    tail = "\nКириллица — единственный источник: латиница и арабица на листке генерируются автоматически и отдельно не правятся.\n"
    write(path, head + body + tail)
    print(f"  phrases-review.md: {len(rows)} phrases")


def emoji():
    """Telegram custom emoji: 100x100 WebP each, plus out/preview-emoji.png on light and dark."""
    d = os.path.join(OUT, "emoji")
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    big = []
    for i in range(len(E.EMOJI)):
        name, svg = E.emoji_svg(i)
        src = os.path.join(d, "svg", f"{name}.svg")
        write(src, svg)
        png = os.path.join(d, f"{name}.png")
        run("rsvg-convert", "-w", "100", "-h", "100", src, "-o", png)
        run("cwebp", "-quiet", "-lossless", "-exact", png, "-o", os.path.join(d, f"{name}.webp"))
        b = os.path.join(tmp, f"emoji-{name}.png")
        run("rsvg-convert", "-w", "240", "-h", "240", src, "-o", b)
        big.append(b)
    small = sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".png"))
    parts = []
    for bg, fg in (("#f4f1e6", "#2b1d14"), ("#17212b", "#ffffff")):
        a = os.path.join(tmp, f"emoji-big-{bg[1:]}.png")
        run("magick", "montage", "-font", FONT, "-pointsize", "16", "-fill", fg, "-label", "%t", *big,
            "-tile", "10x", "-geometry", "240x240+10+10", "-background", bg, a)
        c = os.path.join(tmp, f"emoji-small-{bg[1:]}.png")
        run("magick", "montage", "-font", FONT, *small, "-tile", "17x", "-geometry", "100x100+6+6", "-background", bg, c)
        parts += [a, c]
    run("magick", *parts, "-background", "#888888", "-gravity", "center", "-append", "-depth", "8",
        os.path.join(OUT, "preview-emoji.png"))


def backgrounds():
    """Seamless 2560x2560 chat background tiles (light, dark, transparent) and a preview."""
    d = os.path.join(OUT, "backgrounds")
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    tiles = {}
    for name, svg in (("light", P.pattern_svg("light")), ("dark", P.pattern_svg("dark")), ("pattern", P.pattern_alpha_svg())):
        src = os.path.join(d, "svg", f"{name}.svg")
        write(src, svg)
        png = os.path.join(d, f"tatar-doodles-{name}.png")
        run("rsvg-convert", "-w", str(P.TILE), "-h", str(P.TILE), src, "-o", png)
        tiles[name] = png
    # preview: each tile repeated 2x2 at reduced size, so a seam would show
    parts = []
    for name in ("light", "dark"):
        t = os.path.join(tmp, f"bg-{name}.png")
        run("magick", tiles[name], "-resize", "900x900", t)
        q = os.path.join(tmp, f"bg-{name}-2x2.png")
        run("magick", "(", t, t, "+append", ")", "(", t, t, "+append", ")", "-append", q)
        parts.append(q)
    run("magick", *parts, "-background", "#888888", "-splice", "20x0", "+append", "-depth", "8",
        os.path.join(OUT, "preview-backgrounds.png"))


def slack():
    """Slack emoji: 128x128 PNG and four looping GIFs, a zip and out/preview-slack.png."""
    import zipfile
    d = os.path.join(OUT, "slack-emoji")
    tmp = os.path.join(OUT, ".tmp", "slack")
    os.makedirs(tmp, exist_ok=True)
    files = []
    for i in range(len(SL.STATIC)):
        name, svg = SL.static_svg(i)
        src = os.path.join(d, "svg", f"{name}.svg")
        write(src, svg)
        png = os.path.join(d, f"{name}.png")
        run("rsvg-convert", "-w", "128", "-h", "128", src, "-o", png)
        files.append(png)
    for name, frames_fn, delay in SL.ANIMATED:
        frames = []
        for k, (body, vb) in enumerate(frames_fn()):
            src = os.path.join(tmp, f"{name}-{k:02d}.svg")
            write(src, SL.frame_svg(body, vb))
            png = os.path.join(tmp, f"{name}-{k:02d}.png")
            run("rsvg-convert", "-w", "128", "-h", "128", src, "-o", png)
            frames.append(png)
        gif = os.path.join(d, f"{name}.gif")
        run("magick", "-delay", str(delay), "-dispose", "Background", *frames, "-loop", "0",
            "-background", "none", "-layers", "OptimizePlus", gif)
        files.append(gif)
    for f in files:
        if os.path.getsize(f) > 128 * 1024:
            raise SystemExit(f"{f}: larger than 128 KB, Slack will reject it")
    with zipfile.ZipFile(os.path.join(OUT, "slack-emoji.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.write(f, os.path.basename(f))
    stills = []
    for f in sorted(files):
        s = os.path.join(tmp, "still", os.path.basename(f).rsplit(".", 1)[0] + ".png")
        os.makedirs(os.path.dirname(s), exist_ok=True)
        run("magick", f + ("[3]" if f.endswith(".gif") else ""), "-filter", "point", "-resize", "256x256", s)
        stills.append(s)
    parts = []
    for bg, fg in (("#ffffff", "#1d1c1d"), ("#1a1d21", "#d1d2d3")):
        a = os.path.join(tmp, f"slack-{bg[1:]}.png")
        run("magick", "montage", "-font", FONT, "-pointsize", "18", "-fill", fg, "-label", "%t", *stills,
            "-tile", "9x", "-geometry", "256x256+12+12", "-background", bg, a)
        parts.append(a)
    run("magick", *parts, "-append", "-depth", "8", os.path.join(OUT, "preview-slack.png"))


def main(argv):
    parts = argv[:1] or ["characters", "stickers", "emoji", "slack", "backgrounds", *MONTH_PARTS, "phrases"]
    if parts[0] in MONTH_PARTS and len(argv) > 1:
        MONTH_PARTS[parts[0]]({int(x) for x in argv[1:]})
        return
    for p in parts:
        {"characters": characters, "stickers": stickers, "emoji": emoji, "slack": slack, "backgrounds": backgrounds,
         "phrases": phrases, **MONTH_PARTS}[p]()


if __name__ == "__main__":
    main(sys.argv[1:])
