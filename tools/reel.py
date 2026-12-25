"""Reel propio de DVITAS: texto en movimiento, sin diapositivas del carrusel.

Lo llama render.py cuando spec.json tiene "reel": true y "reel_guion":
  "reel_guion": [{"texto": "Gancho con *palabra clave*", "icono": "movil"}, ...]   (6-9 escenas)
Iconos: movil, reloj, bocadillo, pregunta, luna, corazon, check, cara
Opcional por escena: "dur" (segundos). Prueba suelta: python3 tools/reel.py <carpeta>/spec.json
La escena 1 se ve completa en el primer fotograma (es la portada en la cuadricula).
"""
import json, math, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
W, H, FPS = 1080, 1920, 30
TEAL, NARANJA, CREMA = (3, 152, 158), (250, 118, 36), (243, 248, 247)
TINTA, BLANCO = (18, 57, 59), (255, 255, 255)
CX, CY, R = 540, 590, 190          # circulo naranja (firma visual)
TXT_Y, TXT_MAX = 850, 1430         # zona segura del texto
ICONOS = ("movil", "reloj", "bocadillo", "pregunta", "luna", "corazon", "check", "cara")
WIPE = 0.32


def font(n, s):
    return ImageFont.truetype(os.path.join(FONTS, n), s)


def plano(t):
    return re.sub(r"[^\wáéíóúüñ]+", " ", t.lower()).strip()


def validar(spec):
    g = spec.get("reel_guion") or []
    if not 5 <= len(g) <= 9:
        raise SystemExit("reel_guion: hacen falta de 5 a 9 escenas (ver GUIA.md, 'Guion del Reel')")
    if plano(g[0]["texto"]) == plano(spec["slides"][0].get("titulo", "")):
        raise SystemExit("reel_guion: el gancho del Reel no puede ser el titulo de la portada del carrusel")
    for k, e in enumerate(g, 1):
        if len(e["texto"].replace("*", "").split()) > 11:
            raise SystemExit(f"reel_guion: escena {k} con mas de 11 palabras; acortala")
        if e.get("icono", "pregunta") not in ICONOS:
            raise SystemExit(f"reel_guion: icono desconocido en la escena {k}; usa {', '.join(ICONOS)}")
    return g


def duracion(e):
    return e.get("dur") or max(1.7, 0.9 + 0.27 * len(e["texto"].split()))


def componer(texto, oscuro):
    """Palabras ya colocadas: [(sprite, x, y)]. oscuro = fondo turquesa."""
    words = [(w, k % 2 == 1) for k, p in enumerate(texto.split("*")) for w in p.split()]
    # signo suelto tras una palabra destacada -> se pega a ella
    junt = []
    for w, h in words:
        if junt and re.fullmatch(r"[.,;:!?»…]+", w):
            junt[-1] = (junt[-1][0] + w, junt[-1][1])
        else:
            junt.append((w, h))
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    for size in range(124, 63, -6):
        f = font("Poppins-Bold.ttf", size)
        sp, lh = d.textlength(" ", font=f), int(size * 1.2)
        lines, cur, cw = [], [], 0
        for w, h in junt:
            ww = d.textlength(w, font=f)
            if cur and cw + sp + ww > W - 170:
                lines.append((cur, cw)); cur, cw = [], 0
            cw += ww + (sp if cur else 0)
            cur.append((w, h, ww))
        lines.append((cur, cw))
        if max(c for _, c in lines) <= W - 170 and TXT_Y + lh * len(lines) <= TXT_MAX and len(lines) <= 4:
            break
    out = []
    for r, (ln, cw) in enumerate(lines):
        x = (W - cw) / 2
        for w, h, ww in ln:
            s = Image.new("RGBA", (int(ww) + 44, int(size * 1.5)), (0, 0, 0, 0))
            sd = ImageDraw.Draw(s)
            if h and oscuro:
                sd.rounded_rectangle([6, int(size * .78), ww + 36, int(size * 1.2)], radius=12, fill=NARANJA)
            sd.text((22, int(size * .12)), w, font=f, fill=BLANCO if oscuro else (TEAL if h else TINTA))
            out.append((s, x - 22, TXT_Y + r * lh))
            x += ww + sp
    return out


def icono(nombre, t):
    """Circulo naranja con dibujo blanco animado (dibujado a 2x)."""
    S = 4 * R
    im = Image.new("RGBA", (S, S), NARANJA + (0,))
    d = ImageDraw.Draw(im)
    c = S // 2
    d.ellipse([4, 4, S - 4, S - 4], fill=NARANJA)
    w = 26
    if nombre == "movil":
        dx = int(12 * math.sin(t * 26)) if t % 1.2 < .45 else 0
        d.rounded_rectangle([c - 115 + dx, c - 210, c + 115 + dx, c + 210], radius=36, fill=BLANCO)
        d.rounded_rectangle([c - 92 + dx, c - 170, c + 92 + dx, c + 150], radius=12, fill=NARANJA)
        d.ellipse([c - 16 + dx, c + 164, c + 16 + dx, c + 196], fill=NARANJA)
        rr = 38 + 10 * math.sin(t * 6)
        d.ellipse([c - rr + dx, c - 10 - rr, c + rr + dx, c - 10 + rr], fill=BLANCO)
    elif nombre == "reloj":
        d.ellipse([c - 200, c - 200, c + 200, c + 200], outline=BLANCO, width=w)
        for a, l in ((t * 3.2, 140), (t * .5 - 1, 95)):
            x, y = c + l * math.sin(a), c - l * math.cos(a)
            d.line([c, c, x, y], fill=BLANCO, width=w)
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=BLANCO)
        d.ellipse([c - 22, c - 22, c + 22, c + 22], fill=BLANCO)
    elif nombre == "bocadillo":
        d.rounded_rectangle([c - 200, c - 150, c + 200, c + 100], radius=90, fill=BLANCO)
        d.polygon([(c - 110, c + 80), (c - 20, c + 90), (c - 130, c + 190)], fill=BLANCO)
        for k in range(3):
            y = c - 25 - 22 * max(0, math.sin(t * 7 - k * .8))
            d.ellipse([c - 116 + k * 90, y - 26, c - 64 + k * 90, y + 26], fill=NARANJA)
    elif nombre == "pregunta":
        f = font("Poppins-Bold.ttf", 420)
        d.text((c, c + 6 + 16 * math.sin(t * 5)), "?", font=f, fill=BLANCO, anchor="mm")
    elif nombre == "luna":
        o = 90 + 8 * math.sin(t * 3)
        d.ellipse([c - 190, c - 190, c + 190, c + 190], fill=BLANCO)
        d.ellipse([c - 190 + o, c - 190 - o * .5, c + 190 + o, c + 190 - o * .5], fill=NARANJA)
    elif nombre == "corazon":
        k = 1 + .1 * max(0, math.sin(t * 7))
        p = []
        for j in range(120):
            a = j / 120 * 2 * math.pi
            p.append((c + k * 12 * 16 * math.sin(a) ** 3,
                      c - k * 12 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
        d.polygon(p, fill=BLANCO)
    elif nombre == "check":
        a, b, e = (c - 150, c + 10), (c - 40, c + 120), (c + 160, c - 120)
        q = min(1, t / .5)
        q1, q2 = min(1, q / .35), max(0, (q - .35) / .65)
        pts = [a, (a[0] + (b[0] - a[0]) * q1, a[1] + (b[1] - a[1]) * q1)]
        if q2:
            pts.append((b[0] + (e[0] - b[0]) * q2, b[1] + (e[1] - b[1]) * q2))
        d.line(pts, fill=BLANCO, width=50, joint="curve")
        for x, y in (pts[0], pts[-1]):
            d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=BLANCO)
    elif nombre == "cara":   # de triste a tranquila
        ab = 0.15 if t % 1.6 > 1.48 else 1
        for x in (c - 95, c + 95):
            d.ellipse([x - 28, c - 60 - 34 * ab, x + 28, c - 60 + 34 * ab], fill=BLANCO)
        m = -1 + 2 * min(1, max(0, (t - .5) / .7))
        p = [(c + x, c + 110 + m * 50 * (1 - (x / 120) ** 2) - m * 20) for x in range(-120, 121, 6)]
        d.line(p, fill=BLANCO, width=w, joint="curve")
        for x, y in (p[0], p[-1]):
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=BLANCO)
    return im


def rebote(p):
    p = min(1, max(0, p))
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def fotograma(esc, k, t):
    e = esc[k]
    im = Image.new("RGB", (W, H), e["bg"])
    d = ImageDraw.Draw(im)
    marca = BLANCO if e["osc"] else TEAL
    d.text((W / 2, 300), "DVITAS", font=e["fm"], fill=marca, anchor="mm")
    esc_c = (1 + .035 * math.sin(t * 4)) * (1 if k == 0 else .55 + .45 * rebote(t / .35))
    cx, cy = CX, CY + 10 * math.sin(t * 2.6)
    ic = icono(e["icono"], t)
    s = max(2, int(2 * R * esc_c))
    ic = ic.resize((s, s), Image.BILINEAR, reducing_gap=2)
    im.paste(ic, (int(cx - s / 2), int(cy - s / 2)), ic)
    for j, (sp, x, y) in enumerate(e["pal"]):
        if k == 0:
            p = 1
        else:
            p = (t - .06 - j * .075) / .22
        if p <= 0:
            continue
        dy = 0
        if p < 1:
            q = rebote(p)
            dy = 46 * (1 - q)
            sp = sp.copy()
            sp.putalpha(sp.getchannel("A").point(lambda v, a=min(1, p * 1.6): int(v * a)))
        im.paste(sp, (int(x), int(y + dy)), sp)
    return im


def make_reel_guion(spec, out, name="reel.mp4"):
    from render import ffmpeg_bin
    g = validar(spec)
    esc = []
    for k, e in enumerate(g):
        osc = k % 2 == 0
        esc.append(dict(osc=osc, bg=TEAL if osc else CREMA, icono=e.get("icono", "pregunta"),
                        pal=componer(e["texto"], osc), nf=round(duracion(e) * FPS), fm=font("Poppins-Bold.ttf", 40)))
    mp4 = os.path.join(out, name)
    ff = subprocess.Popen([ffmpeg_bin(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    nw, total = int(WIPE * FPS), 0
    for k, e in enumerate(esc):
        for f in range(e["nf"]):
            im = fotograma(esc, k, f / FPS)
            if k and f < nw:     # la escena nueva se abre desde el circulo
                prev = fotograma(esc, k - 1, (esc[k - 1]["nf"] + f) / FPS)
                r = R + (1500 - R) * ((f + 1) / nw) ** 2
                m = Image.new("L", (W // 2, H // 2), 0)
                ImageDraw.Draw(m).ellipse([(CX - r) / 2, (CY - r) / 2, (CX + r) / 2, (CY + r) / 2], fill=255)
                prev.paste(im, (0, 0), m.resize((W, H), Image.BILINEAR))
                im = prev
            if not total:
                im.save(os.path.join(out, "reel_portada.jpg"), quality=92)
            ff.stdin.write(im.tobytes())
            total += 1
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg ha fallado al montar el Reel")
    print("reel:", mp4, f"{total / FPS:.1f}s (guion propio)")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    p = sys.argv[1]
    make_reel_guion(json.load(open(p, encoding="utf-8")), os.path.dirname(os.path.abspath(p)))
