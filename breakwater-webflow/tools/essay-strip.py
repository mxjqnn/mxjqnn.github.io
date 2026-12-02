# The launch essay's strip of five portraits (see BUILD-SHEET.md): python3 tools/essay-strip.py <photo folder> <out.webp>
# 2400 x 725, five panels with 8 px gutters in the post background colour (--light). It is the 1600 x 483 original at 1.5x:
# the post column is 54vw, so 2400 px covers a retina screen up to about 2200 px wide.
# Per photo: cx = centre of the crop (fraction of the photo's width), top = where the crop starts (fraction of its height),
# h = crop height (fraction of the photo's height). The crop's width follows from the panel's shape.
import sys, cv2, numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]
W, H, GUT, LIGHT = 2400, 725, 8, (0xEC, 0xED, 0xEE)   # BGR of #EEEDEC
PANELS = [
    ('20261111-BWIBuffalo-0793.jpg', dict(cx=0.510, top=0.0,  h=1.0)),
    ('20261112-BWIBuffalo-2100.jpg', dict(cx=0.480, top=0.0,  h=1.0)),
    ('20261112-BWIBuffalo-1969.jpg', dict(cx=0.476, top=0.0,  h=1.0)),
    ('20261112-BWIBuffalo-1474.jpg', dict(cx=0.420, top=0.0,  h=1.0)),
    ('20261111-BWIBuffalo-0319.jpg', dict(cx=0.430, top=0.10, h=0.90)),
]
widths = [474, 474, 474, 474, 472]                     # 5 panels + 4 gutters = 2400; every gutter starts on an even pixel, which keeps its colour clean in WebP
out = np.full((H, W, 3), LIGHT, np.uint8); x = 0
for (name, p), pw in zip(PANELS, widths):
    im = cv2.imread(SRC + '/' + name); ih, iw = im.shape[:2]
    ch = p['h'] * ih; cw = ch * pw / H
    x0 = min(max(p['cx'] * iw - cw / 2, 0), iw - cw); y0 = min(max(p['top'] * ih, 0), ih - ch)
    crop = im[int(round(y0)):int(round(y0 + ch)), int(round(x0)):int(round(x0 + cw))]
    out[:, x:x + pw] = cv2.resize(crop, (pw, H), interpolation=cv2.INTER_AREA)
    print('%s  crop %dx%d at (%d, %d), scaled to %.3f' % (name, cw, ch, x0, y0, pw / cw))
    x += pw + GUT
from PIL import Image                                  # Pillow's sharp YUV keeps the thin gutters from picking up the photos' colour
Image.fromarray(out[:, :, ::-1]).save(OUT, 'WEBP', quality=int(sys.argv[3]) if len(sys.argv) > 3 else 82, method=6, use_sharp_yuv=True)
