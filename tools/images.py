"""Resize the source photos into web-ready WebP + JPEG at two widths."""
import sys, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
names = {
 '10c264ad':'coffee','2fa136e1':'dabke','330a6b4e':'room-twin','3cadac2b':'night-firepit',
 '4d026470':'majlis','4d7b8346':'aerial-day','549e9ba8':'tents-black','68c9a5f6':'garden-mosaic',
 '70d50d8c':'old-cave','8d825f67':'buffet','90e4c250':'majlis-guests','9543ad25':'tents-white',
 '9681dbca':'petra-treasury','975b454e':'campfire-guests','a3d22dd7':'seating-pines',
 'ba55095e':'seating-red','cda14c2c':'moonlit-path','e2edcbbf':'aerial-night'}
for f in os.listdir(src):
    key = f[:8]
    if key not in names: continue
    im = Image.open(os.path.join(src, f)).convert('RGB')
    for w in (1600, 800):
        r = im.copy()
        if r.width > w: r = r.resize((w, round(r.height * w / r.width)), Image.LANCZOS)
        base = os.path.join(out, f"{names[key]}-{w}")
        r.save(base + '.webp', 'WEBP', quality=78, method=6)
        r.save(base + '.jpg', 'JPEG', quality=80, optimize=True, progressive=True)
    print(names[key], im.size)
