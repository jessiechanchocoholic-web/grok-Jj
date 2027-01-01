#!/usr/bin/env python3
"""Cut cartoon pieces from the reference slide and draw supporting art."""

from __future__ import annotations

import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
ASSET_DIR = ROOT / "assets"
REF_CANDIDATES = [
    Path("/home/ubuntu/.cursor/projects/agent-repos-grok-Jj/assets/slide10_original.png"),
    Path("/home/ubuntu/.cursor/projects/agent-repos-grok-Jj/uploads/slide10_original_2a88.png"),
    ROOT / "assets" / "slide10_original.png",
]

# Pixel boxes on the 1344x756 reference.
MONSTER_BOXES = {
    "lazy": (175, 235, 430, 555),
    "selfish": (545, 240, 805, 525),
    "fear": (910, 230, 1175, 555),
}

FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def find_reference() -> Path:
    for path in REF_CANDIDATES:
        if path.exists():
            return path
    raise FileNotFoundError("找不到參考圖 slide10_original.png")


def fill_holes(mask: np.ndarray) -> np.ndarray:
    flood = mask.copy()
    ff = np.zeros((mask.shape[0] + 2, mask.shape[1] + 2), np.uint8)
    cv2.floodFill(flood, ff, (0, 0), 255)
    holes = cv2.bitwise_not(flood)
    return cv2.bitwise_or(mask, holes)


def cut_monster(src_bgr: np.ndarray, box: tuple[int, int, int, int]) -> Image.Image:
    x0, y0, x1, y1 = box
    mask = np.zeros(src_bgr.shape[:2], np.uint8)
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    rect = (x0 + 4, y0 + 4, max(1, x1 - x0 - 8), max(1, y1 - y0 - 8))
    cv2.grabCut(src_bgr, mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
    binmask = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype("uint8")
    crop = src_bgr[y0:y1, x0:x1].copy()
    m = binmask[y0:y1, x0:x1]
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, kernel)
    m = fill_holes(m)
    n, labels, stats, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    keep = np.zeros_like(m)
    if n > 1:
        for i, area in enumerate(stats[1:, cv2.CC_STAT_AREA], start=1):
            if area >= 80:
                keep[labels == i] = 255
        m = fill_holes(keep)
    alpha = cv2.GaussianBlur(m, (3, 3), 0)
    rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha
    return Image.fromarray(rgba)


def paint_sign_blank(im: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Cover baked sign lettering so PowerPoint real text can sit on top.

    Returns the cleaned image and the inner sign panel box (x0, y0, x1, y1)
    in the cut-out's own pixel coordinates.
    """
    arr = np.array(im)
    rgb = arr[:, :, :3].copy()
    alpha = arr[:, :, 3]
    h, w = alpha.shape
    top_h = int(h * 0.40)
    region = rgb[:top_h]
    band_a = alpha[:top_h]
    wood = (
        (band_a > 180)
        & (region[:, :, 0] > 145)
        & (region[:, :, 1] > 95)
        & (region[:, :, 0] > region[:, :, 2] + 25)
        & (region[:, :, 1] > region[:, :, 2] + 10)
    )
    wood_u8 = wood.astype(np.uint8) * 255
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    wood_u8 = cv2.morphologyEx(wood_u8, cv2.MORPH_CLOSE, kernel)
    n, labels, stats, _ = cv2.connectedComponentsWithStats((wood_u8 > 0).astype(np.uint8), 8)
    if n <= 1:
        panel = (int(w * 0.16), int(h * 0.04), int(w * 0.84), int(h * 0.28))
        color = np.array([212, 163, 102], dtype=np.uint8)
    else:
        idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        x, y, ww, hh, _area = stats[idx]
        inset = 10
        panel = (int(x + inset), int(y + inset), int(x + ww - inset), int(y + hh - inset))
        x0, y0, x1, y1 = panel
        sample = region[y0:y1, x0:x1]
        sample_a = band_a[y0:y1, x0:x1]
        wood_pixels = sample[(sample_a > 180) & (sample[:, :, 0] > 145) & (sample[:, :, 1] > 95)]
        color = (
            np.median(wood_pixels, axis=0).astype(np.uint8)
            if len(wood_pixels)
            else np.array([212, 163, 102], dtype=np.uint8)
        )

    x0, y0, x1, y1 = panel
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w, x1), min(top_h, y1)
    panel_rgb = region[y0:y1, x0:x1]
    panel_a = band_a[y0:y1, x0:x1]
    dark = (panel_a > 160) & (panel_rgb[:, :, 0] < 130) & (panel_rgb[:, :, 1] < 120)
    dark_u8 = dark.astype(np.uint8) * 255
    dark_u8 = cv2.dilate(dark_u8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=3)
    panel_rgb[dark_u8 > 0] = color
    region[y0:y1, x0:x1] = panel_rgb
    rgb[:top_h] = region
    arr[:, :, :3] = rgb
    return Image.fromarray(arr), (x0, y0, x1, y1)


def draw_background(width: int = 1344, height: int = 756) -> Image.Image:
    img = Image.new("RGB", (width, height), (253, 236, 196))
    draw = ImageDraw.Draw(img)

    # Outer frame like the reference slide.
    draw.rectangle((0, 0, width - 1, height - 1), outline=(92, 58, 32), width=10)
    draw.rectangle((10, 10, width - 11, height - 11), outline=(232, 196, 120), width=4)

    # Sky gradient, warm like the reference slide.
    for y in range(18, 500):
        t = (y - 18) / 482
        r = int(255 - 6 * t)
        g = int(196 + 28 * t)
        b = int(92 + 48 * t)
        draw.line((18, y, width - 19, y), fill=(r, g, b))

    # Sunburst rays.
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

    # Distant hills and grass.
    draw.ellipse((-80, 455, 520, 700), fill=(126, 168, 78))
    draw.ellipse((820, 450, 1450, 710), fill=(118, 160, 74))
    draw.rectangle((18, 500, width - 19, height - 19), fill=(122, 164, 72))
    for y in range(500, height - 18):
        shade = int(8 * ((y - 500) / 240))
        draw.line((18, y, width - 19, y), fill=(122 - shade, 164 - shade, 72 - shade // 2))

    # Bushes.
    def bush(x, y, s, colour):
        draw.ellipse((x, y, x + s, y + int(s * 0.72)), fill=colour)
        draw.ellipse((x + s * 0.35, y - s * 0.18, x + s * 1.15, y + s * 0.55), fill=colour)

    bush(28, 430, 150, (78, 130, 62))
    bush(120, 455, 120, (90, 142, 68))
    bush(1080, 425, 160, (78, 130, 62))
    bush(1188, 460, 120, (90, 142, 68))

    # Grass blades and little stars.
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

    # Decorative title ribbon (text is added later as real PowerPoint text).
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

    # Instruction plate.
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
    # Handle
    d.rounded_rectangle((138, 150, 182, 272), radius=16, fill=wood, outline=wood_dark, width=4)
    # Fork arms
    d.polygon([(150, 168), (78, 58), (112, 42), (176, 150)], fill=wood, outline=wood_dark)
    d.polygon([(170, 168), (242, 58), (208, 42), (144, 150)], fill=wood, outline=wood_dark)
    d.ellipse((68, 28, 122, 72), fill=(156, 98, 50, 255), outline=wood_dark, width=4)
    d.ellipse((198, 28, 252, 72), fill=(156, 98, 50, 255), outline=wood_dark, width=4)
    # Rubber bands and pouch
    d.line((96, 52, 188, 128), fill=(78, 46, 24, 255), width=6)
    d.line((224, 52, 214, 128), fill=(78, 46, 24, 255), width=6)
    d.ellipse((168, 112, 236, 158), fill=(176, 118, 72, 255), outline=wood_dark, width=3)
    # Hand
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
    d.polygon([(c, 4), (c + 8, c - 8), (size - 4, c), (c + 8, c + 8), (c, size - 4), (c - 8, c + 8), (4, c), (c - 8, c - 8)], fill=(255, 255, 230, 255))
    return img


# Inner wooden-sign panels, filled in by prepare() after the lettering is blanked.
SIGN_PANELS: dict[str, tuple[int, int, int, int]] = {}


def prepare() -> dict[str, Path]:
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    ref = find_reference()
    src = cv2.imread(str(ref), cv2.IMREAD_COLOR)
    if src is None:
        raise RuntimeError(f"無法讀取參考圖：{ref}")

    paths: dict[str, Path] = {}
    SIGN_PANELS.clear()
    bg = draw_background()
    bg_path = ASSET_DIR / "background.png"
    bg.save(bg_path)
    paths["background"] = bg_path

    for name, box in MONSTER_BOXES.items():
        monster = cut_monster(src, box)
        monster, panel = paint_sign_blank(monster)
        SIGN_PANELS[name] = panel
        out = ASSET_DIR / f"monster_{name}.png"
        monster.save(out)
        paths[name] = out

    sling = draw_slingshot()
    sling_path = ASSET_DIR / "slingshot.png"
    sling.save(sling_path)
    paths["slingshot"] = sling_path

    stone = draw_stone()
    stone_path = ASSET_DIR / "stone.png"
    stone.save(stone_path)
    paths["stone"] = stone_path

    pow_burst = draw_burst((255, 214, 64, 255), (196, 72, 32, 255), 240)
    pow_path = ASSET_DIR / "burst_pow.png"
    pow_burst.save(pow_path)
    paths["pow"] = pow_path

    star_path = ASSET_DIR / "star.png"
    draw_star_png().save(star_path)
    paths["star"] = star_path

    sparkle_path = ASSET_DIR / "sparkle.png"
    draw_sparkle().save(sparkle_path)
    paths["sparkle"] = sparkle_path

    # Keep a copy of the reference for documentation.
    ref_copy = ASSET_DIR / "slide10_original.png"
    Image.open(ref).save(ref_copy)
    paths["reference"] = ref_copy
    return paths


if __name__ == "__main__":
    made = prepare()
    for key, path in made.items():
        print(f"{key}: {path}")
