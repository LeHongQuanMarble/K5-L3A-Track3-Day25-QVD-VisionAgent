"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    px = [x1 * img_w / 1000, y1 * img_h / 1000, x2 * img_w / 1000, y2 * img_h / 1000]
    return [int(round(min(max(v, 0), lim))) for v, lim in zip(px, (img_w, img_h, img_w, img_h))]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as im0:
        im = ImageOps.exif_transpose(im0).convert("RGB")
    w, h = im.size
    d = ImageDraw.Draw(im)
    lw = max(3, round(min(w, h) / 150))
    size = max(14, round(min(w, h) / 30))
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
    except OSError:
        font = ImageFont.load_default()
    for box, color, name in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        d.rectangle([x1, y1, x2, y2], outline=color, width=lw)
        tw = d.textlength(name, font=font)
        ty = y1 - size - 4 if y1 - size - 4 >= 0 else y1 + lw
        d.rectangle([x1, ty, x1 + tw + 8, ty + size + 4], fill=color)
        d.text((x1 + 4, ty + 1), name, fill=(255, 255, 255), font=font)
    if caption:
        tw = d.textlength(caption, font=font)
        d.rectangle([0, 0, tw + 12, size + 10], fill=(0, 0, 0))
        d.text((6, 4), caption, fill=(255, 255, 255), font=font)
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, format="PNG")
    return out
