import os
import re

workspace_dir = r"c:\Users\jason\OneDrive - Stackly\Desktop\Claude NGO"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith(".html")]

print("Searching for headshot/avatar image tags across all HTML files:")
for hf in html_files:
    hpath = os.path.join(workspace_dir, hf)
    with open(hpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Find img tags with border-radius:50% or avatar/person/lead/testimonial context
    matches = re.findall(r'(<img[^>]+(?:border-radius:50%|avatar|round|width:4|width:5)[^>]*>)', content, re.IGNORECASE)
    if matches:
        print(f"\n=== {hf} ({len(matches)} matches) ===")
        for m in matches:
            print(f"  {m}")
