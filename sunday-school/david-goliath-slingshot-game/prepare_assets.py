#!/usr/bin/env python3
"""Draw the offline slingshot game art. Monsters are original vector cartoons."""

from __future__ import annotations

import math
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
ASSET_DIR = ROOT / "assets"

# Sprite size and placement on the 1344x756 slide. Signs sit above the heads.
SPRITE_W = 280
SPRITE_H = 320
MONSTER_BOXES = {
    "lazy": (148, 220, 428, 540),
    "selfish": (532, 220, 812, 540),
    "fear": (916, 220, 1196, 540),
}

# Inner blank panel of the wooden sign, in sprite pixels (x0, y0, x1, y1).
SIGN_PANELS: dict[str, tuple[int, int, int, int]] = {
    "lazy": (46, 16, 234, 70),
    "selfish": (46, 16, 234, 70),
    "fear": (46, 16, 234, 70),
}

STYLES = {
    "lazy": {
        "fur": "#7CB342",
        "belly": "#E4F0A4",
        "belly_rim": "#C5D978",
        "horn": "#F4E2B8",
        "horn_dark": "#D7BE86",
        "outline": "#2F3D1C",
        "mouth": "#6B2430",
        "tongue": "#E36B78",
    },
    "selfish": {
        "fur": "#F08A2C",
        "belly": "#F8DC78",
        "belly_rim": "#E8C04A",
        "horn": "#F6E4B4",
        "horn_dark": "#D9C084",
        "outline": "#7A3A12",
        "mouth": "#6B2430",
        "tongue": "#E36B78",
    },
    "fear": {
        "fur": "#4BA3D9",
        "belly": "#E8E7A0",
        "belly_rim": "#CDD07A",
        "horn": "#F4E2B8",
        "horn_dark": "#D7BE86",
        "outline": "#1C4E70",
        "mouth": "#6B2430",
        "tongue": "#E36B78",
    },
}


def monster_svg(kind: str) -> str:
    """Flat cartoon monster holding a blank wooden sign. Head and horns stay clear of the board."""
    s = STYLES[kind]
    o = s["outline"]
    fur = s["fur"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SPRITE_W}" height="{SPRITE_H}" viewBox="0 0 {SPRITE_W} {SPRITE_H}">
  <g stroke="{o}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
    <rect x="52" y="68" width="16" height="108" rx="6" fill="#A56A32"/>
    <rect x="212" y="68" width="16" height="108" rx="6" fill="#A56A32"/>

    <ellipse cx="108" cy="298" rx="28" ry="14" fill="{fur}"/>
    <ellipse cx="172" cy="298" rx="28" ry="14" fill="{fur}"/>

    <ellipse cx="140" cy="228" rx="76" ry="64" fill="{fur}"/>
    <ellipse cx="80" cy="216" rx="15" ry="20" fill="{fur}"/>
    <ellipse cx="200" cy="216" rx="15" ry="20" fill="{fur}"/>
    <ellipse cx="140" cy="236" rx="40" ry="30" fill="{s["belly"]}" stroke="{s["belly_rim"]}" stroke-width="4"/>
    <ellipse cx="128" cy="228" rx="11" ry="6" fill="#FFF8DC" stroke="none"/>

    <path d="M80 198 C54 182, 50 156, 64 140" fill="none" stroke="{fur}" stroke-width="18"/>
    <path d="M200 198 C226 182, 230 156, 216 140" fill="none" stroke="{fur}" stroke-width="18"/>
    <path d="M80 198 C54 182, 50 156, 64 140" fill="none" stroke="{o}" stroke-width="5"/>
    <path d="M200 198 C226 182, 230 156, 216 140" fill="none" stroke="{o}" stroke-width="5"/>

    <ellipse cx="140" cy="156" rx="62" ry="50" fill="{fur}"/>

    <path d="M106 122 C98 100, 110 90, 124 104 C118 114, 114 122, 112 132 Z" fill="{s["horn"]}"/>
    <path d="M174 122 C182 100, 170 90, 156 104 C162 114, 166 122, 168 132 Z" fill="{s["horn"]}"/>
    <path d="M112 118 C110 108, 116 102, 120 110" fill="none" stroke="{s["horn_dark"]}" stroke-width="3"/>
    <path d="M168 118 C170 108, 164 102, 160 110" fill="none" stroke="{s["horn_dark"]}" stroke-width="3"/>

    <ellipse cx="60" cy="138" rx="16" ry="14" fill="{fur}"/>
    <ellipse cx="220" cy="138" rx="16" ry="14" fill="{fur}"/>
  </g>

  <ellipse cx="116" cy="150" rx="17" ry="19" fill="#FFFCF4" stroke="{o}" stroke-width="4"/>
  <ellipse cx="164" cy="150" rx="17" ry="19" fill="#FFFCF4" stroke="{o}" stroke-width="4"/>
  <circle cx="120" cy="154" r="7.5" fill="#2A2118"/>
  <circle cx="160" cy="154" r="7.5" fill="#2A2118"/>
  <circle cx="123" cy="150" r="2.8" fill="#FFFFFF"/>
  <circle cx="163" cy="150" r="2.8" fill="#FFFFFF"/>

  <path d="M110 174 Q140 198 170 174 Q140 186 110 174 Z" fill="{s["mouth"]}" stroke="{o}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M124 182 Q140 192 156 182" fill="{s["tongue"]}"/>
  <path d="M124 176 L130 185 L136 176 Z" fill="#FFF8EE"/>
  <path d="M144 176 L150 185 L156 176 Z" fill="#FFF8EE"/>

  <g stroke="{o}" stroke-width="5" stroke-linejoin="round">
    <rect x="34" y="6" width="212" height="72" rx="10" fill="#E2B56A"/>
    <rect x="46" y="16" width="188" height="54" rx="6" fill="#F0D7A2" stroke="#C4924A" stroke-width="3"/>
    <circle cx="48" cy="20" r="3.5" fill="#8A5A28" stroke="none"/>
    <circle cx="232" cy="20" r="3.5" fill="#8A5A28" stroke="none"/>
    <circle cx="48" cy="64" r="3.5" fill="#8A5A28" stroke="none"/>
    <circle cx="232" cy="64" r="3.5" fill="#8A5A28" stroke="none"/>
  </g>
</svg>
'''


def render_monster(kind: str) -> Image.Image:
    svg = monster_svg(kind)
    png_bytes = cairosvg.svg2png(
        bytestring=svg.encode("utf-8"),
        output_width=SPRITE_W,
        output_height=SPRITE_H,
    )
    from io import BytesIO

    return Image.open(BytesIO(png_bytes)).convert("RGBA")


def draw_background(width: int = 1344, height: int = 756) -> Image.Image:
    img = Image.new("RGB", (width, height), (253, 236, 196))
    draw = ImageDraw.Draw(img)

    draw.rectangle((0, 0, width - 1, height - 1), outline=(92, 58, 32), width=10)
    draw.rectangle((10, 10, width - 11, height - 11), outline=(232, 196, 120), width=4)

    for y in range(18, 500):
        t = (y - 18) / 482
        r = int(255 - 6 * t)
        g = int(196 + 28 * t)
        b = int(92 + 48 * t)
        draw.line((18, y, width - 19, y), fill=(r, g, b))

    cx, cy = width // 2, 430
    ray = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ray_draw = ImageDraw.Draw(ray)
    for i in range(28):
        ang = (i / 28) * math.tau
        x2 = cx + int(math.cos(ang) * 900)
        y2 = cy + int(math.sin(ang) * 900)
        colour = (255, 248, 210, 70) if i % 2 == 0 else (255, 236, 170, 40)
        ray_draw.polygon(
            [
                (cx, cy),
                (cx + int(math.cos(ang - 0.05) * 900), cy + int(math.sin(ang - 0.05) * 900)),
                (x2, y2),
            ],
            fill=colour,
        )
    img = Image.alpha_composite(img.convert("RGBA"), ray).convert("RGB")
    draw = ImageDraw.Draw(img)

    draw.ellipse((-80, 455, 520, 700), fill=(126, 168, 78))
    draw.ellipse((820, 450, 1450, 710), fill=(118, 160, 74))
    draw.rectangle((18, 500, width - 19, height - 19), fill=(122, 164, 72))
    for y in range(500, height - 18):
        shade = int(8 * ((y - 500) / 240))
        draw.line((18, y, width - 19, y), fill=(122 - shade, 164 - shade, 72 - shade // 2))

    def bush(x, y, s, colour):
        draw.ellipse((x, y, x + s, y + int(s * 0.72)), fill=colour)
        draw.ellipse((x + s * 0.35, y - s * 0.18, x + s * 1.15, y + s * 0.55), fill=colour)

    bush(28, 430, 150, (78, 130, 62))
    bush(120, 455, 120, (90, 142, 68))
    bush(1080, 425, 160, (78, 130, 62))
    bush(1188, 460, 120, (90, 142, 68))

    rng = np.random.default_rng(7)
    for _ in range(80):
        x = int(rng.integers(40, width - 40))
        y = int(rng.integers(530, height - 40))
        draw.line((x, y, x + 3, y - 10), fill=(86, 130, 52), width=2)
    for sx, sy, ss in (
        (70, 250, 10),
        (1240, 240, 12),
        (90, 620, 11),
        (1230, 610, 10),
        (200, 200, 8),
        (1100, 190, 8),
    ):
        star(draw, sx, sy, ss, (255, 214, 64), (196, 120, 32))

    draw.polygon(
        [(150, 28), (1194, 28), (1230, 78), (1194, 128), (150, 128), (114, 78)],
        fill=(255, 236, 186),
        outline=(120, 62, 28),
    )
    draw.polygon([(70, 48), (168, 36), (150, 78), (168, 120), (70, 108), (96, 78)], fill=(242, 176, 48))
    draw.polygon(
        [(1274, 48), (1176, 36), (1194, 78), (1176, 120), (1274, 108), (1248, 78)],
        fill=(242, 176, 48),
    )
    draw.rounded_rectangle((210, 148, 1134, 214), radius=18, fill=(92, 42, 36))
    return img


def star(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, fill, outline) -> None:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=outline)


def draw_slingshot() -> Image.Image:
    img = Image.new("RGBA", (320, 280), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    wood = (138, 84, 42, 255)
    wood_dark = (92, 52, 24, 255)
    d.rounded_rectangle((138, 150, 182, 272), radius=16, fill=wood, outline=wood_dark, width=4)
    d.polygon([(150, 168), (78, 58), (112, 42), (176, 150)], fill=wood, outline=wood_dark)
    d.polygon([(170, 168), (242, 58), (208, 42), (144, 150)], fill=wood, outline=wood_dark)
    d.ellipse((68, 28, 122, 72), fill=(156, 98, 50, 255), outline=wood_dark, width=4)
    d.ellipse((198, 28, 252, 72), fill=(156, 98, 50, 255), outline=wood_dark, width=4)
    d.line((96, 52, 188, 128), fill=(78, 46, 24, 255), width=6)
    d.line((224, 52, 214, 128), fill=(78, 46, 24, 255), width=6)
    d.ellipse((168, 112, 236, 158), fill=(176, 118, 72, 255), outline=wood_dark, width=3)
    d.ellipse((196, 138, 292, 214), fill=(244, 198, 162, 255), outline=(176, 118, 88, 255), width=3)
    d.ellipse((176, 158, 220, 198), fill=(244, 198, 162, 255), outline=(176, 118, 88, 255), width=3)
    d.ellipse((214, 128, 248, 158), fill=(244, 198, 162, 255), outline=(176, 118, 88, 255), width=3)
    return img


def draw_stone() -> Image.Image:
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((6, 8, 58, 58), fill=(120, 120, 124), outline=(60, 60, 64), width=3)
    d.ellipse((16, 16, 32, 30), fill=(190, 190, 194))
    return img


def draw_burst(fill, outline, size=220) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = size // 2
    pts = []
    spikes = 12
    for i in range(spikes * 2):
        ang = -math.pi / 2 + i * math.pi / spikes
        rad = size * 0.48 if i % 2 == 0 else size * 0.30
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill, outline=outline)
    return img


def draw_star_png(size=96) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    star(d, size // 2, size // 2, size // 2 - 4, (255, 214, 64, 255), (196, 120, 32, 255))
    return img


def draw_sparkle(size=72) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = size // 2
    d.polygon(
        [(c, 4), (c + 8, c - 8), (size - 4, c), (c + 8, c + 8), (c, size - 4), (c - 8, c + 8), (4, c), (c - 8, c - 8)],
        fill=(255, 255, 230, 255),
    )
    return img


def prepare() -> dict[str, Path]:
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}

    bg_path = ASSET_DIR / "background.png"
    draw_background().save(bg_path)
    paths["background"] = bg_path

    svg_dir = ASSET_DIR / "svg"
    svg_dir.mkdir(exist_ok=True)
    for name in MONSTER_BOXES:
        svg_path = svg_dir / f"monster_{name}.svg"
        svg_path.write_text(monster_svg(name), encoding="utf-8")
        out = ASSET_DIR / f"monster_{name}.png"
        render_monster(name).save(out)
        paths[name] = out

    sling_path = ASSET_DIR / "slingshot.png"
    draw_slingshot().save(sling_path)
    paths["slingshot"] = sling_path

    stone_path = ASSET_DIR / "stone.png"
    draw_stone().save(stone_path)
    paths["stone"] = stone_path

    pow_path = ASSET_DIR / "burst_pow.png"
    draw_burst((255, 214, 64, 255), (196, 72, 32, 255), 240).save(pow_path)
    paths["pow"] = pow_path

    star_path = ASSET_DIR / "star.png"
    draw_star_png().save(star_path)
    paths["star"] = star_path

    sparkle_path = ASSET_DIR / "sparkle.png"
    draw_sparkle().save(sparkle_path)
    paths["sparkle"] = sparkle_path
    return paths


if __name__ == "__main__":
    made = prepare()
    for key, path in made.items():
        print(f"{key}: {path}")
