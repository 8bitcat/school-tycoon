"""kontaktark: python kontakt.py <ut.jpg> <kolumner> <bredd per bild> <fil> ... (filer i tools/out/omritning utan .png)"""
import sys, os
from PIL import Image
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'out')
ut, k, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ims = [Image.open(os.path.join(d, 'omritning', f + '.png')).convert('RGB') for f in sys.argv[4:]]
ims = [i.resize((b, i.height * b // i.width), 1) for i in ims]
h = max(i.height for i in ims)
o = Image.new('RGB', (k * (b + 6), ((len(ims) + k - 1) // k) * (h + 6)))
for n, i in enumerate(ims):
    o.paste(i, ((n % k) * (b + 6), (n // k) * (h + 6)))
o.save(os.path.join(d, ut), quality=90)
