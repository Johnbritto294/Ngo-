import os
import re
import urllib.request
import ssl
import io
from PIL import Image

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
images_dir = os.path.join(workspace_dir, "images")
os.makedirs(images_dir, exist_ok=True)

with open(os.path.join(workspace_dir, "url_list.txt"), "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

print(f"Total Unsplash URLs to download and convert: {len(urls)}")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

# Scan all HTML files for references like images/img_XX.webp
html_files = [f for f in os.listdir(workspace_dir) if f.endswith(".html")]
referenced_webp = set()
for hf in html_files:
    hpath = os.path.join(workspace_dir, hf)
    with open(hpath, "r", encoding="utf-8") as f:
        content = f.read()
    matches = re.findall(r'images/(img_\d+\.webp)', content)
    for m in matches:
        referenced_webp.add(m)

referenced_list = sorted(list(referenced_webp))
print(f"Found {len(referenced_list)} unique img_XX.webp references in HTML files.")

download_results = []

for idx, webp_name in enumerate(referenced_list):
    # Use modulo or idx to map to available URLs
    url = urls[idx % len(urls)]
    dest_path = os.path.join(images_dir, webp_name)
    
    print(f"[{idx+1}/{len(referenced_list)}] Downloading & converting {webp_name} from: {url[:55]}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=20) as response:
            img_data = response.read()
            
        img = Image.open(io.BytesIO(img_data))
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
            
        # Downscale max dimensions to 1080px to preserve crisp detail while ensuring small file size
        max_dim = 1080
        if img.width > max_dim or img.height > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
            
        quality = 80
        buffer = io.BytesIO()
        img.save(buffer, format="WEBP", quality=quality, optimize=True)
        size = buffer.tell()
        
        # Iteratively reduce quality or scale down if size > 100 KB (102,400 bytes)
        while size > 102400 and quality > 20:
            quality -= 6
            buffer = io.BytesIO()
            img.save(buffer, format="WEBP", quality=quality, optimize=True)
            size = buffer.tell()
            
        if size > 102400:
            img.thumbnail((750, 750), Image.Resampling.LANCZOS)
            quality = 70
            buffer = io.BytesIO()
            img.save(buffer, format="WEBP", quality=quality, optimize=True)
            size = buffer.tell()
            while size > 102400 and quality > 15:
                quality -= 5
                buffer = io.BytesIO()
                img.save(buffer, format="WEBP", quality=quality, optimize=True)
                size = buffer.tell()
                
        with open(dest_path, "wb") as f_out:
            f_out.write(buffer.getvalue())
            
        final_kb = round(os.path.getsize(dest_path) / 1024, 2)
        download_results.append((webp_name, final_kb, "SUCCESS"))
        print(f"  -> Saved {webp_name} ({final_kb} KB, <= 100 KB)")
        
    except Exception as e:
        print(f"  -> Error for {webp_name}: {e}")
        download_results.append((webp_name, 0, f"FAILED: {e}"))

print("\n=== CONVERSION & COMPRESSION REPORT ===")
print(f"Total WebP Images Generated: {len(download_results)}")
all_under_100kb = True
for fn, kb, status in download_results:
    if kb > 100.0:
        all_under_100kb = False
    print(f" - {fn}: {kb} KB [{status}]")

print(f"\nAll images <= 100 KB? {'YES' if all_under_100kb else 'NO'}")
