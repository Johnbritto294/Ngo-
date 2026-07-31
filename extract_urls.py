import os
import re

log_dir = r"C:\Users\jason\.gemini\antigravity\brain\ada65764-965d-4ed4-9ca1-d1df0e68df88\.system_generated\logs"
jsonl_path = os.path.join(log_dir, "transcript.jsonl")

url_pattern = re.compile(r'https://images\.unsplash\.com/[^\s"\'\\<>]+')

found_urls = []
seen = set()

if os.path.exists(jsonl_path):
    with open(jsonl_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            matches = url_pattern.findall(line)
            for m in matches:
                # Clean escaped chars if any
                clean_url = m.rstrip('\\')
                if clean_url not in seen:
                    seen.add(clean_url)
                    found_urls.append(clean_url)

print(f"Extracted {len(found_urls)} unique Unsplash URLs from transcript log.")

with open("url_list.txt", "w", encoding="utf-8") as f:
    for u in found_urls:
        f.write(u + "\n")

print("Saved to url_list.txt")
