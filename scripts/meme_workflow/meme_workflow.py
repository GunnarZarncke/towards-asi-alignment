#!/usr/bin/env python3
"""Minimal meme workflow: find template, detect text boxes, render captions.

Steps:
  1. Match a natural-language description to an imgflip blank template and download it.
  2. Infer caption rectangles from template layout (imgflip metadata + heuristics).
  3. Draw wrapped text into those rectangles.

Usage:
  python3 scripts/meme_workflow/meme_workflow.py
  python3 scripts/meme_workflow/meme_workflow.py --job huang-release-rule

Local templates: set ``template_file`` under ``templates/``, optional ``title``, and six ``texts`` overlaid on photos (under-panel who-captions unchanged; see already-clean). ``layout``: ``game-show-bubbles`` — two ``texts`` (question, answer) on ``quiz-game-show.jpg`` (quiz hub OG). ``layout``: ``distracted-boyfriend`` — three ``texts`` (boyfriend, the one he turns toward, the one he leaves) on a local photo. ``layout``: ``expectation-reality`` — two ``texts`` on the left white panels of ``expectation-reality.jpg``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
TEMPLATES_DIR = ROOT / "templates"
OUTPUT_DIR = ROOT / "output"
JOBS_PATH = ROOT / "memes.json"
IMGFLIP_MEMES_URL = "https://api.imgflip.com/get_memes"

# Extra keywords for fuzzy template search (description token -> template name tokens).
SEARCH_ALIASES: dict[str, tuple[str, ...]] = {
    "anakin": ("anakin", "padme", "panel"),
    "padme": ("anakin", "padme", "panel"),
    "star": ("anakin", "padme"),
    "wars": ("anakin", "padme"),
    "right": ("anakin", "padme"),
    "midwit": ("bell", "curve"),
    "iq": ("bell", "curve"),
    "bell": ("bell", "curve"),
    "curve": ("bell", "curve"),
    "commons": ("bell", "curve"),
    "fine": ("this", "is", "fine"),
    "burning": ("this", "is", "fine"),
    "dog": ("this", "is", "fine"),
    "office": ("this", "is", "fine"),
    "pigeon": ("pigeon",),
    "butterfly": ("pigeon",),
    "anime": ("pigeon",),
    "ruler": ("pigeon",),
    "stop": ("pigeon",),
    "distracted": ("distracted", "boyfriend"),
    "boyfriend": ("distracted", "boyfriend"),
    "monkey": ("monkey", "puppet"),
    "puppet": ("monkey", "puppet"),
}


@dataclass(frozen=True)
class MemeTemplate:
    template_id: str
    name: str
    url: str
    width: int
    height: int
    box_count: int


@dataclass(frozen=True)
class TextBox:
    x: int
    y: int
    w: int
    h: int


# Fallback if the imgflip catalog request is blocked offline.
LOCAL_CATALOG: tuple[MemeTemplate, ...] = (
    MemeTemplate("322841258", "Anakin Padme 4 Panel", "https://i.imgflip.com/5c7lwq.png", 768, 768, 3),
    MemeTemplate("533936279", "Bell Curve", "https://i.imgflip.com/8tw3vb.png", 675, 499, 3),
    MemeTemplate("55311130", "This Is Fine", "https://i.imgflip.com/wxica.jpg", 580, 282, 2),
    MemeTemplate("100777631", "Is This A Pigeon", "https://i.imgflip.com/1o00in.jpg", 1587, 1425, 3),
    MemeTemplate("112126428", "Distracted Boyfriend", "https://i.imgflip.com/1ur9b0.jpg", 1200, 800, 3),
    MemeTemplate("148909805", "Monkey Puppet", "https://i.imgflip.com/2gnnjh.jpg", 923, 768, 2),
)


def _urlopen(url: str, timeout: int = 30) -> object:
    req = urllib.request.Request(url, headers={"User-Agent": "towards-asi-alignment-meme-workflow/1.0"})
    return urllib.request.urlopen(req, timeout=timeout)


def fetch_imgflip_catalog() -> list[MemeTemplate]:
    with _urlopen(IMGFLIP_MEMES_URL) as resp:
        payload = json.load(resp)
    return [
        MemeTemplate(
            template_id=str(item["id"]),
            name=item["name"],
            url=item["url"],
            width=int(item["width"]),
            height=int(item["height"]),
            box_count=int(item["box_count"]),
        )
        for item in payload["data"]["memes"]
    ]


def tokenize(text: str) -> set[str]:
    return {t for t in re.split(r"[^a-z0-9]+", text.lower()) if t}


def score_template(description: str, template: MemeTemplate) -> int:
    desc_tokens = tokenize(description)
    name_tokens = tokenize(template.name)
    score = len(desc_tokens & name_tokens) * 3
    for token in desc_tokens:
        for alias in SEARCH_ALIASES.get(token, ()):
            if alias in name_tokens:
                score += 2
    return score


def find_template(description: str, catalog: list[MemeTemplate]) -> MemeTemplate:
    ranked = sorted(catalog, key=lambda t: score_template(description, t), reverse=True)
    if not ranked or score_template(description, ranked[0]) == 0:
        raise RuntimeError(f"No imgflip template matched description: {description!r}")
    return ranked[0]


def download_template(template: MemeTemplate, force: bool = False) -> Path:
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(urllib.parse.urlparse(template.url).path).suffix or ".jpg"
    path = TEMPLATES_DIR / f"{template.template_id}{suffix}"
    if path.exists() and not force:
        return path
    print(f"  [1/3] download {template.name} -> {path.name}")
    with _urlopen(template.url, timeout=60) as resp:
        path.write_bytes(resp.read())
    return path


def _norm_boxes(width: int, height: int, rel_boxes: list[tuple[float, float, float, float]]) -> list[TextBox]:
    out: list[TextBox] = []
    for rx, ry, rw, rh in rel_boxes:
        out.append(
            TextBox(
                x=int(rx * width),
                y=int(ry * height),
                w=max(1, int(rw * width)),
                h=max(1, int(rh * height)),
            )
        )
    return out


def layout_boxes(template: MemeTemplate, text_count: int) -> list[tuple[float, float, float, float]]:
    name = template.name.lower()

    if "anakin padme" in name and text_count == 4:
        # 2x2 panels; captions sit in the upper band of each quadrant (panel 3 stays blank).
        return [
            (0.03, 0.02, 0.44, 0.16),
            (0.53, 0.02, 0.44, 0.16),
            (0.03, 0.52, 0.44, 0.16),
            (0.53, 0.52, 0.44, 0.16),
        ]

    if "bell curve" in name and text_count == 3:
        return [
            (0.04, 0.58, 0.24, 0.34),
            (0.34, 0.62, 0.32, 0.30),
            (0.72, 0.58, 0.24, 0.34),
        ]

    if "this is fine" in name and text_count == 1:
        return [(0.10, 0.62, 0.80, 0.30)]

    if "pigeon" in name and text_count == 2:
        return [
            (0.58, 0.10, 0.34, 0.14),  # butterfly label
            (0.12, 0.93, 0.76, 0.06),  # subtitle bar (covers template caption)
        ]

    if "monkey puppet" in name and text_count == 1:
        # White header above the look-away. One line: the prompt. No reply caption.
        return [(0.04, 0.02, 0.92, 0.30)]

    if "distracted boyfriend" in name and text_count == 3:
        # texts: boyfriend (center), the one he turns toward (red, left), the one he leaves (right).
        return [
            (0.34, 0.02, 0.28, 0.16),
            (0.02, 0.02, 0.30, 0.18),
            (0.68, 0.02, 0.30, 0.18),
        ]

    # Generic fallback: stack equal horizontal bands using imgflip box_count.
    bands = max(text_count, template.box_count, 1)
    step = 1.0 / bands
    return [(0.05, i * step + 0.02, 0.90, step - 0.04) for i in range(text_count)]


def prepare_template_image(image: Image.Image, template: MemeTemplate) -> Image.Image:
    name = template.name.lower()
    if "this is fine" in name:
        # imgflip ships a two-panel strip; keep the left panel only.
        w, h = image.size
        return image.crop((0, 0, w // 2, h))
    if "pigeon" in name:
        out = image.copy()
        draw = ImageDraw.Draw(out)
        w, h = out.size
        draw.rectangle((0, int(h * 0.905), w, h), fill="black")
        return out
    return image


def overlay_pigeon_hardware_screwdriver(image: Image.Image) -> Image.Image:
    """Replace the butterfly with a desktop tower + screwdriver (field-news already-clean)."""
    out = image.copy()
    draw = ImageDraw.Draw(out)
    w, h = out.size
    # Roughly cover the butterfly / subject region (template is ~1587×1425).
    rx0, ry0 = int(w * 0.40), int(h * 0.12)
    rx1, ry1 = int(w * 0.92), int(h * 0.78)
    draw.rectangle((rx0, ry0, rx1, ry1), fill=(235, 242, 250))

    pc_w = int((rx1 - rx0) * 0.38)
    pc_h = int((ry1 - ry0) * 0.72)
    pc_x = rx0 + int((rx1 - rx0) * 0.08)
    pc_y = ry1 - pc_h - int((ry1 - ry0) * 0.06)
    # Tower
    draw.rectangle((pc_x, pc_y, pc_x + pc_w, pc_y + pc_h), fill=(45, 55, 68), outline=(20, 25, 32), width=4)
    # Front panel / mesh
    mesh_x = pc_x + int(pc_w * 0.12)
    mesh_y = pc_y + int(pc_h * 0.55)
    mesh_w = int(pc_w * 0.76)
    mesh_h = int(pc_h * 0.32)
    for row in range(4):
        y = mesh_y + row * (mesh_h // 4)
        draw.line((mesh_x, y, mesh_x + mesh_w, y), fill=(90, 100, 115), width=2)
    for col in range(6):
        x = mesh_x + col * (mesh_w // 6)
        draw.line((x, mesh_y, x, mesh_y + mesh_h), fill=(90, 100, 115), width=2)
    # Power LED + USB
    draw.rectangle((pc_x + int(pc_w * 0.72), pc_y + int(pc_h * 0.12), pc_x + int(pc_w * 0.78), pc_y + int(pc_h * 0.16)), fill=(56, 189, 248))
    draw.rectangle((pc_x + int(pc_w * 0.55), pc_y + int(pc_h * 0.08), pc_x + int(pc_w * 0.68), pc_y + int(pc_h * 0.11)), fill=(30, 35, 42))
    # Stand feet
    foot_y = pc_y + pc_h
    draw.rectangle((pc_x + int(pc_w * 0.15), foot_y, pc_x + int(pc_w * 0.35), foot_y + int(pc_h * 0.04)), fill=(30, 35, 42))
    draw.rectangle((pc_x + int(pc_w * 0.65), foot_y, pc_x + int(pc_w * 0.85), foot_y + int(pc_h * 0.04)), fill=(30, 35, 42))

    # Screwdriver (handle + shaft + tip)
    sd_cx = pc_x + pc_w + int((rx1 - pc_x - pc_w) * 0.35)
    sd_cy = pc_y + int(pc_h * 0.45)
    handle_len = int(pc_h * 0.22)
    shaft_len = int(pc_h * 0.38)
    handle_w = int(pc_w * 0.14)
    draw.rounded_rectangle(
        (sd_cx - handle_w // 2, sd_cy - handle_len // 2, sd_cx + handle_w // 2, sd_cy + handle_len // 2),
        radius=handle_w // 3,
        fill=(234, 88, 12),
        outline=(120, 45, 8),
        width=3,
    )
    tip_x = sd_cx + handle_w // 2 + shaft_len
    draw.rectangle((sd_cx + handle_w // 2, sd_cy - 6, tip_x, sd_cy + 6), fill=(180, 185, 192), outline=(80, 85, 92), width=2)
    draw.polygon(
        [(tip_x, sd_cy), (tip_x + int(pc_w * 0.08), sd_cy - 10), (tip_x + int(pc_w * 0.08), sd_cy + 10)],
        fill=(180, 185, 192),
        outline=(80, 85, 92),
    )

    label = "hardware"
    font = load_font(max(28, int(w * 0.028)))
    tw = draw.textlength(label, font=font)
    tx = pc_x + (pc_w - tw) // 2
    ty = pc_y + pc_h + int(pc_h * 0.06)
    draw.text((tx, ty), label, font=font, fill="black", stroke_width=3, stroke_fill="white")
    return out


def detect_text_regions(image: Image.Image, template: MemeTemplate, texts: list[str]) -> list[TextBox]:
    """Infer caption rectangles from template identity and image size."""
    rel = layout_boxes(template, len(texts))
    boxes = _norm_boxes(image.width, image.height, rel)
    print(f"  [2/3] detected {len(boxes)} text region(s) for {template.name} ({image.width}x{image.height})")
    for i, box in enumerate(boxes, start=1):
        print(f"        box {i}: x={box.x} y={box.y} w={box.w} h={box.h}")
    return boxes


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Impact.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/Library/Fonts/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def wrap_text(text: str, font: ImageFont.ImageFont, max_width: int, draw: ImageDraw.ImageDraw) -> list[str]:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            continue
        current = words[0]
        for word in words[1:]:
            trial = f"{current} {word}"
            if draw.textlength(trial, font=font) <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def fit_font(
    text: str,
    box: TextBox,
    draw: ImageDraw.ImageDraw,
    max_size: int = 48,
    min_size: int = 12,
) -> tuple[ImageFont.ImageFont, list[str]]:
    honor_breaks = "\n" in text
    hard_count = sum(1 for part in text.split("\n") if part.strip())
    for size in range(max_size, min_size - 1, -2):
        font = load_font(size)
        lines = wrap_text(text, font, box.w - 8, draw)
        if not lines:
            return font, []
        if honor_breaks and len(lines) > hard_count and size != min_size:
            continue
        line_heights = [font.getbbox(line)[3] - font.getbbox(line)[1] for line in lines]
        total_h = sum(line_heights) + max(0, len(lines) - 1) * 2
        max_line_w = max(draw.textlength(line, font=font) for line in lines)
        if total_h <= box.h - 6 and max_line_w <= box.w - 8:
            return font, lines
    font = load_font(min_size)
    return font, wrap_text(text, font, box.w - 8, draw)


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    box: TextBox,
    text: str,
    fill: str = "white",
    stroke_fill: str = "black",
    stroke_width: int = 2,
    max_size: int = 48,
) -> None:
    if not text.strip():
        return
    font, lines = fit_font(text, box, draw, max_size=max_size)
    if not lines:
        return
    line_heights = [font.getbbox(line)[3] - font.getbbox(line)[1] for line in lines]
    total_h = sum(line_heights) + max(0, len(lines) - 1) * 2
    y = box.y + max(0, (box.h - total_h) // 2)
    for line, lh in zip(lines, line_heights):
        line_w = draw.textlength(line, font=font)
        x = box.x + max(0, (box.w - line_w) // 2)
        draw.text((x, y), line, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)
        y += lh + 2


def paste_text(
    image: Image.Image,
    boxes: list[TextBox],
    texts: list[str],
    fill: str = "white",
    stroke_fill: str = "black",
    stroke_width: int = 2,
    max_size: int = 48,
) -> Image.Image:
    out = image.copy()
    draw = ImageDraw.Draw(out)
    print(f"  [3/3] pasting {len(texts)} caption(s)")
    for box, text in zip(boxes, texts):
        draw_centered_text(
            draw,
            box,
            text,
            fill=fill,
            stroke_fill=stroke_fill,
            stroke_width=stroke_width,
            max_size=max_size,
        )
    return out


# Title bar + on-image overlays (675×607 uthinkido grid). Under-panel “what my …” captions stay.
COMPUTER_REPAIR_TITLE_REL = (0.0, 0.0, 1.0, 0.078)
COMPUTER_REPAIR_IMAGE_OVERLAY_RELS: tuple[tuple[float, float, float, float], ...] = (
    (0.008, 0.355, 0.318, 0.095),
    (0.341, 0.355, 0.318, 0.095),
    (0.674, 0.355, 0.318, 0.095),
    (0.008, 0.748, 0.318, 0.095),
    (0.341, 0.748, 0.318, 0.095),
    (0.674, 0.748, 0.318, 0.095),
)


def prepare_computer_repair_template(image: Image.Image) -> Image.Image:
    """Cover baked-in title only; keep under-panel who-captions."""
    out = image.copy()
    draw = ImageDraw.Draw(out)
    w, h = out.size
    rx, ry, rw, rh = COMPUTER_REPAIR_TITLE_REL
    draw.rectangle(
        (int(rx * w), int(ry * h), int((rx + rw) * w), int((ry + rh) * h)),
        fill="black",
    )
    return out


def computer_repair_layout(width: int, height: int) -> tuple[TextBox, list[TextBox]]:
    title_boxes = _norm_boxes(width, height, [COMPUTER_REPAIR_TITLE_REL])
    overlay_boxes = _norm_boxes(width, height, list(COMPUTER_REPAIR_IMAGE_OVERLAY_RELS))
    return title_boxes[0], overlay_boxes


def draw_image_overlay_label(draw: ImageDraw.ImageDraw, box: TextBox, text: str) -> None:
    """Legible banner on photo panels."""
    if not text.strip():
        return
    pad = 3
    draw.rectangle(
        (box.x + pad, box.y + pad, box.x + box.w - pad, box.y + box.h - pad),
        fill=(0, 0, 0),
    )
    draw_centered_text(draw, box, text, fill="white", stroke_fill="black", stroke_width=1, max_size=17)


# Game-show meme (quiz OG): host bubble left, contestant bubble right.
GAME_SHOW_BUBBLE_RELS: tuple[tuple[float, float, float, float], ...] = (
    (0.08, 0.07, 0.38, 0.22),
    (0.54, 0.07, 0.38, 0.22),
)

# Expectation / reality two-panel meme (text on left, face on right).
EXPECTATION_REALITY_PANEL_RELS: tuple[tuple[float, float, float, float], ...] = (
    (0.03, 0.04, 0.46, 0.44),
    (0.03, 0.52, 0.46, 0.44),
)


def prepare_expectation_reality_template(image: Image.Image) -> Image.Image:
    """Cover baked-in Expectation / Reality labels on the left panels."""
    out = image.copy()
    draw = ImageDraw.Draw(out)
    w, h = out.size
    for rx, ry, rw, rh in EXPECTATION_REALITY_PANEL_RELS:
        draw.rectangle(
            (int(rx * w), int(ry * h), int((rx + rw) * w), int((ry + rh) * h)),
            fill=(255, 255, 255),
        )
    return out


def run_expectation_reality_job(job: dict) -> Path:
    job_id = job["id"]
    template_name = job["template_file"]
    path = TEMPLATES_DIR / template_name
    if not path.is_file():
        raise FileNotFoundError(f"Local template not found: {path}")
    texts: list[str] = job["texts"]
    if len(texts) != 2:
        raise ValueError(f"expectation-reality job {job_id} needs exactly 2 texts (expectation, reality)")
    print(f"\n=== {job_id} (expectation vs reality: {template_name}) ===")
    with Image.open(path) as image:
        image = prepare_expectation_reality_template(image.convert("RGB"))
        boxes = _norm_boxes(image.width, image.height, list(EXPECTATION_REALITY_PANEL_RELS))
        print(f"  [2/3] detected {len(boxes)} caption panel(s) ({image.width}x{image.height})")
        for i, box in enumerate(boxes, start=1):
            print(f"        box {i}: x={box.x} y={box.y} w={box.w} h={box.h}")
        result = paste_text(
            image,
            boxes,
            texts,
            fill="black",
            stroke_fill="white",
            stroke_width=0,
            max_size=16,
        )
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{job_id}.jpg"
        result.save(out_path, "JPEG", quality=92)
        print(f"  wrote {out_path}")
        return out_path


def run_game_show_job(job: dict) -> Path:
    job_id = job["id"]
    template_name = job["template_file"]
    path = TEMPLATES_DIR / template_name
    if not path.is_file():
        raise FileNotFoundError(f"Local template not found: {path}")
    texts: list[str] = job["texts"]
    if len(texts) != 2:
        raise ValueError(f"game-show-bubbles job {job_id} needs exactly 2 texts (question, answer)")
    print(f"\n=== {job_id} (game show: {template_name}) ===")
    with Image.open(path) as image:
        image = image.convert("RGB")
        boxes = _norm_boxes(image.width, image.height, list(GAME_SHOW_BUBBLE_RELS))
        print(f"  [2/3] detected {len(boxes)} speech bubble(s) ({image.width}x{image.height})")
        for i, box in enumerate(boxes, start=1):
            print(f"        box {i}: x={box.x} y={box.y} w={box.w} h={box.h}")
        result = paste_text(
            image,
            boxes,
            texts,
            fill="black",
            stroke_fill="white",
            stroke_width=1,
            max_size=22,
        )
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{job_id}.jpg"
        result.save(out_path, "JPEG", quality=92)
        print(f"  wrote {out_path}")
        return out_path


def run_local_distracted_boyfriend_job(job: dict) -> Path:
    job_id = job["id"]
    template_name = job["template_file"]
    path = TEMPLATES_DIR / template_name
    if not path.is_file():
        raise FileNotFoundError(f"Local template not found: {path}")
    texts: list[str] = job["texts"]
    if len(texts) != 3:
        raise ValueError(
            f"distracted-boyfriend job {job_id} needs exactly 3 texts "
            "(boyfriend, the one he turns toward, the one he leaves)"
        )
    print(f"\n=== {job_id} (local distracted boyfriend: {template_name}) ===")
    template = MemeTemplate("local", "Distracted Boyfriend", "", 0, 0, 3)
    with Image.open(path) as image:
        image = image.convert("RGB")
        boxes = detect_text_regions(image, template, texts)
        result = paste_text(image, boxes, texts)
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{job_id}.jpg"
        result.save(out_path, "JPEG", quality=92)
        print(f"  wrote {out_path}")
        return out_path


def run_local_file_job(job: dict) -> Path:
    job_id = job["id"]
    template_name = job["template_file"]
    path = TEMPLATES_DIR / template_name
    if not path.is_file():
        raise FileNotFoundError(f"Local template not found: {path}")
    title = job.get("title", "")
    texts: list[str] = job["texts"]
    print(f"\n=== {job_id} (local: {template_name}) ===")
    with Image.open(path) as image:
        image = prepare_computer_repair_template(image.convert("RGB"))
        title_box, overlay_boxes = computer_repair_layout(image.width, image.height)
        out = image.copy()
        draw = ImageDraw.Draw(out)
        if title.strip():
            draw_centered_text(draw, title_box, title, max_size=34)
        print(f"  [3/3] pasting {len(texts)} on-image label(s)")
        for box, text in zip(overlay_boxes, texts):
            draw_image_overlay_label(draw, box, text)
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{job_id}.jpg"
        out.save(out_path, "JPEG", quality=92)
        print(f"  wrote {out_path}")
        return out_path


def run_job(job: dict, catalog: list[MemeTemplate], force_download: bool = False) -> Path:
    job_id = job["id"]
    description = job["template_description"]
    texts = job["texts"]
    print(f"\n=== {job_id} ===")
    template = find_template(description, catalog)
    print(f"  matched template: {template.name} ({template.url})")
    path = download_template(template, force=force_download)
    with Image.open(path) as image:
        image = prepare_template_image(image.convert("RGB"), template)
        overlay = job.get("overlay")
        if overlay == "pigeon-hardware-screwdriver":
            image = overlay_pigeon_hardware_screwdriver(image)
        boxes = detect_text_regions(image, template, texts)
        if "monkey puppet" in template.name.lower():
            result = paste_text(image, boxes, texts, fill="black", stroke_width=0, max_size=64)
        else:
            result = paste_text(image, boxes, texts)
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{job_id}.jpg"
        result.save(out_path, "JPEG", quality=92)
        print(f"  wrote {out_path}")
        return out_path


def nest_panel(job_id: str) -> Path:
    """Paste a half-size copy of a rendered meme into its bottom-right panel."""
    src = OUTPUT_DIR / f"{job_id}.jpg"
    image = Image.open(src).convert("RGB")
    w, h = image.size
    inset = image.resize((w // 2, h // 2), Image.Resampling.LANCZOS)
    image.paste(inset, (w // 2, h // 2))
    image.save(src, "JPEG", quality=92)
    print(f"  nested {src}")
    return src


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", help="Run a single job id from memes.json")
    parser.add_argument("--nest", help="Paste a half-size copy of this job's output into its bottom-right panel")
    parser.add_argument("--force-download", action="store_true", help="Re-download templates")
    args = parser.parse_args()

    if args.nest:
        nest_panel(args.nest)
        return 0

    jobs = json.loads(JOBS_PATH.read_text(encoding="utf-8"))
    if args.job:
        jobs = [j for j in jobs if j["id"] == args.job]
        if not jobs:
            print(f"Unknown job id: {args.job}", file=sys.stderr)
            return 1

    try:
        catalog = fetch_imgflip_catalog()
    except urllib.error.URLError as exc:
        print(f"imgflip catalog unavailable ({exc}); using local fallback catalog", file=sys.stderr)
        catalog = list(LOCAL_CATALOG)

    outputs: list[Path] = []
    for job in jobs:
        if job.get("layout") == "game-show-bubbles":
            outputs.append(run_game_show_job(job))
        elif job.get("layout") == "expectation-reality":
            outputs.append(run_expectation_reality_job(job))
        elif job.get("layout") == "distracted-boyfriend":
            outputs.append(run_local_distracted_boyfriend_job(job))
        elif job.get("template_file"):
            outputs.append(run_local_file_job(job))
        else:
            outputs.append(run_job(job, catalog, force_download=args.force_download))

    print(f"\nDone. {len(outputs)} meme(s) in {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
