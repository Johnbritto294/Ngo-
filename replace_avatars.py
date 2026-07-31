import os
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

avatar_map = {
    "img_11.webp": "https://images.unsplash.com/photo-1594708767771-a7502209ff51?auto=format&fit=crop&w=600&q=80", # Daniel Osei field officer
    "img_51.webp": "https://images.unsplash.com/photo-1594708767771-a7502209ff51?auto=format&fit=crop&w=600&q=80", # Daniel Osei index field officer
    "img_22.webp": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80", # Aisha Patel
    "img_23.webp": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=600&q=80", # Vikramaditya Das
    "img_50.webp": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=600&q=80", # Ananya Rao
    "img_52.webp": "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?auto=format&fit=crop&w=600&q=80"  # Priya Menon
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

print("Downloading authentic NGO field officer avatars...")
for fn, url in avatar_map.items():
    dest_path = os.path.join(images_dir, fn)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
            img_data = response.read()

        img = Image.open(io.BytesIO(img_data))
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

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
        print(f"Saved {fn} -> {final_kb} KB (Target <= 100 KB)")

    except Exception as e:
        print(f"Error for {fn}: {e}")

print("\nAudit of avatar files:")
for fn in avatar_map.keys():
    fp = os.path.join(images_dir, fn)
    if os.path.exists(fp):
        sz_kb = round(os.path.getsize(fp) / 1024, 2)
        print(f" - {fn}: {sz_kb} KB (<= 100KB: {sz_kb <= 100.0})")
