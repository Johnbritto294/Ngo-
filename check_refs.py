import os
import re

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith(".html")]

print("Checking image references in HTML files:")
for hf in html_files:
    hpath = os.path.join(workspace_dir, hf)
    with open(hpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    img_tags = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', content)
    bg_imgs = re.findall(r'hero-bg-img["\'][^>]+src=["\']([^"\']+)["\']', content)
    
    all_refs = img_tags + bg_imgs
    print(f"\n{hf} ({len(all_refs)} image references):")
    for ref in all_refs[:6]:
        print(f"  - {ref}")
