from PIL import Image
import os

folder = os.path.expanduser(r"~\Pictures\Screenshots")
files = [
    "Screenshot 2026-12-29 141528.png",
    "Screenshot 2026-12-29 141552.png",
    "Screenshot 2026-12-29 141632.png",
]

imgs = [Image.open(os.path.join(folder, f)) for f in files]
w = max(i.width for i in imgs)
imgs = [i.resize((w, int(i.height * w / i.width))) for i in imgs]

out = Image.new("RGB", (w, sum(i.height for i in imgs)), "white")
y = 0
for img in imgs:
    out.paste(img, (0, y))
    y += img.height

out.save("final_screenshot.png")
print("Saved final_screenshot.png")