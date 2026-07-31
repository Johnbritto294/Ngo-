import os
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

url = "https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=800&q=80"
dest_path = os.path.join(images_dir, "img_58.webp")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
        img_data = response.read()

    img = Image.open(io.BytesIO(img_data))
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    max_dim = 1000
    if img.width > max_dim or img.height > max_dim:
        img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)

    quality = 80
    buffer = io.BytesIO()
    img.save(buffer, format="WEBP", quality=quality, optimize=True)
    size = buffer.tell()

    while size > 102400 and quality > 20:
        quality -= 6
        buffer = io.BytesIO()
        img.save(buffer, format="WEBP", quality=quality, optimize=True)
        size = buffer.tell()

    with open(dest_path, "wb") as f_out:
        f_out.write(buffer.getvalue())

    final_kb = round(os.path.getsize(dest_path) / 1024, 2)
    print(f"Saved img_58.webp -> {final_kb} KB (Target <= 100 KB)")

except Exception as e:
    print(f"Error downloading img_58.webp: {e}")
