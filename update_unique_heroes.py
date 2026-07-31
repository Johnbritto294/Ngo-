import os
import re
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

hero_urls = {
    "hero_about.webp": "https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?auto=format&fit=crop&w=1200&q=80",
    "hero_donation.webp": "https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=1200&q=80",
    "hero_contact.webp": "https://images.unsplash.com/photo-1559027615-cd4628902d4a?auto=format&fit=crop&w=1200&q=80"
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

print("Downloading and converting unique hero WebP background images...")
for fn, url in hero_urls.items():
    dest_path = os.path.join(images_dir, fn)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
            img_data = response.read()

        img = Image.open(io.BytesIO(img_data))
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        max_dim = 1200
        if img.width > max_dim or img.height > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)

        quality = 78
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
        print(f"Saved {fn} -> {final_kb} KB (Target <= 100 KB)")

    except Exception as e:
        print(f"Error downloading {fn}: {e}")

print("\nUpdating hero background image references in HTML files...")

# about.html
about_path = os.path.join(workspace_dir, "about.html")
with open(about_path, "r", encoding="utf-8") as f:
    c = f.read()
if 'images/hero_about.webp' not in c:
    c = c.replace('images/img_01.webp', 'images/hero_about.webp', 1)
    with open(about_path, "w", encoding="utf-8") as f:
        f.write(c)
print("Updated about.html hero image -> images/hero_about.webp")

# donation.html
donation_path = os.path.join(workspace_dir, "donation.html")
with open(donation_path, "r", encoding="utf-8") as f:
    c = f.read()
if 'images/hero_donation.webp' not in c:
    c = c.replace('images/img_01.webp', 'images/hero_donation.webp', 1)
    with open(donation_path, "w", encoding="utf-8") as f:
        f.write(c)
print("Updated donation.html hero image -> images/hero_donation.webp")

# contact.html
contact_path = os.path.join(workspace_dir, "contact.html")
with open(contact_path, "r", encoding="utf-8") as f:
    c = f.read()
c = re.sub(r'src=["\']images/(?:hero_contact|img_\d+)\.webp["\']', 'src="images/hero_contact.webp"', c, count=1)
with open(contact_path, "w", encoding="utf-8") as f:
    f.write(c)
print("Updated contact.html hero image -> images/hero_contact.webp")

print("\nFinal audit of new hero WebP images:")
for fn in hero_urls.keys():
    fp = os.path.join(images_dir, fn)
    if os.path.exists(fp):
        sz_kb = round(os.path.getsize(fp) / 1024, 2)
        print(f" - {fn}: {sz_kb} KB (<= 100KB: {sz_kb <= 100.0})")
