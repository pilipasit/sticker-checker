"""Find sticker sheets (light, low-saturation rectangles) on a wooden floor photo.
Usage: python detect.py photo.jpg out_prefix
Writes out_prefix_debug.jpg with numbered boxes and prints the boxes as JSON."""
import sys, json, cv2, numpy as np

img = cv2.imread(sys.argv[1]); out = sys.argv[2]
h, w = img.shape[:2]
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
s, v = hsv[..., 1], hsv[..., 2]
mask = ((s < 70) & (v > 150)).astype(np.uint8) * 255
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
# fill holes (stickers inside a sheet)
ff = mask.copy(); m2 = np.zeros((h + 2, w + 2), np.uint8); cv2.floodFill(ff, m2, (0, 0), 255)
mask = mask | cv2.bitwise_not(ff)
n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
boxes = []
for i in range(1, n):
    x, y, bw, bh, a = stats[i]
    if a > w * h * 0.006:
        boxes.append([int(x), int(y), int(bw), int(bh)])
boxes.sort(key=lambda b: (b[1] // 300, b[0]))
dbg = img.copy()
for k, (x, y, bw, bh) in enumerate(boxes):
    cv2.rectangle(dbg, (x, y), (x + bw, y + bh), (0, 0, 255), 6)
    cv2.putText(dbg, str(k), (x + 10, y + 60), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (0, 0, 255), 6)
cv2.imwrite(out + "_debug.jpg", cv2.resize(dbg, (w // 2, h // 2)))
print(json.dumps(boxes))
