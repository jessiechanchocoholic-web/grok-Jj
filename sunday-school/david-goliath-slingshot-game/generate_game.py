#!/usr/bin/env python3
"""Generate the offline PowerPoint slingshot mini-game."""

from __future__ import annotations

import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Emu, Inches, Pt

from prepare_assets import MONSTER_BOXES, SIGN_PANELS, prepare

ROOT = Path(__file__).resolve().parent
ASSET_DIR = ROOT / "assets"
OUT_PPTX = ROOT / "信心投石器_小遊戲.pptx"

SLIDE_W_IN = 13.333333
SLIDE_H_IN = 7.5
IMG_W = 1344
IMG_H = 756

NSMAP = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
}

FONT = "Microsoft JhengHei"
FALLBACK_FONT = "Noto Sans CJK TC"


def emu_x(px: float) -> int:
    return int(px / IMG_W * SLIDE_W_IN * 914400)


def emu_y(px: float) -> int:
    return int(py_to_in(px) * 914400)


def py_to_in(px: float) -> float:
    return px / IMG_H * SLIDE_H_IN


def px_box(x: float, y: float, w: float, h: float):
    return emu_x(x), emu_y(y), emu_x(w), emu_y(h)


def set_run_font(run, size_pt: float, bold: bool, color: RGBColor) -> None:
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = FONT
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            rPr.append(el)
        el.set("typeface", FONT)


def add_text_box(slide, name, x, y, w, h, text, size, bold, color, align=PP_ALIGN.CENTER, fill=None):
    shape = slide.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h))
    shape.name = name
    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    try:
        tf._txBody.bodyPr.set("anchor", "ctr")
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_run_font(run, size, bold, color)
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    shape.line.fill.background()
    return shape


def add_round_rect(slide, name, x, y, w, h, fill: RGBColor, line: RGBColor | None = None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Emu(x), Emu(y), Emu(w), Emu(h))
    shape.name = name
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(2.5)
    # Soften rounding.
    try:
        shape.adjustments[0] = 0.2
    except Exception:
        pass
    return shape


def set_shape_alpha(shape, alpha_pct: float) -> None:
    """alpha_pct: 0 = transparent, 100 = opaque."""
    solid = shape.fill._xPr
    srgb = shape.fill.fore_color._xFill.find(qn("a:srgbClr"))
    if srgb is None:
        return
    for child in list(srgb):
        if child.tag == qn("a:alpha"):
            srgb.remove(child)
    alpha = OxmlElement("a:alpha")
    alpha.set("val", str(int(alpha_pct * 1000)))
    srgb.append(alpha)


def disable_advance_on_click(slide) -> None:
    sld = slide._element
    # Remove existing transition if any.
    for child in list(sld):
        if child.tag == qn("p:transition"):
            sld.remove(child)
    transition = OxmlElement("p:transition")
    transition.set("advClick", "0")
    # Insert before timing if present, else append.
    timing = sld.find(qn("p:timing"))
    if timing is not None:
        timing.addprevious(transition)
    else:
        sld.append(transition)


def shape_id_map(slide) -> dict[str, int]:
    mapping = {}
    for shape in slide.shapes:
        mapping[shape.name] = shape.shape_id
    return mapping


class Ids:
    def __init__(self) -> None:
        self.n = 1

    def next(self) -> int:
        value = self.n
        self.n += 1
        return value


def vis_set(ids: Ids, spid: int, visible: bool, delay_ms: int = 0) -> str:
    val = "visible" if visible else "hidden"
    return (
        f'<p:set><p:cBhvr><p:cTn id="{ids.next()}" dur="1" fill="hold">'
        f'<p:stCondLst><p:cond delay="{delay_ms}"/></p:stCondLst></p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
        f'</p:cBhvr><p:to><p:strVal val="{val}"/></p:to></p:set>'
    )


def effect_par(ids: Ids, node_type: str, delay_ms: int, preset_class: str, preset_id: int, behaviours: str, duration_ms: int | None = None) -> str:
    dur_attr = f' dur="{duration_ms}"' if duration_ms is not None else ""
    return (
        f'<p:par><p:cTn id="{ids.next()}" presetID="{preset_id}" presetClass="{preset_class}" '
        f'presetSubtype="0" fill="hold" nodeType="{node_type}">'
        f'<p:stCondLst><p:cond delay="{delay_ms}"/></p:stCondLst>'
        f"<p:childTnLst>{behaviours}</p:childTnLst>"
        f"</p:cTn></p:par>"
    )


def appear(ids: Ids, spid: int, delay_ms: int, node_type: str) -> str:
    return effect_par(ids, node_type, delay_ms, "entr", 1, vis_set(ids, spid, True, 0))


def disappear(ids: Ids, spid: int, delay_ms: int, node_type: str) -> str:
    # Exit fade-style hide; visibility set is reliable across platforms.
    return effect_par(ids, node_type, delay_ms, "exit", 1, vis_set(ids, spid, False, 0))


def motion_stone(ids: Ids, stone_id: int, delay_ms: int, dx: float, dy: float, node_type: str) -> str:
    # PowerPoint writes custom paths as M 0 0 L dx dy, with coordinates as
    # fractions of the slide size and origin at the shape's current position.
    path = f"M 0 0 L {dx:.4f} {dy:.4f} E"
    behaviours = (
        f'<p:animMotion origin="layout" path="{path}" pathEditMode="relative" ptsTypes="AA">'
        f'<p:cBhvr><p:cTn id="{ids.next()}" dur="550" fill="hold"/>'
        f'<p:tgtEl><p:spTgt spid="{stone_id}"/></p:tgtEl>'
        f"<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst>"
        f"</p:cBhvr></p:animMotion>"
    )
    return effect_par(ids, node_type, delay_ms, "path", 0, behaviours, 550)


def spin_shrink(ids: Ids, spid: int, delay_ms: int, node_type: str) -> str:
    behaviours = (
        f'<p:animRot by="21600000"><p:cBhvr>'
        f'<p:cTn id="{ids.next()}" dur="500" fill="hold"/>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        f"<p:attrNameLst><p:attrName>r</p:attrName></p:attrNameLst>"
        f"</p:cBhvr></p:animRot>"
        f'<p:animScale><p:cBhvr><p:cTn id="{ids.next()}" dur="500" fill="hold"/>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        f'</p:cBhvr><p:from x="100000" y="100000"/><p:to x="8000" y="8000"/></p:animScale>'
    )
    return effect_par(ids, node_type, delay_ms, "emph", 8, behaviours, 500)


def wrap_click_group(ids: Ids, effects_xml: str) -> str:
    # PowerPoint expects click wrapper > inner par > effect pars.
    return (
        f'<p:par><p:cTn id="{ids.next()}" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:par><p:cTn id="{ids.next()}" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f"<p:childTnLst>{effects_xml}</p:childTnLst>"
        f"</p:cTn></p:par></p:childTnLst></p:cTn></p:par>"
    )


def interactive_seq(ids: Ids, trigger_spid: int, effects_xml: str) -> str:
    click = (
        f'<p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{trigger_spid}"/></p:tgtEl></p:cond>'
    )
    return (
        f'<p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="{ids.next()}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
        f"<p:stCondLst>{click}</p:stCondLst>"
        f'<p:childTnLst>{wrap_click_group(ids, effects_xml)}</p:childTnLst>'
        f"</p:cTn>"
        f"<p:nextCondLst>{click}</p:nextCondLst>"
        f"</p:seq>"
    )


def build_timing(ids_map: dict[str, int]) -> str:
    ids = Ids()
    # Root ids 1.. reserved after we know count; start at 1.
    root_id = ids.next()  # 1
    main_id = ids.next()  # 2

    monsters = ("lazy", "selfish", "fear")
    others = {
        "lazy": ("selfish", "fear"),
        "selfish": ("lazy", "fear"),
        "fear": ("lazy", "selfish"),
    }

    def hit_effects(monster: str, first: bool, after_hide_extra: list[str], celebrate: bool) -> str:
        parts = []
        node = "clickEffect" if first else "withEffect"
        # Hide the pad that was clicked immediately: handled by caller via extra list at t=0.
        stone = ids_map[f"stone_{monster}"]
        pow_id = ids_map[f"pow_{monster}"]
        pow_txt = ids_map[f"powtxt_{monster}"]
        mon = ids_map[f"monster_{monster}"]
        signtxt = ids_map[f"signtxt_{monster}"]

        # Stone launch. Appear is an entrance, so the stone stays hidden until hit.
        dx, dy = STONE_PATHS[monster]
        parts.append(appear(ids, stone, 0, "clickEffect"))
        parts.append(motion_stone(ids, stone, 0, dx, dy, "withEffect"))
        parts.append(disappear(ids, stone, 550, "withEffect"))
        parts.append(appear(ids, pow_id, 520, "withEffect"))
        parts.append(appear(ids, pow_txt, 520, "withEffect"))
        parts.append(spin_shrink(ids, mon, 560, "withEffect"))
        parts.append(spin_shrink(ids, signtxt, 560, "withEffect"))
        parts.append(disappear(ids, mon, 1060, "withEffect"))
        parts.append(disappear(ids, signtxt, 1060, "withEffect"))
        parts.append(disappear(ids, pow_id, 1400, "withEffect"))
        parts.append(disappear(ids, pow_txt, 1400, "withEffect"))
        for name in after_hide_extra:
            parts.append(disappear(ids, ids_map[name], 0, "withEffect"))
        if celebrate:
            for celeb in CELEBRATION_NAMES:
                parts.append(appear(ids, ids_map[celeb], 1100, "withEffect"))
        return "".join(parts)

    sequences = []

    # Initial clicks on each monster pad.
    for monster in monsters:
        extra_show = []
        # After hitting this monster, reveal the "one down" pads on the other two.
        show_after = [f"pad_{other}_after_{monster}" for other in others[monster]]
        # Hide the other start pads at once. A fast second click must hit the
        # "one already down" pad, otherwise the celebration pad never appears.
        hide_other_starts = [f"pad_{other}_start" for other in others[monster]]
        effects = hit_effects(monster, True, [f"pad_{monster}_start", *hide_other_starts], celebrate=False)
        for pad in show_after:
            effects += appear(ids, ids_map[pad], 0, "withEffect")
        sequences.append(interactive_seq(ids, ids_map[f"pad_{monster}_start"], effects))

    # One monster already down: click the remaining monster's overlay pad.
    for down in monsters:
        for target in others[down]:
            remaining = [m for m in monsters if m not in (down, target)][0]
            hide_now = [
                f"pad_{target}_start",
                f"pad_{target}_after_{down}",
                f"pad_{remaining}_start",
            ]
            # Also hide any other after-one pads sitting on the target.
            for other_down in monsters:
                if other_down != target:
                    hide_now.append(f"pad_{target}_after_{other_down}")
            effects = hit_effects(target, True, hide_now, celebrate=False)
            # Reveal the last-monster pad.
            last_pad = f"pad_{remaining}_after_{''.join(sorted([down, target]))}"
            # We'll name last pads with sorted key.
            effects += appear(ids, ids_map[last_pad], 0, "withEffect")
            # Hide leftover after-one pads on the remaining monster so the last pad is the sole target.
            for other_down in monsters:
                if other_down != remaining:
                    effects += disappear(ids, ids_map[f"pad_{remaining}_after_{other_down}"], 0, "withEffect")
            sequences.append(interactive_seq(ids, ids_map[f"pad_{target}_after_{down}"], effects))

    # Last monster.
    for last in monsters:
        defeated = tuple(sorted(m for m in monsters if m != last))
        key = "".join(defeated)
        hide_now = [f"pad_{last}_start"]
        for other in monsters:
            if other != last:
                hide_now.append(f"pad_{last}_after_{other}")
        hide_now.append(f"pad_{last}_after_{key}")
        effects = hit_effects(last, True, hide_now, celebrate=True)
        sequences.append(interactive_seq(ids, ids_map[f"pad_{last}_after_{key}"], effects))

    # Hide stones, bursts, later pads and the celebration as soon as the slide opens.
    # Entrance effects already keep these hidden in PowerPoint; this is a second guard.
    hidden_names = []
    for monster in monsters:
        hidden_names.extend([f"stone_{monster}", f"pow_{monster}", f"powtxt_{monster}"])
    hidden_names.extend(CELEBRATION_NAMES)
    for down in monsters:
        for target in monsters:
            if target != down:
                hidden_names.append(f"pad_{target}_after_{down}")
    for last in monsters:
        defeated = "".join(sorted(m for m in monsters if m != last))
        hidden_names.append(f"pad_{last}_after_{defeated}")
    hide_effects = "".join(
        disappear(ids, ids_map[name], 0, "withEffect") for name in hidden_names
    )
    main_seq = (
        f'<p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="{main_id}" dur="indefinite" nodeType="mainSeq">'
        f"<p:childTnLst>{wrap_click_group(ids, hide_effects)}</p:childTnLst>"
        f"</p:cTn>"
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f"</p:seq>"
    )

    timing = (
        f'<p:timing xmlns:p="{NSMAP["p"]}" xmlns:a="{NSMAP["a"]}" xmlns:r="{NSMAP["r"]}">'
        f"<p:tnLst><p:par>"
        f'<p:cTn id="{root_id}" dur="indefinite" restart="never" nodeType="tmRoot">'
        f"<p:childTnLst>{main_seq}{''.join(sequences)}</p:childTnLst>"
        f"</p:cTn></p:par></p:tnLst>"
        f"</p:timing>"
    )
    return timing


# Stone starts near the slingshot pouch and flies to each monster centre.
# Paths are fractions of slide width/height, relative to the stone's start.
STONE_START = (790, 610)  # px
MONSTER_CENTERS = {
    "lazy": (288, 450),
    "selfish": (672, 450),
    "fear": (1056, 450),
}


def path_delta(monster: str) -> tuple[float, float]:
    sx, sy = STONE_START
    tx, ty = MONSTER_CENTERS[monster]
    return ((tx - sx) / IMG_W, (ty - sy) / IMG_H)


STONE_PATHS = {name: path_delta(name) for name in MONSTER_CENTERS}

CELEBRATION_NAMES = [
    "celeb_banner",
    "celeb_text",
    "celeb_star1",
    "celeb_star2",
    "celeb_star3",
    "celeb_star4",
    "celeb_spark1",
    "celeb_spark2",
    "celeb_spark3",
    "celeb_spark4",
]


def add_picture(slide, name, path: Path, x, y, w, h):
    pic = slide.shapes.add_picture(str(path), Emu(x), Emu(y), Emu(w), Emu(h))
    pic.name = name
    return pic


def build_game_slide(prs: Presentation, reset_target) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    # Background
    add_picture(slide, "background", ASSET_DIR / "background.png", 0, 0, emu_x(IMG_W), emu_y(IMG_H))

    add_text_box(
        slide,
        "title",
        *px_box(180, 36, 984, 84),
        "動動手指：信心投石器！",
        36,
        True,
        RGBColor(0x8B, 0x2E, 0x12),
    )
    add_text_box(
        slide,
        "instruction",
        *px_box(220, 154, 904, 54),
        "小朋友，伸出手指，用力點擊畫面上的大怪獸，大聲喊：靠著天主，我不怕！",
        18,
        True,
        RGBColor(0xFF, 0xFF, 0xFF),
    )

    add_picture(slide, "slingshot", ASSET_DIR / "slingshot.png", *px_box(590, 548, 250, 196))

    sign_labels = {"lazy": "懶惰", "selfish": "自私", "fear": "害怕"}

    for name, (x0, y0, x1, y1) in MONSTER_BOXES.items():
        w, h = x1 - x0, y1 - y0
        add_picture(slide, f"monster_{name}", ASSET_DIR / f"monster_{name}.png", *px_box(x0, y0, w, h))
        px0, py0, px1, py1 = SIGN_PANELS[name]
        add_text_box(
            slide,
            f"signtxt_{name}",
            *px_box(x0 + px0, y0 + py0, px1 - px0, py1 - py0),
            sign_labels[name],
            28,
            True,
            RGBColor(0x2B, 0x1A, 0x0C),
        )

    # Stones and POW bursts, one set per monster.
    for name, (cx, cy) in MONSTER_CENTERS.items():
        add_picture(slide, f"stone_{name}", ASSET_DIR / "stone.png", *px_box(STONE_START[0] - 18, STONE_START[1] - 18, 36, 36))
        add_picture(slide, f"pow_{name}", ASSET_DIR / "burst_pow.png", *px_box(cx - 90, cy - 90, 180, 180))
        add_text_box(
            slide,
            f"powtxt_{name}",
            *px_box(cx - 70, cy - 36, 140, 72),
            "砰！",
            32,
            True,
            RGBColor(0x8B, 0x1E, 0x12),
        )

    # Celebration appears in the middle of the field after all three monsters are gone.
    add_round_rect(
        slide,
        "celeb_banner",
        *px_box(250, 300, 844, 110),
        RGBColor(0xB8, 0x3A, 0x2A),
        RGBColor(0xF2, 0xC1, 0x4A),
    )
    add_text_box(
        slide,
        "celeb_text",
        *px_box(250, 312, 844, 86),
        "「靠著天主，我不怕！」",
        36,
        True,
        RGBColor(0xFF, 0xF3, 0xC4),
    )
    star_pos = [(180, 250), (1080, 250), (220, 430), (1060, 430)]
    for i, (sx, sy) in enumerate(star_pos, start=1):
        add_picture(slide, f"celeb_star{i}", ASSET_DIR / "star.png", *px_box(sx, sy, 72, 72))
    spark_pos = [(320, 280), (980, 280), (360, 430), (940, 430)]
    for i, (sx, sy) in enumerate(spark_pos, start=1):
        add_picture(slide, f"celeb_spark{i}", ASSET_DIR / "sparkle.png", *px_box(sx, sy, 48, 48))

    # Click pads: large targets for small children.
    pad_boxes = {}
    for name, (x0, y0, x1, y1) in MONSTER_BOXES.items():
        pad_boxes[name] = (x0 - 12, y0 - 8, (x1 - x0) + 24, (y1 - y0) + 16)

    def add_pad(pad_name, monster):
        x, y, w, h = pad_boxes[monster]
        pad = add_round_rect(slide, pad_name, *px_box(x, y, w, h), RGBColor(0xFF, 0xFF, 0xFF))
        set_shape_alpha(pad, 1)
        pad.line.fill.background()
        return pad

    monsters = ("lazy", "selfish", "fear")
    for m in monsters:
        add_pad(f"pad_{m}_start", m)
    for down in monsters:
        for target in monsters:
            if target != down:
                add_pad(f"pad_{target}_after_{down}", target)
    for last in monsters:
        defeated = "".join(sorted(m for m in monsters if m != last))
        add_pad(f"pad_{last}_after_{defeated}", last)

    # Reset button, always visible and above pads.
    reset = add_round_rect(
        slide,
        "reset",
        *px_box(36, 668, 230, 64),
        RGBColor(0x2F, 0x6B, 0x3A),
        RGBColor(0xFF, 0xF3, 0xC4),
    )
    add_text_box(
        slide,
        "reset_text",
        *px_box(36, 674, 230, 52),
        "再玩一次",
        22,
        True,
        RGBColor(0xFF, 0xFF, 0xFF),
    )
    reset.click_action.target_slide = reset_target
    # Also make the label clickable.
    # Text box hyperlink:
    # python-pptx textboxes support click_action too.
    # We'll set it after creation by finding the shape.
    for shape in slide.shapes:
        if shape.name == "reset_text":
            shape.click_action.target_slide = reset_target

    disable_advance_on_click(slide)

    # Inject timing after all shapes exist.
    ids_map = shape_id_map(slide)
    timing_xml = build_timing(ids_map)
    timing_el = etree.fromstring(timing_xml.encode("utf-8"))
    sld = slide._element
    old = sld.find(qn("p:timing"))
    if old is not None:
        sld.remove(old)
    sld.append(timing_el)


def build_teacher_slide(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_picture(slide, "background", ASSET_DIR / "background.png", 0, 0, emu_x(IMG_W), emu_y(IMG_H))
    add_text_box(
        slide,
        "title",
        *px_box(160, 40, 1024, 80),
        "老師說明：信心投石器小遊戲",
        34,
        True,
        RGBColor(0x8B, 0x2E, 0x12),
    )
    add_text_box(
        slide,
        "teacher_bar",
        *px_box(220, 154, 904, 54),
        "請先看說明，再按鍵盤 → 進入遊戲。",
        20,
        True,
        RGBColor(0xFF, 0xFF, 0xFF),
    )
    add_round_rect(
        slide,
        "teacher_card",
        *px_box(150, 230, 1044, 430),
        RGBColor(0xFF, 0xF6, 0xDC),
        RGBColor(0xC4, 0x96, 0x5A),
    )
    body = (
        "1. 請用電腦版 PowerPoint 開啟本檔，按 F5 或「投影片放映」。\n"
        "2. 小朋友用滑鼠點擊三隻怪獸：懶惰、自私、害怕。次序不限。\n"
        "3. 全部擊中後，會出現「靠著天主，我不怕！」。\n"
        "4. 下一位小朋友玩之前，請按左下角「再玩一次」。\n"
        "5. 遊戲進行時，點背景不會跳去下一張；老師可用鍵盤方向鍵離開。\n"
        "6. 本檔完全離線，不需要網絡、增益集或巨集。"
    )
    box = slide.shapes.add_textbox(Emu(emu_x(180)), Emu(emu_y(250)), Emu(emu_x(980)), Emu(emu_y(390)))
    box.name = "teacher_body"
    tf = box.text_frame
    tf.word_wrap = True
    first = True
    for line in body.split("\n"):
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(10)
        run = p.add_run()
        run.text = line
        set_run_font(run, 22, False, RGBColor(0x2B, 0x1A, 0x0C))
    disable_advance_on_click(slide)


def build_presentation() -> Path:
    prepare()
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)
    prs.core_properties.title = "信心投石器小遊戲"
    prs.core_properties.author = "主日學教材"
    prs.core_properties.subject = "達味與哥肋雅：信心投石器離線小遊戲"
    prs.core_properties.comments = "怪獸外形參考老師的課堂簡報第 10 張，由程式重新繪製。"

    build_teacher_slide(prs)
    # Two identical game slides. Reset jumps to the other slide so the next child
    # always gets a fresh animation state, even if same-slide reload is ignored.
    # Placeholders: we add slide A, then B, then point A's reset to B.
    # python-pptx needs the target slide to exist, so add both first with temporary targets.
    # We'll add A targeting itself after both exist by rebuilding click actions.
    slide_a_index = len(prs.slides)
    # Temporary: add A with no reset target yet.
    # Easier path: add both slides, then assign hyperlinks.
    build_game_slide(prs, prs.slides[0])  # temporary target, replaced below
    build_game_slide(prs, prs.slides[0])

    game_a = prs.slides[1]
    game_b = prs.slides[2]
    for shape in game_a.shapes:
        if shape.name in ("reset", "reset_text"):
            shape.click_action.target_slide = game_b
    for shape in game_b.shapes:
        if shape.name in ("reset", "reset_text"):
            shape.click_action.target_slide = game_a

    # Also allow leaving the teacher slide with keyboard; keep advClick off everywhere.
    prs.save(OUT_PPTX)
    return OUT_PPTX


def validate_pptx(path: Path) -> list[str]:
    errors: list[str] = []
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        if "[Content_Types].xml" not in names:
            errors.append("missing [Content_Types].xml")
        slide_files = sorted(n for n in names if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
        if len(slide_files) != 3:
            errors.append(f"expected 3 slides, found {slide_files}")
        for slide_name in slide_files:
            xml = zf.read(slide_name)
            root = etree.fromstring(xml)
            ids = [int(el.get("id")) for el in root.xpath(".//p:cNvPr", namespaces=NSMAP) if el.get("id")]
            if len(ids) != len(set(ids)):
                errors.append(f"{slide_name}: duplicate shape ids {ids}")
            timing = root.find("p:timing", NSMAP)
            if slide_name.endswith("slide1.xml"):
                continue
            if timing is None:
                errors.append(f"{slide_name}: missing timing")
                continue
            ctn_ids = [int(el.get("id")) for el in timing.xpath(".//p:cTn", namespaces=NSMAP) if el.get("id")]
            if len(ctn_ids) != len(set(ctn_ids)):
                errors.append(f"{slide_name}: duplicate timing ids")
            spids = set(ids)
            for tgt in timing.xpath(".//p:spTgt", namespaces=NSMAP):
                spid = int(tgt.get("spid"))
                if spid not in spids:
                    errors.append(f"{slide_name}: timing targets missing spid {spid}")
            transition = root.find("p:transition", NSMAP)
            if transition is None or transition.get("advClick") != "0":
                errors.append(f"{slide_name}: advance-on-click is not disabled")
            interactive = timing.xpath('.//p:cTn[@nodeType="interactiveSeq"]', namespaces=NSMAP)
            if len(interactive) != 12:
                errors.append(f"{slide_name}: expected 12 trigger sequences, found {len(interactive)}")
            if b"vbaProject" in xml:
                errors.append(f"{slide_name}: unexpected macro reference")
            # No external hyperlinks.
        rels = [n for n in names if n.startswith("ppt/slides/_rels/")]
        jump_targets = {}
        for rel in rels:
            rel_root = etree.fromstring(zf.read(rel))
            for rel_el in rel_root:
                target = rel_el.get("Target", "")
                mode = rel_el.get("TargetMode", "")
                if mode == "External" or target.startswith("http"):
                    errors.append(f"{rel}: external link {target}")
                if rel_el.get("Type", "").endswith("/slide"):
                    jump_targets[rel] = target
        if jump_targets.get("ppt/slides/_rels/slide2.xml.rels") != "slide3.xml":
            errors.append("slide 2 reset does not jump to slide 3")
        if jump_targets.get("ppt/slides/_rels/slide3.xml.rels") != "slide2.xml":
            errors.append("slide 3 reset does not jump to slide 2")
        # Ensure no vba
        if any("vbaProject" in n for n in names):
            errors.append("macros found")
        core = zf.read("docProps/core.xml").decode("utf-8")
        app = zf.read("docProps/app.xml").decode("utf-8")
        presentation = zf.read("ppt/presentation.xml").decode("utf-8")
        if "達味與哥肋雅" not in core or "大衛" in core or "歌利亞" in core:
            errors.append("core.xml subject is not the Sigao title")
        if "Jessie" in core:
            errors.append("core.xml still names a person")
        if "2013-" in core:
            errors.append("core.xml still has the 2013 template date")
        if "4:3" in app or "screen4x3" in presentation:
            errors.append("presentation still marked as 4:3")
        if "screen16x9" not in presentation:
            errors.append("presentation is not marked 16:9")
        for slide_name in slide_files:
            xml_text = zf.read(slide_name).decode("utf-8")
            for banned in ("大衛", "歌利亞", "歌利亚", "TAP HERE", "David", "Goliath"):
                if banned in xml_text:
                    errors.append(f"{slide_name}: user-visible text still has {banned}")
        # After the first hit, the next pads must appear immediately so a fast
        # second click still reaches the celebration path.
        slide2 = zf.read("ppt/slides/slide2.xml").decode("utf-8")
        if 'delay="1080"' in slide2:
            errors.append("slide 2 still delays the next click pad by 1080 ms")
    return errors


def validate_web_zip(zip_path: Path) -> list[str]:
    errors: list[str] = []
    with zipfile.ZipFile(zip_path) as zf:
        names = zf.namelist()
        if "信心投石器_網頁離線版/README.md" not in names:
            errors.append("web zip is missing README.md")
        if "信心投石器_網頁離線版/index.html" not in names:
            errors.append("web zip is missing index.html")
        html = zf.read("信心投石器_網頁離線版/index.html").decode("utf-8")
        for banned in ("大衛", "歌利亞", "歌利亚", "TAP HERE", "David", "Goliath"):
            if banned in html:
                errors.append(f"web index still has {banned}")
    return errors


def render_preview_png(path: Path, state: str = "start", defeated: tuple[str, ...] = ()) -> None:
    """Compose the intended slideshow look. LibreOffice ignores animation hiding.

    state: start, mid, or end. Mid hides the monsters named in defeated.
    """
    from PIL import Image, ImageDraw, ImageFont

    canvas = Image.open(ASSET_DIR / "background.png").convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    title_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 42, index=0)
    body_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22, index=0)
    sign_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 36, index=0)
    celeb_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 40, index=0)
    reset_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 26, index=0)

    def center_text(text, box, font, fill):
        x, y, w, h = box
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((x + (w - tw) / 2, y + (h - th) / 2 - bbox[1]), text, font=font, fill=fill)

    center_text("動動手指：信心投石器！", (180, 36, 984, 84), title_font, (139, 46, 18, 255))
    center_text(
        "小朋友，伸出手指，用力點擊畫面上的大怪獸，大聲喊：靠著天主，我不怕！",
        (220, 154, 904, 54),
        body_font,
        (255, 255, 255, 255),
    )
    sling = Image.open(ASSET_DIR / "slingshot.png").convert("RGBA").resize((250, 196))
    canvas.alpha_composite(sling, (590, 548))

    if state != "end":
        labels = {"lazy": "懶惰", "selfish": "自私", "fear": "害怕"}
        hidden = set(defeated)
        for name, (x0, y0, x1, y1) in MONSTER_BOXES.items():
            if name in hidden:
                continue
            monster = Image.open(ASSET_DIR / f"monster_{name}.png").convert("RGBA")
            canvas.alpha_composite(monster, (x0, y0))
            px0, py0, px1, py1 = SIGN_PANELS[name]
            center_text(labels[name], (x0 + px0, y0 + py0, px1 - px0, py1 - py0), sign_font, (43, 26, 12, 255))
    else:
        draw.rounded_rectangle((250, 300, 1094, 410), radius=18, fill=(184, 58, 42, 255), outline=(242, 193, 74, 255), width=4)
        center_text("「靠著天主，我不怕！」", (250, 312, 844, 86), celeb_font, (255, 243, 196, 255))
        star = Image.open(ASSET_DIR / "star.png").convert("RGBA").resize((72, 72))
        spark = Image.open(ASSET_DIR / "sparkle.png").convert("RGBA").resize((48, 48))
        for sx, sy in ((180, 250), (1080, 250), (220, 430), (1060, 430)):
            canvas.alpha_composite(star, (sx, sy))
        for sx, sy in ((320, 280), (980, 280), (360, 430), (940, 430)):
            canvas.alpha_composite(spark, (sx, sy))

    draw.rounded_rectangle((36, 668, 266, 732), radius=12, fill=(47, 107, 58, 255), outline=(255, 243, 196, 255), width=3)
    center_text("再玩一次", (36, 674, 230, 52), reset_font, (255, 255, 255, 255))
    canvas.convert("RGB").save(path)


def sanitize_pptx(path: Path) -> None:
    """Replace python-pptx template leftovers: 4:3 markers and the 2013 date."""
    from datetime import datetime, timezone
    from io import BytesIO

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    buf = BytesIO()
    with zipfile.ZipFile(path, "r") as src, zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "docProps/app.xml":
                text = data.decode("utf-8")
                text = text.replace("On-screen Show (4:3)", "On-screen Show (16:9)")
                text = text.replace("<Slides>0</Slides>", "<Slides>3</Slides>")
                data = text.encode("utf-8")
            elif item.filename == "docProps/core.xml":
                text = data.decode("utf-8")
                text = text.replace("2013-01-27T09:14:16Z", now).replace("2013-01-27T09:15:58Z", now)
                text = text.replace("<cp:lastModifiedBy>Steve Canny</cp:lastModifiedBy>", "<cp:lastModifiedBy>主日學教材</cp:lastModifiedBy>")
                text = text.replace("<dc:description>generated using python-pptx</dc:description>", "<dc:description>達味與哥肋雅：信心投石器離線小遊戲</dc:description>")
                if "Jessie" in text:
                    text = text.replace("Jessie", "老師")
                data = text.encode("utf-8")
            elif item.filename == "ppt/presentation.xml":
                text = data.decode("utf-8")
                text = text.replace('type="screen4x3"', 'type="screen16x9"')
                data = text.encode("utf-8")
            dst.writestr(item, data)
    path.write_bytes(buf.getvalue())


def write_web_zip() -> Path:
    zip_path = ROOT / "信心投石器_網頁離線版.zip"
    web = ROOT / "web-offline"
    folder = "信心投石器_網頁離線版"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(ROOT / "README.md", f"{folder}/README.md")
        zf.write(web / "index.html", f"{folder}/index.html")
        for asset in sorted((web / "assets").glob("*")):
            if asset.is_file():
                zf.write(asset, f"{folder}/assets/{asset.name}")
    return zip_path


def main() -> None:
    path = build_presentation()
    sanitize_pptx(path)
    errors = validate_pptx(path)
    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(" -", err)
        raise SystemExit(1)
    preview_dir = ROOT / "previews"
    preview_dir.mkdir(exist_ok=True)
    render_preview_png(preview_dir / "start_state.png", state="start")
    render_preview_png(preview_dir / "mid_state.png", state="mid", defeated=("lazy",))
    render_preview_png(preview_dir / "end_state.png", state="end")
    web_assets = ROOT / "web-offline" / "assets"
    web_assets.mkdir(parents=True, exist_ok=True)
    for name in (
        "background.png",
        "monster_lazy.png",
        "monster_selfish.png",
        "monster_fear.png",
        "slingshot.png",
        "stone.png",
        "burst_pow.png",
        "star.png",
        "sparkle.png",
    ):
        shutil.copy2(ASSET_DIR / name, web_assets / name)
    zip_path = write_web_zip()
    zip_errors = validate_web_zip(zip_path)
    if zip_errors:
        print("VALIDATION FAILED")
        for err in zip_errors:
            print(" -", err)
        raise SystemExit(1)
    print(f"Wrote {path}")
    print(f"Wrote {zip_path}")
    print("Validation passed")


if __name__ == "__main__":
    main()
