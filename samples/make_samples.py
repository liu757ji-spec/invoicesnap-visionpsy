#!/usr/bin/env python3
"""Generate 3 fictional invoice images: clean / blurry / confusing layout.
All data invented; safe to share publicly. Requires Pillow."""
import json
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def render(lines, name, blur=0, size=(900, 1100)):
    img = Image.new("RGB", size, "white")
    d = ImageDraw.Draw(img)
    y = 60
    for text, sz, bold_gap in lines:
        d.text((60, y), text, fill="black", font=font(sz))
        y += sz + bold_gap
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    img.save(os.path.join(HERE, name))
    print("wrote", name)


render([
    ("Lotus Candle Supply Co.", 40, 30),
    ("Invoice INV-1042        Date: 2026-12-18", 28, 40),
    ("Soy wax flakes 10kg     2 x 38.50    77.00", 28, 18),
    ("Cotton wicks (100)      3 x 6.20     18.60", 28, 18),
    ("Amber jars 240ml (24)   1 x 21.40    21.40", 28, 40),
    ("Subtotal                             117.00", 28, 18),
    ("Tax (8%)                               9.36", 28, 18),
    ("Shipping                               8.00", 28, 18),
    ("TOTAL USD                            134.36", 32, 18),
], "invoice-clean.png")

render([
    ("Lotus Candle Supply Co.", 40, 30),
    ("Invoice INV-1043        Date: 2026-12-19", 28, 40),
    ("Fragrance oil cedar 500ml  2 x 14.75  29.50", 28, 18),
    ("Kraft boxes (50)           2 x 11.00  22.00", 28, 40),
    ("Subtotal                              51.50", 28, 18),
    ("Tax (8%)                                4.12", 28, 18),
    ("Shipping                                6.50", 28, 18),
    ("TOTAL USD                             62.12", 32, 18),
], "invoice-blurry.png", blur=2.2)

# Confusing: totals column first, handwritten-style note, mixed order.
render([
    ("Meera Textiles", 40, 16),
    ("(no invoice number - cash memo)", 24, 30),
    ("10500  <- TOTAL incl. GST, paid UPI", 30, 18),
    ("Date 20/12/2026", 28, 40),
    ("Cotton tote blanks 100 pcs @ Rs.85 = 8500", 28, 18),
    ("Screen print setup            1500", 28, 18),
    ("Goods 10000 + GST 5% 500, delivery free", 28, 18),
    ("Thank you! - M.", 28, 18),
], "invoice-confusing.png")

truth = {
    "invoice-clean.png": {"total": 134.36, "currency": "USD", "vendor": "Lotus Candle Supply Co."},
    "invoice-blurry.png": {"total": 62.12, "currency": "USD", "vendor": "Lotus Candle Supply Co.",
                           "note": "blurry; mock answer misreads total as 112.12 to exercise exceptions"},
    "invoice-confusing.png": {"total": 10500, "currency": "INR", "vendor": "Meera Textiles",
                              "note": "total printed first, date DD/MM/YYYY, no invoice number"},
}
with open(os.path.join(HERE, "ground_truth.json"), "w") as f:
    json.dump(truth, f, indent=2)
print("wrote ground_truth.json")
