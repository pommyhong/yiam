# brand — ไอคอนกับการ์ดแชร์ของ Yiam

**ต้นฉบับ:** `cat-source.jpg` — แมวของปอม (คนละตัวกับที่ใช้ใน subsii) สร้างด้วย Gemini
ทุกไฟล์ที่เหลือ generate จากรูปนี้ รูปเดียวใช้ทุกที่: favicon · apple-touch · manifest · og:image

## ไฟล์ที่ได้ (อยู่ที่ root ของ repo)

```
icon-32.png           favicon เล็ก — crop ซูมหน้าแมว ไม่งั้นเหลือแต่เปลวไฟฟ้า
icon-180.png          apple-touch-icon (add to homescreen บน iOS)
icon-192.png          favicon ใหญ่ + manifest
icon-512.png          manifest · purpose any
icon-512-maskable.png manifest · purpose maskable — เนื้อหาอยู่กลาง 78% พื้น #0E0F12
                      เผื่อ Android ครอบวงกลมแล้วหูแมวโดนตัด
og.jpg 1200×630       การ์ดแชร์ลิงก์ — โปลารอยด์ล้วนกลางภาพ เอียง 4° มีเงา
                      **ไม่มีตัวอักษรในรูปเลย** — ชื่อกับคำอธิบายมาจาก og:title /
                      og:description ของหน้าอยู่แล้ว ไม่ต้องเขียนซ้ำในรูป
                      (ตัวอักษรในรูป select ไม่ได้ แปลไม่ได้ screen reader ไม่เห็น)
                      พื้น = รูปเดิมเบลอ 28px แล้วผสมดำ 46%
```

## สร้างใหม่

```bash
python3 brand/make-brand.py
```

crop จัตุรัสรอบหน้าแมว = กล่อง `(188, 330, 728, 870)` บนรูป 896×1195 (วัด 30/08/2026)
ถ้าเปลี่ยนรูปต้นฉบับต้องหาพิกัดใหม่ — เล็งให้เหลือที่เหนือหู ~40px แล้วลงมาถึงอกขาว
(อกขาวเป็นส่วนที่ทำให้ไอคอนไม่จมดำ บทบาทเดียวกับปลอกคอแดงของแมว subsii)

หาพิกัดด้วยการแปะ grid ทับรูปก่อน แล้วค่อยอ่านเลข อย่าเดา:

```python
from PIL import Image, ImageDraw
src = Image.open('brand/cat-source.jpg'); d = ImageDraw.Draw(src)
for x in range(0, src.width, 100):  d.line([(x,0),(x,src.height)], fill=(0,255,0), width=2)
for y in range(0, src.height, 100): d.line([(0,y),(src.width,y)], fill=(255,0,255), width=2)
src.save('/tmp/grid.png')
```

ต้องมี Pillow: `python3 -m pip install --user Pillow`

## หลังเปลี่ยนรูป

commit + push แล้ว GitHub Pages เอาขึ้นเอง (ไม่มี build step)
favicon ใน browser ต้อง hard refresh · ไอคอนบน homescreen ต้องลบแล้ว add ใหม่
การ์ดแชร์ที่ Facebook/LINE cache ไว้แล้วต้องไล่ล้างผ่าน debugger ของแต่ละเจ้า

## ของเดิมที่เลิกใช้

`icon.svg` (ที่ root) — ไอคอนชุดก่อนหน้า คนละแบบกับ png ตอนนี้ไม่มีอะไรอ้างถึงแล้ว
ยังไม่ลบทิ้ง เผื่อปอมอยากได้กลับ — ลบได้เลยถ้าแน่ใจ
