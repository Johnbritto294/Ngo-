import os
import re
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

html_files = [f for f in os.listdir(workspace_dir) if f.endswith(".html")]

url_pattern = re.compile(r'https://images\.unsplash\.com/[^\s"\'<>]+')

url_to_local = {}

print("Scanning HTML files for image URLs...")
for hf in html_files:
    hpath = os.path.join(workspace_dir, hf)
    with open(hpath, "r", encoding="utf-8") as f:
        content = f.read()
    matches = url_pattern.findall(content)
    for m in matches:
        if m not in url_to_local:
            idx = len(url_to_local) + 1
            filename = f"img_{idx:02d}.webp"
            url_to_local[m] = filename

print(f"Found {len(url_to_local)} unique Unsplash image URLs across {len(html_files)} HTML files.")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

# Ignore SSL certificate verification issues during download
ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

download_report = []

for url, filename in url_to_local.items():
    dest_path = os.path.join(images_dir, filename)
    print(f"Processing {filename} for URL: {url[:60]}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
            img_data = response.read()
        
        img = Image.open(io.BytesIO(img_data))
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        
        # Max dimensions: 1200x1200 to ensure sharp display while staying < 100 KB
        max_dim = 1200
        if img.width > max_dim or img.height > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        
        quality = 80
        buffer = io.BytesIO()
        img.save(buffer, format="WEBP", quality=quality, optimize=True)
        size = buffer.tell()
        
        # Iteratively reduce quality or scale down if size > 100 KB (102,400 bytes)
        while size > 102400 and quality > 25:
            quality -= 6
            buffer = io.BytesIO()
            img.save(buffer, format="WEBP", quality=quality, optimize=True)
            size = buffer.tell()
            
        if size > 102400:
            # Scale down dimensions if needed to guarantee < 100 KB
            img.thumbnail((850, 850), Image.Resampling.LANCZOS)
            quality = 75
            buffer = io.BytesIO()
            img.save(buffer, format="WEBP", quality=quality, optimize=True)
            size = buffer.tell()
            while size > 102400 and quality > 15:
                quality -= 8
                buffer = io.BytesIO()
                img.save(buffer, format="WEBP", quality=quality, optimize=True)
                size = buffer.tell()
                
        with open(dest_path, "wb") as f_out:
            f_out.write(buffer.getvalue())
            
        final_size_kb = round(os.path.getsize(dest_path) / 1024, 2)
        download_report.append((filename, final_size_kb, "SUCCESS"))
        print(f"Saved {filename} -> {final_size_kb} KB (Target <= 100 KB)")
        
    except Exception as e:
        print(f"Error downloading/processing {url}: {e}")
        download_report.append((filename, 0, f"FAILED: {e}"))

print("\nUpdating HTML files with local image paths (images/*.webp)...")
for hf in html_files:
    hpath = os.path.join(workspace_dir, hf)
    with open(hpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    updated = False
    for url, filename in url_to_local.items():
        if url in content:
            content = content.replace(url, f"images/{filename}")
            updated = True
            
    if updated:
        with open(hpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated image references in {hf}")

print("\n=== COMPLETE SUMMARY REPORT ===")
print(f"Total Unique Images Processed: {len(download_report)}")
for fn, sz, status in download_report:
    print(f" - {fn}: {sz} KB ({status})")
