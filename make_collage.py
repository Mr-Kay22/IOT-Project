import base64
from PIL import Image
import os
files = ['plots/timeseries_temp_hum_light.png', 'plots/corr_temp_hum_light.png', 'plots/hourly_mean_light.png',
         'plots/resampled_1min_temperature.png', 'plots/resampled_15min_light.png', 'plots/temperature_anomalies.png']
imgs = []
for f in files:
    if os.path.exists(f):
        imgs.append(Image.open(f).convert('RGBA'))
    else:
        print('Missing', f)
# create thumbnails
thumb_w, thumb_h = 640, 360
thumbs = []
for im in imgs:
    im_thumb = im.copy()
    im_thumb.thumbnail((thumb_w, thumb_h))
    thumbs.append(im_thumb)
# grid 3 columns x 2 rows
cols = 3
rows = 2
w = cols * thumb_w
h = rows * thumb_h
collage = Image.new('RGBA', (w, h), (255, 255, 255, 255))
for idx, th in enumerate(thumbs):
    row = idx // cols
    col = idx % cols
    x = col * thumb_w + (thumb_w - th.width)//2
    y = row * thumb_h + (thumb_h - th.height)//2
    collage.paste(th, (x, y), th)
# save
os.makedirs('outputs', exist_ok=True)
collage_path = 'outputs/plots_collage.png'
collage.convert('RGB').save(collage_path, 'PNG')
print('Wrote', collage_path)
# write base64
with open(collage_path, 'rb') as f:
    b = base64.b64encode(f.read()).decode('ascii')
with open('outputs/collage_base64.txt', 'w') as f:
    f.write(b)
print('Wrote outputs/collage_base64.txt')
