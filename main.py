import os

TEXT = "SOL bottoms at $56.80 \u2014 $58.68 support cracked, the -17% weekly slide keeps bleeding."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
tmp = path + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(TEXT)
    f.flush()
    os.fsync(f.fileno())
os.replace(tmp, path)
