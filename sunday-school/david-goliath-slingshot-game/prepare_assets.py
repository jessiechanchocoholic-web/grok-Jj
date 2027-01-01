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
    "lazy": (42, 14, 238, 62),
    "selfish": (42, 14, 238, 62),
    "fear": (42, 14, 238, 62),
}

STYLES = {
    "lazy": {
        "fur": "#6FBF3C",
        "fur_dark": "#4E9A28",
        "belly": "#D7EE86",
        "belly_rim": "#B7D45A",
        "horn": "#F3E0B0",
        "horn_dark": "#D2B57A",
        "outline": "#243616",
        "mouth": "#5C1E2A",
        "tongue": "#E36B78",
    },
    "selfish": {
        "fur": "#F08A2A",
        "fur_dark": "#D56A16",
        "belly": "#F6D56A",
        "belly_rim": "#E0B43A",
        "horn": "#F6E4B4",
        "horn_dark": "#D4B57A",
        "outline": "#6A3010",
        "mouth": "#5C1E2A",
        "tongue": "#E36B78",
    },
    "fear": {
        "fur": "#3E9AD4",
        "fur_dark": "#2B78B0",
        "belly": "#E7E39A",
        "belly_rim": "#C9C56A",
        "horn": "#F3E0B0",
        "horn_dark": "#D2B57A",
        "outline": "#163E5C",
        "mouth": "#5C1E2A",
        "tongue": "#E36B78",
    },
}


def _spike_path(cx: float, cy: float, rx: float, ry: float, count: int, depth: float, start: float = -math.pi / 2) -> str:
    """Closed fur outline with rounded cartoon tufts, not jagged fragments."""
    pts = []
    steps = count * 2
    for i in range(steps):
        ang = start + i * math.tau / steps
        scale = 1.0 if i % 2 == 0 else max(0.70, 1.0 - depth)
        pts.append((cx + math.cos(ang) * rx * scale, cy + math.sin(ang) * ry * scale))
    parts = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(steps):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % steps]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        # Pull the control point outward on tuft tips and inward in the valleys.
        if i % 2 == 0:
            cxp = x1 + (x1 - cx) * 0.08
            cyp = y1 + (y1 - cy) * 0.08
        else:
            cxp, cyp = mx, my
        parts.append(f"Q {cxp:.1f} {cyp:.1f} {x2:.1f} {y2:.1f}")
    parts.append("Z")
    return " ".join(parts)


def _arm(path: str, fur: str, outline: str) -> str:
    return (
        f'<path d="{path}" fill="none" stroke="{outline}" stroke-width="18" stroke-linecap="round"/>'
        f'<path d="{path}" fill="none" stroke="{fur}" stroke-width="11" stroke-linecap="round"/>'
    )


def _hand(cx: float, cy: float, fur: str, outline: str) -> str:
    return (
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="15" ry="13" fill="{fur}" stroke="{outline}" stroke-width="4"/>'
        f'<path d="M{cx - 8:.1f} {cy - 2:.1f} Q{cx:.1f} {cy + 6:.1f} {cx + 8:.1f} {cy - 2:.1f}" '
        f'fill="none" stroke="{outline}" stroke-width="2.4" stroke-linecap="round"/>'
    )


def _horns(kind: str, s: dict[str, str]) -> str:
    horn = s["horn"]
    dark = s["horn_dark"]
    outline = s["outline"]
    if kind == "lazy":
        left = "M104 108 C88 78, 112 68, 128 92 C120 100, 114 106, 112 118 Z"
        right = "M176 108 C192 78, 168 68, 152 92 C160 100, 166 106, 168 118 Z"
        marks = (
            f'<path d="M112 100 C108 86, 118 78, 124 90" fill="none" stroke="{dark}" stroke-width="3"/>'
            f'<path d="M168 100 C172 86, 162 78, 156 90" fill="none" stroke="{dark}" stroke-width="3"/>'
        )
    elif kind == "selfish":
        left = "M110 106 C100 74, 124 64, 136 90 C128 98, 122 104, 118 116 Z"
        right = "M170 106 C180 74, 156 64, 144 90 C152 98, 158 104, 162 116 Z"
        marks = (
            f'<path d="M118 98 C116 84, 126 76, 132 88" fill="none" stroke="{dark}" stroke-width="3"/>'
            f'<path d="M162 98 C164 84, 154 76, 148 88" fill="none" stroke="{dark}" stroke-width="3"/>'
        )
    else:
        left = "M100 110 C78 76, 108 62, 128 92 C118 102, 110 108, 108 122 Z"
        right = "M180 110 C202 76, 172 62, 152 92 C162 102, 170 108, 172 122 Z"
        marks = (
            f'<path d="M108 102 C102 86, 116 74, 124 90" fill="none" stroke="{dark}" stroke-width="3"/>'
            f'<path d="M172 102 C178 86, 164 74, 156 90" fill="none" stroke="{dark}" stroke-width="3"/>'
        )
    return (
        f'<path d="{left}" fill="{horn}" stroke="{outline}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="{right}" fill="{horn}" stroke="{outline}" stroke-width="4" stroke-linejoin="round"/>'
        + marks
    )


def _face(kind: str, s: dict[str, str]) -> str:
    outline = s["outline"]
    if kind == "lazy":
        eyes = (
            f'<ellipse cx="114" cy="132" rx="20" ry="22" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="166" cy="132" rx="20" ry="22" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<circle cx="118" cy="136" r="7.4" fill="#2A2118"/>'
            f'<circle cx="170" cy="136" r="7.4" fill="#2A2118"/>'
            f'<circle cx="121" cy="132" r="2.7" fill="#FFFFFF"/>'
            f'<circle cx="173" cy="132" r="2.7" fill="#FFFFFF"/>'
        )
        mouth = (
            f'<path d="M100 152 Q140 188 180 152 Q140 170 100 152 Z" fill="{s["mouth"]}" stroke="{outline}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M120 170 Q140 184 160 170" fill="{s["tongue"]}"/>'
            f'<path d="M116 156 L125 168 L134 156 Z" fill="#FFF8EE"/>'
            f'<path d="M146 156 L155 168 L164 156 Z" fill="#FFF8EE"/>'
        )
    elif kind == "selfish":
        eyes = (
            f'<ellipse cx="116" cy="136" rx="18" ry="20" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="164" cy="136" rx="18" ry="20" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<circle cx="116" cy="140" r="7.2" fill="#2A2118"/>'
            f'<circle cx="164" cy="140" r="7.2" fill="#2A2118"/>'
            f'<circle cx="119" cy="136" r="2.6" fill="#FFFFFF"/>'
            f'<circle cx="167" cy="136" r="2.6" fill="#FFFFFF"/>'
        )
        mouth = (
            f'<path d="M106 158 Q140 196 174 158 Q140 176 106 158 Z" fill="{s["mouth"]}" stroke="{outline}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M122 176 Q140 190 158 176" fill="{s["tongue"]}"/>'
            f'<path d="M118 162 L126 176 L134 162 Z" fill="#FFF8EE"/>'
            f'<path d="M146 162 L154 176 L162 162 Z" fill="#FFF8EE"/>'
        )
    else:
        eyes = (
            f'<ellipse cx="112" cy="130" rx="21" ry="23" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="168" cy="130" rx="21" ry="23" fill="#FFFCF4" stroke="{outline}" stroke-width="3.5"/>'
            f'<circle cx="112" cy="134" r="6.6" fill="#2A2118"/>'
            f'<circle cx="168" cy="134" r="6.6" fill="#2A2118"/>'
            f'<circle cx="115" cy="130" r="2.5" fill="#FFFFFF"/>'
            f'<circle cx="171" cy="130" r="2.5" fill="#FFFFFF"/>'
        )
        mouth = (
            f'<path d="M96 150 Q140 192 184 150 Q140 172 96 150 Z" fill="{s["mouth"]}" stroke="{outline}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M118 172 Q140 188 162 172" fill="{s["tongue"]}"/>'
            f'<path d="M114 154 L124 170 L134 154 Z" fill="#FFF8EE"/>'
            f'<path d="M146 154 L156 170 L166 154 Z" fill="#FFF8EE"/>'
        )
    return eyes + mouth


def monster_svg(kind: str) -> str:
    """Three distinct flat monsters matching the lesson poses: spiky fur, horns, open mouths, raised signs."""
    s = STYLES[kind]
    fur = s["fur"]
    outline = s["outline"]
    if kind == "lazy":
        body = _spike_path(140, 222, 92, 62, 15, 0.18)
        head = _spike_path(140, 136, 64, 48, 13, 0.16)
        legs = (
            f'<ellipse cx="70" cy="292" rx="38" ry="15" fill="{fur}" stroke="{outline}" stroke-width="4.5" transform="rotate(-22 70 292)"/>'
            f'<ellipse cx="210" cy="292" rx="38" ry="15" fill="{fur}" stroke="{outline}" stroke-width="4.5" transform="rotate(22 210 292)"/>'
            f'<ellipse cx="48" cy="304" rx="17" ry="10" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="232" cy="304" rx="17" ry="10" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
        )
        arms = _arm("M74 204 C40 184, 34 150, 48 126", fur, outline) + _arm(
            "M206 204 C240 184, 246 150, 232 126", fur, outline
        )
        hands = _hand(46, 124, fur, outline) + _hand(234, 124, fur, outline)
        belly = f'<ellipse cx="140" cy="240" rx="44" ry="28" fill="{s["belly"]}" stroke="{s["belly_rim"]}" stroke-width="4"/>'
        posts = (
            f'<rect x="38" y="66" width="16" height="80" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
            f'<rect x="226" y="66" width="16" height="80" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
        )
    elif kind == "selfish":
        body = _spike_path(140, 220, 70, 68, 17, 0.16)
        head = _spike_path(140, 138, 56, 48, 15, 0.15)
        legs = (
            f'<ellipse cx="116" cy="294" rx="20" ry="13" fill="{fur}" stroke="{outline}" stroke-width="4.5"/>'
            f'<ellipse cx="164" cy="294" rx="20" ry="13" fill="{fur}" stroke="{outline}" stroke-width="4.5"/>'
            f'<ellipse cx="108" cy="304" rx="13" ry="8" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="172" cy="304" rx="13" ry="8" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
        )
        arms = _arm("M88 200 C60 180, 52 150, 60 128", fur, outline) + _arm(
            "M192 200 C220 180, 228 150, 220 128", fur, outline
        )
        hands = _hand(58, 126, fur, outline) + _hand(222, 126, fur, outline)
        belly = f'<ellipse cx="140" cy="238" rx="36" ry="26" fill="{s["belly"]}" stroke="{s["belly_rim"]}" stroke-width="4"/>'
        posts = (
            f'<rect x="50" y="66" width="16" height="82" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
            f'<rect x="214" y="66" width="16" height="82" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
        )
    else:
        body = _spike_path(140, 214, 66, 80, 18, 0.20)
        head = _spike_path(140, 130, 66, 54, 16, 0.22)
        legs = (
            f'<ellipse cx="112" cy="298" rx="22" ry="14" fill="{fur}" stroke="{outline}" stroke-width="4.5" transform="rotate(-6 112 298)"/>'
            f'<ellipse cx="168" cy="298" rx="22" ry="14" fill="{fur}" stroke="{outline}" stroke-width="4.5" transform="rotate(6 168 298)"/>'
            f'<ellipse cx="100" cy="308" rx="14" ry="8" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
            f'<ellipse cx="180" cy="308" rx="14" ry="8" fill="{s["fur_dark"]}" stroke="{outline}" stroke-width="3.5"/>'
        )
        arms = _arm("M86 188 C48 166, 40 136, 50 114", fur, outline) + _arm(
            "M194 188 C232 166, 240 136, 230 114", fur, outline
        )
        hands = _hand(48, 112, fur, outline) + _hand(232, 112, fur, outline)
        belly = f'<ellipse cx="140" cy="242" rx="34" ry="28" fill="{s["belly"]}" stroke="{s["belly_rim"]}" stroke-width="4"/>'
        posts = (
            f'<rect x="40" y="64" width="16" height="72" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
            f'<rect x="224" y="64" width="16" height="72" rx="5" fill="#A56A32" stroke="{outline}" stroke-width="3.5"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SPRITE_W}" height="{SPRITE_H}" viewBox="0 0 {SPRITE_W} {SPRITE_H}">
  {posts}
  {legs}
  <path d="{body}" fill="{fur}" stroke="{outline}" stroke-width="5" stroke-linejoin="round"/>
  {belly}
  <ellipse cx="126" cy="218" rx="10" ry="6" fill="#FFF8DC"/>
  {arms}
  <path d="{head}" fill="{fur}" stroke="{outline}" stroke-width="5" stroke-linejoin="round"/>
  {_horns(kind, s)}
  {_face(kind, s)}
  {hands}
  <g stroke="{outline}" stroke-width="4.5" stroke-linejoin="round">
    <rect x="28" y="4" width="224" height="68" rx="10" fill="#E2B56A"/>
    <rect x="42" y="14" width="196" height="48" rx="6" fill="#F0D7A2" stroke="#C4924A" stroke-width="3"/>
    <circle cx="46" cy="18" r="3.4" fill="#8A5A28" stroke="none"/>
    <circle cx="234" cy="18" r="3.4" fill="#8A5A28" stroke="none"/>
    <circle cx="46" cy="58" r="3.4" fill="#8A5A28" stroke="none"/>
    <circle cx="234" cy="58" r="3.4" fill="#8A5A28" stroke="none"/>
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
