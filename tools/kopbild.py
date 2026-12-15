# Bilder till framhävda köp (promoted purchases) i App Store: 1024x1024, spelets egna ikoner förstorade med heltal
# (utan utjämning) på skoltavlans gröna botten med träram. Ingen text. → app/store/kop/<köp>.png
#   python tools/kopbild.py
from PIL import Image, ImageDraw
import os
ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ikon = lambda n: Image.open(os.path.join(ROT, 'assets', 'icons', n + '.png')).convert('RGBA')
BOARD, WOOD, WOOD2, CHALK = (0x2f, 0x4a, 0x3a), (0x8f, 0x5a, 0x32), (0x6b, 0x41, 0x24), (0xf4, 0xf1, 0xe6)

def botten():
    im = Image.new('RGB', (1024, 1024), WOOD)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1023, 1023], outline=WOOD2, width=16)
    d.rectangle([64, 64, 959, 959], fill=BOARD)
    d.rectangle([64, 64, 959, 959], outline=(0x24, 0x38, 0x2c), width=8)
    # krita i hörnen (små streck som på tavlan i spelet)
    for x, y in [(110, 110), (870, 900), (880, 120), (120, 880)]:
        d.rectangle([x, y, x + 32, y + 8], fill=CHALK)
    return im

def lagg(im, namn, skala, cx, cy):
    i = ikon(namn); i = i.resize((16 * skala, 16 * skala), Image.NEAREST)
    im.paste(i, (cx - i.width // 2, cy - i.height // 2), i)

ut = os.path.join(ROT, 'app', 'store', 'kop'); os.makedirs(ut, exist_ok=True)
# Allt: pokalen + startpaketets äpple, forskningens kolv och toppkandidaten
im = botten(); lagg(im, 'trophy', 28, 512, 430)
for n, x in [('apple', 272), ('flask', 512), ('teacher', 752)]: lagg(im, n, 11, x, 800)
im.save(os.path.join(ut, 'allt.png'))
# Startpaketet: guldäpplet + skolkassan
im = botten(); lagg(im, 'apple', 30, 512, 450)
for n, x in [('coin', 352), ('coin', 512), ('coin', 672)]: lagg(im, n, 9, x, 830)
im.save(os.path.join(ut, 'starter.png'))
print('ok', os.listdir(ut))
