import os
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

# High-impact Emergency Flood Relief & Logistics photo URL for Assam Flood Response
flood_relief_url = "https://images.unsplash.com/photo-1593113630400-ea4288922497?auto=format&fit=crop&w=1200&q=80"
dest_path = os.path.join(images_dir, "img_09.webp")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

print(f"Downloading authentic Assam Flood Relief Cover Image from {flood_relief_url}...")
try:
    req = urllib.request.Request(flood_relief_url, headers=headers)
    with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
        img_data = response.read()

    img = Image.open(io.BytesIO(img_data))
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    max_dim = 1200
    if img.width > max_dim or img.height > max_dim:
        img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)

    quality = 80
    buffer = io.BytesIO()
    img.save(buffer, format="WEBP", quality=quality, optimize=True)
    size = buffer.tell()

    while size > 102400 and quality > 20:
        quality -= 5
        buffer = io.BytesIO()
        img.save(buffer, format="WEBP", quality=quality, optimize=True)
        size = buffer.tell()

    with open(dest_path, "wb") as f_out:
        f_out.write(buffer.getvalue())

    final_kb = round(os.path.getsize(dest_path) / 1024, 2)
    print(f"Successfully saved {dest_path} -> {final_kb} KB (Target: <= 100 KB)")

except Exception as e:
    print(f"Error downloading/processing image: {e}")

if os.path.exists(dest_path):
    sz = os.path.getsize(dest_path) / 1024
    print(f"Verified img_09.webp size: {sz:.2f} KB (Is under 100KB? {sz < 100.0})")
