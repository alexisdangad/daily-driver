#!/usr/bin/env python3
# usage: python3 prep.py <slug> <publish_at ISO>  (depuis /home/claude)
# -> daily-driver-media/<slug>/slide-N.jpg + story.jpg ; post.json publish_at
import sys, os, json, glob
from PIL import Image
slug, at = sys.argv[1:3]
R = '/home/claude/daily-driver/posts/' + slug
M = '/home/claude/daily-driver-media/' + slug
os.makedirs(M, exist_ok=True)
for f in glob.glob(M + '/slide-*.jpg'):
    os.remove(f)
n = 0
for f in sorted(glob.glob(R + '/visuels/slide-*.png'), key=lambda x: int(x.split('-')[-1][:-4])):
    Image.open(f).convert('RGB').save(M + '/' + os.path.basename(f)[:-4] + '.jpg', quality=93, subsampling=0)
    n += 1
if os.path.exists(R + '/visuels/story.png'):
    Image.open(R + '/visuels/story.png').convert('RGB').save(M + '/story.jpg', quality=93, subsampling=0)
p = R + '/post.json'
d = json.load(open(p))
d['publish_at'] = at
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
print(slug, n, 'slides', at)
