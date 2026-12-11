"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Điền 2 hằng số theo KẾT QUẢ convention_probe.json (đừng đoán!), rồi hoàn thiện to_standard_box.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Kết quả thăm dò trên Qwen3-VL-4B (xem convention_probe.json -> inferred_scale / inferred_order)
INFERRED_SCALE = "norm1000"  # "norm1000" | "relative01" | "absolute_pixels"
INFERRED_ORDER = "xyxy"  # "xyxy" | "yxyx"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    a, b, c, d = (float(v) for v in raw_box)
    if INFERRED_ORDER == "yxyx":
        a, b, c, d = b, a, d, c  # -> x1, y1, x2, y2
    if INFERRED_SCALE == "relative01":
        a, b, c, d = (v * 1000 for v in (a, b, c, d))
    elif INFERRED_SCALE == "absolute_pixels":
        a, c = a / img_w * 1000, c / img_w * 1000
        b, d = b / img_h * 1000, d / img_h * 1000
    x1, x2 = sorted((a, c))
    y1, y2 = sorted((b, d))
    clip = lambda v: max(0.0, min(1000.0, v))  # noqa: E731
    return [clip(x1), clip(y1), clip(x2), clip(y2)]
