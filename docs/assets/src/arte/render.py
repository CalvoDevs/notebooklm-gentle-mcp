"""Compone la portada de NotebookLM desde el collage y el logo locales."""
import math
import os
from pathlib import Path
import random
import subprocess
import tempfile

import cairo

SRC = Path(__file__).resolve().parent
OUT = SRC.parents[1] / 'arte'
LOGO = OUT.parents[1] / 'brand' / 'calvodev-logo.png'
W, H = 1200, 675
FPS, FRAMES = 12, 60
CREAM = (1, .94, .81)
PLUM = (.22, .13, .21)
PINK = (.91, .35, .48)
TEAL = (.32, .68, .66)
GOLD = (1, .66, .29)

# Borde a mano de la capa entintada. La copia corrida deja asomar el papel rosa.
PATCH = [(67, 386), (92, 381), (105, 366), (133, 370), (145, 360), (162, 364),
         (174, 350), (202, 353), (224, 343), (243, 347), (257, 340), (290, 343),
         (310, 334), (328, 339), (350, 333), (361, 345), (386, 345), (401, 359),
         (417, 356), (416, 381), (429, 393), (422, 412), (435, 438), (427, 461),
         (442, 486), (432, 504), (440, 524), (432, 545), (435, 560), (416, 581),
         (419, 599), (396, 604), (392, 622), (372, 622), (349, 636), (326, 631),
         (307, 641), (284, 635), (271, 648), (252, 640), (225, 644), (209, 636),
         (188, 643), (166, 634), (148, 640), (130, 630), (110, 632), (104, 620),
         (83, 615), (91, 598), (75, 581), (80, 563), (67, 550), (77, 526),
         (65, 504), (73, 486), (61, 461), (70, 441), (58, 424), (70, 406)]


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-hide_banner', '-loglevel', 'error',
                    '-filter_threads', '1', '-filter_complex_threads', '1', *map(str, args)], check=True)


def path(ctx, points):
    ctx.move_to(*points[0])
    for point in points[1:]:
        ctx.line_to(*point)
    ctx.close_path()


def ink(ctx, points, color):
    path(ctx, points)
    ctx.set_source_rgba(*color)
    ctx.fill()


def shifted(points, dx, dy):
    return [(x + dx, y + dy) for x, y in points]


def lettering(ctx):
    ctx.select_font_face('Liberation Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for words, x, y, size, color in (
        ('NotebookLM', 57, 131, 78, PLUM),
        ('Gentle MCP', 58, 212, 78, PLUM),
        ('Creá un cuaderno y preguntale', 60, 262, 31, PLUM),
        ('desde Pi o Gentle Shell.', 60, 301, 31, PLUM),
    ):
        ctx.set_font_size(size)
        if size == 78:
            ctx.move_to(x + 3, y + 4)
            ctx.set_source_rgb(*GOLD)
            ctx.show_text(words)
        ctx.move_to(x, y)
        ctx.set_source_rgb(*color)
        ctx.show_text(words)


def brand(ctx):
    ink(ctx, shifted(PATCH, 5, 8), (*PLUM, .19))
    ink(ctx, shifted(PATCH, -7, 4), PINK)
    ink(ctx, shifted(PATCH, 3, -3), CREAM)
    ink(ctx, PATCH, PLUM)
    ctx.save()
    path(ctx, PATCH)
    ctx.clip()
    ink(ctx, [(44, 400), (117, 371), (139, 363), (108, 392), (81, 399), (69, 417)], TEAL)
    ink(ctx, [(372, 608), (444, 563), (427, 615), (374, 646), (332, 648)], PINK)
    ink(ctx, [(392, 607), (449, 574), (451, 589), (383, 626), (367, 628)], GOLD)
    # Grano fijo y puntos de serigrafía, sin tocar los píxeles del logotipo.
    rng = random.Random(7)
    ctx.set_source_rgba(*CREAM, .20)
    for _ in range(7800):
        x, y = rng.uniform(55, 446), rng.uniform(331, 650)
        ctx.rectangle(x, y, rng.uniform(.4, 1.9), rng.uniform(.25, 1.1))
    ctx.fill()
    for x in range(63, 452, 7):
        for y in range(340, 651, 7):
            distance = min(x - 63, 445 - x, y - 333, 647 - y)
            if 0 < distance < 36:
                ctx.new_sub_path()
                ctx.arc(x, y, 2.15 - .045 * distance, 0, math.tau)
    ctx.set_source_rgba(*PINK, .53)
    ctx.fill()
    ctx.restore()

    logo = cairo.ImageSurface.create_from_png(str(LOGO))
    ctx.save()
    ctx.translate(112, 356)
    ctx.scale(270 / logo.get_width(), 270 / logo.get_height())
    ctx.set_source_surface(logo)
    ctx.paint()
    ctx.restore()


# Destellos entintados al lado del enchufe. La primera y última pose quedan en reposo.
RAYS = (
    ((1039, 177), (1018, 151), (1013, 137), CREAM),
    ((1076, 151), (1069, 122), (1064, 118), GOLD),
    ((1136, 168), (1155, 141), (1169, 132), CREAM),
    ((1140, 224), (1170, 212), (1190, 211), PINK),
    ((1119, 281), (1137, 305), (1144, 322), GOLD),
)


def sparks(ctx, time):
    for i, (root, bend, tip, hue) in enumerate(RAYS):
        phase = (time - .66 - i * .09) % 2.5
        if phase >= .83:
            continue
        amount = math.sin(math.pi * phase / .83) ** 2
        if amount < .025:
            continue
        x, y = root
        xx, yy = bend
        u, v = tip
        points = [(x, y), (xx - 1, yy + 5), (xx + 2, yy + 1),
                  (u, v), (xx + 8, yy - 1), (xx + 4, yy + 8)]
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(.42 + amount * .58, .42 + amount * .58)
        ctx.translate(-x, -y)
        ink(ctx, shifted(points, 2, 1), (*PLUM, amount * .78))
        ink(ctx, points, (*hue, amount))
        ctx.restore()


def render(scratch):
    ffmpeg('-i', SRC / 'portada-base.webp', '-frames:v', 1, '-update', 1, scratch / 'base.png')
    base = cairo.ImageSurface.create_from_png(str(scratch / 'base.png'))
    ctx = cairo.Context(base)
    lettering(ctx)
    brand(ctx)

    for i in range(FRAMES):
        frame = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(frame)
        ctx.set_source_surface(base)
        ctx.paint()
        sparks(ctx, i / FPS)
        frame.write_to_png(str(scratch / f'frame-{i:02}.png'))

    frames = scratch / 'frame-%02d.png'
    palette = scratch / 'palette.png'
    ffmpeg('-framerate', FPS, '-i', frames, '-vf', 'palettegen=stats_mode=full',
           '-frames:v', 1, '-update', 1, palette)
    ffmpeg('-framerate', FPS, '-i', frames, '-i', palette,
           '-lavfi', 'paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
           '-gifflags', '+offsetting+transdiff', '-map_metadata', -1, '-loop', 0,
           OUT / 'portada.gif')
    ffmpeg('-i', scratch / 'frame-00.png', '-map_metadata', -1, '-frames:v', 1,
           '-c:v', 'libwebp', '-quality', 90, OUT / 'portada.webp')


if __name__ == '__main__':
    tmp = Path(os.environ.get('TMPDIR', '/var/tmp')).resolve()
    if not tmp.is_relative_to('/var/tmp'):
        raise SystemExit('Usá un TMPDIR bajo /var/tmp.')
    with tempfile.TemporaryDirectory(prefix='notebooklm-portada-', dir=tmp) as folder:
        render(Path(folder))
