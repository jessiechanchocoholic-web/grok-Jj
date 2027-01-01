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

# Pixel boxes on the 1344x756 reference. Slightly padded so signs and feet stay intact.
MONSTER_BOXES = {
    "lazy": (168, 228, 438, 560),
    "selfish": (532, 228, 818, 538),
    "fear": (900, 228, 1185, 560),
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


def _background_candidate(crop_rgb: np.ndarray, crop_hsv: np.ndarray, gray: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sky, sunburst, grass and bushes. Dark cartoon outlines stay as barriers."""
    r = crop_rgb[:, :, 0].astype(np.int16)
    g = crop_rgb[:, :, 1].astype(np.int16)
    b = crop_rgb[:, :, 2].astype(np.int16)
    h, s, v = crop_hsv[:, :, 0], crop_hsv[:, :, 1], crop_hsv[:, :, 2]
    sky = (r > 175) & (g > 105) & (b < 210) & (r > b + 25) & (g > b + 8) & (v > 145)
    ray = (r > 225) & (g > 205) & (b > 130) & (s < 110)
    grass = (g > r - 5) & (g > b + 12) & (g > 60) & (h >= 22) & (h <= 100) & (s > 18)
    bush = (g > r + 5) & (g > b + 5) & (g < 140) & (r < 120) & (h >= 30) & (h <= 95)
    outline = gray < 62
    scenery = sky | ray | grass | bush
    return scenery & (~outline), outline, scenery


def _flood_from_border(candidate: np.ndarray) -> np.ndarray:
    h, w = candidate.shape
    filled = np.where(candidate, 255, 0).astype(np.uint8)
    for x in range(w):
        for y in (0, h - 1):
            if filled[y, x] == 255:
                mask = np.zeros((h + 2, w + 2), np.uint8)
                cv2.floodFill(filled, mask, (x, y), 128)
    for y in range(h):
        for x in (0, w - 1):
            if filled[y, x] == 255:
                mask = np.zeros((h + 2, w + 2), np.uint8)
                cv2.floodFill(filled, mask, (x, y), 128)
    return filled == 128


def _grow_background(background: np.ndarray, crop_rgb: np.ndarray, outline: np.ndarray, steps: int = 10) -> np.ndarray:
    """Eat anti-aliased sky/grass fringe without crossing dark outlines."""
    bg = background.copy()
    rgb = crop_rgb.astype(np.float32)
    kernel = np.ones((3, 3), np.uint8)
    for _ in range(steps):
        dilated = cv2.dilate(bg.astype(np.uint8), kernel, 1).astype(bool)
        cand = dilated & (~bg) & (~outline)
        if not cand.any():
            break
        weight = cv2.blur(bg.astype(np.float32), (5, 5))
        means = []
        bg_f = bg.astype(np.float32)
        for c in range(3):
            num = cv2.blur(rgb[:, :, c] * bg_f, (5, 5))
            means.append(num / np.maximum(weight, 1e-3))
        mean = np.stack(means, axis=2)
        dist = np.sqrt(((rgb - mean) ** 2).sum(axis=2))
        take = cand & (weight > 0.05) & (dist < 38)
        if not take.any():
            break
        bg[take] = True
    return bg


def _defringe(rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Replace edge colours with nearby interior colour so sky does not bleed through."""
    interior = alpha >= 250
    if not interior.any():
        return rgb
    out = rgb.copy()
    fringe = (alpha > 0) & (alpha < 250)
    if not fringe.any():
        out[alpha == 0] = 0
        return out
    known = interior.copy()
    colour = rgb.copy()
    h, w = alpha.shape
    for _ in range(6):
        pending = fringe & (~known)
        if not pending.any():
            break
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                ys, xs = np.where(pending)
                ny, nx = ys + dy, xs + dx
                valid = (ny >= 0) & (ny < h) & (nx >= 0) & (nx < w)
                ys, xs, ny, nx = ys[valid], xs[valid], ny[valid], nx[valid]
                take = known[ny, nx]
                if take.any():
                    colour[ys[take], xs[take]] = colour[ny[take], nx[take]]
                    known[ys[take], xs[take]] = True
                    pending[ys[take], xs[take]] = False
    out[fringe] = colour[fringe]
    out[alpha == 0] = 0
    return out


def _sky_like(rgb: np.ndarray) -> np.ndarray:
    """Sunburst sky and pale rays. Monster fur, horns and eye whites are excluded later."""
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    pale = (r > 226) & (g > 188) & (b > 115) & (r + 12 >= g)
    gold = (r > 210) & (g > 155) & (b > 68) & (b < 175) & (r > g + 8) & (g > b + 18)
    orange_fur = (r > 205) & (g > 115) & (g < 200) & (b < 120) & (r > g + 32)
    green = (g > r - 8) & (g > b + 8) & (g > 70)
    blue = (b > r + 8) & (b > g - 5) & (b > 90)
    return (pale | gold) & (~orange_fur) & (~green) & (~blue)


def _protect_eyes_and_horns(rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Keep pale eye whites and horns that sit inside a dark cartoon outline."""
    h, w = alpha.shape
    gray = rgb.mean(axis=2)
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    pale = (alpha > 40) & (r > 195) & (g > 170) & (b > 115) & (gray > 145)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(pale.astype(np.uint8), 8)
    protect = np.zeros((h, w), bool)
    for i, area in enumerate(stats[1:, cv2.CC_STAT_AREA], start=1):
        if area < 30 or area > 2800:
            continue
        comp = labels == i
        dilated = cv2.dilate(comp.astype(np.uint8), np.ones((3, 3), np.uint8), 2).astype(bool)
        ring = dilated & (~comp)
        if not ring.any() or float((gray[ring] < 120).mean()) <= 0.40:
            continue
        ys, _xs = np.where(comp)
        if h * 0.30 < float(ys.mean()) < h * 0.70:
            protect[comp] = True
    return protect


def _sign_bottom(rgb: np.ndarray, alpha: np.ndarray) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Per-column bottom edge of the wooden sign, ignoring sky-coloured pixels."""
    h, w = alpha.shape
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    sky = _sky_like(rgb)
    wood = (
        (alpha > 150)
        & (~sky)
        & (r > 165)
        & (r < 236)
        & (g > 115)
        & (g < 200)
        & (b > 60)
        & (b < 155)
        & (g > b)
        & (r > b + 20)
    )
    wood_u8 = cv2.morphologyEx(wood.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, labels, stats, _ = cv2.connectedComponentsWithStats((wood_u8 > 0).astype(np.uint8), 8)
    if n <= 1:
        bottom = np.full(w, int(h * 0.28), np.int16)
        return np.zeros((h, w), bool), bottom, int(w * 0.12), int(w * 0.88)
    idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    board = cv2.morphologyEx(
        (labels == idx).astype(np.uint8) * 255,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (29, 3)),
    )
    board = cv2.morphologyEx(board, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (13, 9))) > 0
    board &= ~sky
    # The sign lives in the upper part of the cut-out. Drop stray wood matches on the body.
    board[int(h * 0.48) :, :] = False
    bottom = np.full(w, -1, np.int16)
    for x in range(w):
        ys = np.where(board[:, x])[0]
        if len(ys):
            bottom[x] = int(ys.max())
    known = np.where(bottom >= 0)[0]
    if len(known) == 0:
        bottom[:] = int(h * 0.28)
        return board, bottom, int(w * 0.12), int(w * 0.88)
    median = int(np.median(bottom[known]))
    # A post or horn must not drag the sign bottom down the sprite.
    for x in known:
        if bottom[x] > median + 18:
            bottom[x] = median
    x_left, x_right = int(known.min()), int(known.max())
    for x in range(x_left, x_right + 1):
        if bottom[x] < 0:
            bottom[x] = int(bottom[known[np.argmin(np.abs(known - x))]])
    return board, bottom, x_left, x_right


def punch_enclosed_sky(im: Image.Image) -> Image.Image:
    """Remove sunburst sky trapped between the sign, posts and the monster body.

    Border flood cannot reach those pockets, and fill_holes would otherwise paint
    them back in as a lighter rectangle. Eyes and horns stay opaque.
    """
    arr = np.array(im)
    rgb = arr[:, :, :3]
    alpha = arr[:, :, 3].copy()
    h, w = alpha.shape
    gray = rgb.mean(axis=2)
    sky = _sky_like(rgb) & (alpha > 20)
    protect = _protect_eyes_and_horns(rgb, alpha)
    board, bottom, x_left, x_right = _sign_bottom(rgb, alpha)

    posts = np.zeros((h, w), bool)
    median_bottom = int(np.median(bottom[bottom >= 0]))
    post_cols = list(range(max(0, x_left - 4), min(w, x_left + 22))) + list(
        range(max(0, x_right - 22), min(w, x_right + 5))
    )
    for x in post_cols:
        y_start = max(0, int(bottom[x]) - 2)
        for y in range(y_start, min(h, median_bottom + 110)):
            if alpha[y, x] > 20 and gray[y, x] < 200 and not sky[y, x]:
                posts[y, x] = True
    posts = cv2.dilate(posts.astype(np.uint8), np.ones((3, 3), np.uint8), 1).astype(bool) & (~sky)

    below = np.zeros((h, w), bool)
    for x in range(w):
        edge = int(bottom[x]) if bottom[x] >= 0 else median_bottom
        below[edge + 2 :, x] = True
    zone = below & (np.arange(h)[:, None] < int(h * 0.64)) & (alpha > 20) & (~protect) & (~posts) & (~board)
    punch = zone & sky
    for _ in range(6):
        dilated = cv2.dilate(punch.astype(np.uint8), np.ones((3, 3), np.uint8), 1).astype(bool)
        near = (
            (rgb[:, :, 0] > 188)
            & (rgb[:, :, 1] > 140)
            & (rgb[:, :, 2] > 65)
            & (rgb[:, :, 0].astype(np.int16) > rgb[:, :, 2].astype(np.int16) + 12)
        )
        take = dilated & zone & (~punch) & near & (gray >= 58)
        if not take.any():
            break
        punch |= take

    alpha[punch] = 0
    alpha[protect] = np.maximum(alpha[protect], arr[:, :, 3][protect])
    arr[:, :, 3] = alpha
    arr[alpha == 0, :3] = 0
    return Image.fromarray(arr)


def cut_monster(src_bgr: np.ndarray, box: tuple[int, int, int, int]) -> Image.Image:
    """Cut one monster with a clean alpha matte. No sky, grass, or rectangular halo."""
    x0, y0, x1, y1 = box
    crop_bgr = src_bgr[y0:y1, x0:x1].copy()
    crop_rgb = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2RGB)
    crop_hsv = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2GRAY)
    candidate, outline, scenery = _background_candidate(crop_rgb, crop_hsv, gray)
    background = _flood_from_border(candidate)
    background = _grow_background(background, crop_rgb, outline)
    foreground = ~background

    n, labels, stats, _ = cv2.connectedComponentsWithStats(foreground.astype(np.uint8), 8)
    keep = np.zeros(gray.shape, np.uint8)
    grass = scenery & (crop_hsv[:, :, 0] >= 22) & (crop_hsv[:, :, 0] <= 100)
    for i, area in enumerate(stats[1:, cv2.CC_STAT_AREA], start=1):
        comp = labels == i
        grass_frac = float(grass[comp].mean()) if area else 1.0
        if area >= 500 and grass_frac < 0.55:
            keep[comp] = 255
    keep = fill_holes(keep)

    dist = cv2.distanceTransform(keep, cv2.DIST_L2, 3)
    keep[scenery & (keep > 0) & (dist < 6) & (~outline)] = 0
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, kernel)
    keep = fill_holes(keep)

    # Drop a 1px fringe of leftover scenery, then soften the matte.
    eroded = cv2.erode(keep, kernel, iterations=1)
    fringe = (keep > 0) & (eroded == 0) & scenery & (~outline)
    keep[fringe] = 0
    alpha = cv2.GaussianBlur(keep, (3, 3), 0)
    # Do not let the soft edge paint scenery outside the silhouette.
    outside = cv2.dilate(keep, kernel, iterations=1) == 0
    alpha[outside] = 0
    rgb = _defringe(crop_rgb, alpha)
    rgba = np.dstack([rgb, alpha])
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
        monster = punch_enclosed_sky(cut_monster(src, box))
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
