#!/usr/bin/env python3
"""สร้างไอคอนกับการ์ดแชร์ของ Yiam จากรูปต้นฉบับรูปเดียว

    python3 brand/make-brand.py

โครงเดียวกับ subsii (forpommy/marathon-plan/brand) — ต่างแค่รูปแมวกับสีพื้น
ของ subsii สคริปต์หายไปตอนเปลี่ยนรูป เลยเก็บไฟล์นี้ไว้ใน repo ตั้งแต่แรก

ต้องมี Pillow: python3 -m pip install --user Pillow
"""

from PIL import Image, ImageFilter
from pathlib import Path

BRAND = Path(__file__).resolve().parent
ROOT = BRAND.parent
SRC = BRAND / "cat-source.jpg"

# กล่อง crop หน้าแมว บนรูปต้นฉบับ 896×1195 — วัดจาก grid overlay 30/08/2026
# เล็งให้เหลือที่เหนือหู ~40px (ไม่งั้นหูโดนตัดตอนย่อ) และลงมาถึงอกขาว
# ซึ่งเป็นส่วนที่ทำให้ไอคอนไม่จมดำ เหมือนที่ subsii ใช้ปลอกคอแดง
# ⚠️ เปลี่ยนรูปต้นฉบับเมื่อไหร่ต้องวัดใหม่ — รัน grid overlay ใน git log ของ commit นี้
FACE = (188, 330, 728, 870)

# เท่ากับ theme_color / background_color ใน manifest.json — ถ้าไม่ตรง splash จะเด้งสี
BG = (0x0E, 0x0F, 0x12)
FRAME = (0xF4, 0xF1, 0xEA)  # ขอบโปลารอยด์ สีครีม ไม่ใช่ขาวจัด


def main():
    src = Image.open(SRC).convert("RGB")
    face = src.crop(FACE)
    print(f"source {src.size} · face {face.size} @ {FACE}")

    # ── ไอคอนธรรมดา — เต็มกรอบ ไม่มีขอบ ──
    for size in (32, 180, 192, 512):
        face.resize((size, size), Image.LANCZOS).save(
            ROOT / f"icon-{size}.png", optimize=True
        )
        print(f"  icon-{size}.png")

    # ── maskable — Android ครอบวงกลม เนื้อหาต้องอยู่กลาง 78% ไม่งั้นหูโดนตัด ──
    inner = round(512 * 0.78)
    mask = Image.new("RGB", (512, 512), BG)
    off = (512 - inner) // 2
    mask.paste(face.resize((inner, inner), Image.LANCZOS), (off, off))
    mask.save(ROOT / "icon-512-maskable.png", optimize=True)
    print(f"  icon-512-maskable.png (เนื้อหา {inner}px = 78%)")

    # ── og.jpg 1200×630 — โปลารอยด์เอียงบนพื้นรูปเดิมเบลอ ไม่มีตัวอักษร ──
    # ตัวอักษรมาจาก og:title/og:description ของหน้าอยู่แล้ว เขียนซ้ำในรูป = อ่านไม่ได้
    # ด้วย screen reader และแปลไม่ได้ (บทเรียนเดียวกับ subsii 29/08)
    W, H = 1200, 630
    scale = max(W / src.width, H / src.height)
    bg = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
    bg = bg.crop(
        (
            (bg.width - W) // 2,
            (bg.height - H) // 2,
            (bg.width - W) // 2 + W,
            (bg.height - H) // 2 + H,
        )
    ).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.46)

    photo = 420
    m, mb = 26, 78  # ขอบบน/ซ้าย/ขวา · ขอบล่างหนากว่า = โปลารอยด์
    pol = Image.new("RGB", (photo + m * 2, photo + m + mb), FRAME)
    pol.paste(face.resize((photo, photo), Image.LANCZOS), (m, m))

    tilt = -4  # เอียงตามเข็ม
    pol_r = pol.convert("RGBA").rotate(tilt, Image.BICUBIC, expand=True)

    # เงา — ก้อนทึบรูปเดียวกัน เบลอแล้วเลื่อนลง
    sh = Image.new("RGBA", pol_r.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (0, 0), pol_r.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))

    px, py = (W - pol_r.width) // 2, (H - pol_r.height) // 2
    bg.paste(Image.alpha_composite(Image.new("RGBA", sh.size, (0, 0, 0, 0)), sh),
             (px, py + 12), sh)
    bg.paste(pol_r, (px, py), pol_r)
    bg.save(ROOT / "og.jpg", quality=88, optimize=True, progressive=True)
    print(f"  og.jpg {W}×{H}")


if __name__ == "__main__":
    main()
