import os
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

# Authentic NGO Field Officer / Volunteer on site URL
ngo_field_officer_url = "https://images.unsplash.com/photo-1594708767771-a7502209ff51?auto=format&fit=crop&w=600&q=80"
dest_path = os.path.join(images_dir, "img_40.webp")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

print(f"Downloading authentic NGO field officer image from {ngo_field_officer_url}...")
try:
    req = urllib.request.Request(ngo_field_officer_url, headers=headers)
    with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
        img_data = response.read()

    img = Image.open(io.BytesIO(img_data))
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    # Downscale for crisp 400x400 avatar display
    img.thumbnail((400, 400), Image.Resampling.LANCZOS)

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

# Verify file size in images/img_40.webp
if os.path.exists(dest_path):
    sz = os.path.getsize(dest_path) / 1024
    print(f"Verified img_40.webp size: {sz:.2f} KB (Is under 100KB? {sz < 100.0})")
