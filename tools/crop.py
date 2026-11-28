"""Crop single sheets out of group photos. Boxes are x1,x2,y1,y2 in a 2000-px-wide frame.
Usage: python crop.py uploads_dir out_dir"""
import sys, os, json
from PIL import Image, ImageOps

U, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SPEC = {
 "505da1ac": [
  ("Wild Pencil - blue, nest & basket", 300,557,250,505), ("Epipi - badger, fox, bear", 527,773,265,525),
  ("Wild Pencil - landscapes & boat", 715,975,275,510), ("Klistermaerker - scrapbook pack", 965,1185,275,525),
  ("Divoka - watering can & kettle", 1195,1440,265,530), ("Wild Pencil - owl & sunflower", 1440,1690,255,540),
  ("Stickerpack - Russian quotes", 1615,1865,255,560), ("Divoka - cups & mugs", 215,500,505,800),
  ("Divoka - mushrooms", 460,725,520,805), ("Netflix & chill / Deadline", 705,955,525,830),
  ("Wild Pencil - portrait & window", 960,1200,520,805), ("Epipi - berries & cherries", 1195,1440,545,830),
  ("Epipi - wild herbs", 1430,1680,550,840), ("Epipi - berries & cherries (2)", 1645,1900,545,860),
  ("Clear cats - grey 1", 60,505,850,1190), ("Clear cats - grey 2", 505,760,850,1190),
  ("Clear cats - grey 3", 740,990,850,1190), ("Clear cats - grey 4", 975,1210,850,1190),
  ("Clear cats - white 1", 1235,1490,850,1190), ("Clear cats - white 2", 1490,1745,850,1190),
  ("Clear cats - white 3", 1720,1990,850,1190)],
 "c8413e00": [
  ("Jelly 3D stickers - frogs", 100,340,175,550), ("Wild Pencil - wild flowers", 345,590,250,570),
  ("My Little Pony 3D", 545,790,175,585), ("ZABC - Lazy Cat Sleepy", 820,1065,220,530),
  ("Misa - autumn badger & cooking", 1095,1335,245,495), ("Divoka - French pastries", 1340,1640,225,550),
  ("Epipi - berries & cherries (3)", 1580,1830,255,585), ("Divoka - coffee grinder & sewing", 40,320,570,945),
  ("Clear food - meals", 320,570,585,945), ("Kitchen shelves", 570,830,600,915),
  ("Suatelier - food trip", 805,1070,525,950), ("Italian kitchen", 1085,1330,580,930),
  ("Wild Pencil - wine, lemons, tomatoes", 1335,1610,565,920), ("Klistermaerker - googly-eye fruit", 1660,1970,565,975),
  ("Tmzello - cute mushrooms", 0,285,965,1460), ("Misa - autumn leaves & pumpkin", 270,510,1000,1400),
  ("Epipi - kite & pumpkins", 490,810,965,1400), ("Epipi - Podzim", 790,1055,950,1400),
  ("Moomin clear", 1070,1375,945,1440), ("ZABC - cats preview pack", 1370,1690,950,1480),
  ("Misa - winter badger & ice cream", 1660,1925,975,1450)],
 "d780f564": [
  ("Misa - pies & cinnamon rolls", 180,430,105,410), ("Epipi - wild herbs (2)", 430,685,65,395),
  ("Epipi - Jaro", 745,1010,70,385), ("Misa - strawberries", 990,1220,75,405),
  ("Misa - autumn leaves & chestnuts", 40,335,465,790), ("Tmzello - ghosts", 435,675,410,745),
  ("Jelly 3D stickers - clear", 755,950,375,785), ("Wild Pencil - mushrooms & butterflies", 1015,1285,450,810),
  ("Wild Pencil - pine & holly", 1285,1585,435,815), ("Wild Pencil - explorer & compass", 1590,1890,430,790),
  ("Epipi - apples, birds, rabbits", 0,330,805,1245), ("Wild Pencil - art supplies", 320,675,805,1240),
  ("Wild Pencil - landscapes & boat (2)", 650,965,805,1240), ("Epipi - swallow & garden", 910,1290,810,1250),
  ("Divoka - strawberries & roses", 1280,1590,835,1280), ("Epipi - stamps", 1550,1935,815,1265)],
}
index = []
for key, boxes in SPEC.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(U, key + "-image.jpg"))).convert("RGB")
    k = im.width / 2000
    for name, x1, x2, y1, y2 in boxes:
        c = im.crop((int(x1*k), int(y1*k), int(x2*k), int(y2*k)))
        c.thumbnail((700, 700))
        fn = name.replace("/", "-").replace("&", "and") + ".jpg"
        c.save(os.path.join(OUT, fn), quality=85)
        index.append(fn)
json.dump(index, open(os.path.join(OUT, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
# contact sheet for checking
th = 180; cols = 10; rows = (len(index) + cols - 1) // cols
sheet = Image.new("RGB", (cols*th, rows*th), "white")
for i, fn in enumerate(index):
    t = Image.open(os.path.join(OUT, fn)); t.thumbnail((th-6, th-6)); sheet.paste(t, ((i%cols)*th+3, (i//cols)*th+3))
sheet.save(os.path.join(OUT, "..", "contact.jpg"), quality=80)
print(len(index), "crops")
