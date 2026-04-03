import urllib.request
import os

BASE = r"C:\Users\Administrator\.zenflow\worktrees\new-task-60a4\tiktok-forge"
RAW = "https://raw.githubusercontent.com/iqbalmh18/tiktok-signer/main/tiktok_signer"

files = {
    f"{BASE}/tiktokforge/algorithms/ttencrypt.py": f"{RAW}/lib/ttencrypt.py",
    f"{BASE}/tiktokforge/algorithms/data/dword.json": f"{RAW}/lib/data/dword.json",
}

for dest, url in files.items():
    print(f"Fetching {url}")
    try:
        with urllib.request.urlopen(url) as r:
            content = r.read()
        with open(dest, "wb") as f:
            f.write(content)
        print(f"  -> saved {len(content)} bytes to {dest}")
    except Exception as e:
        print(f"  ERROR: {e}")

print("Done.")
