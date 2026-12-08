import os

TEXT = "$56.87 \u2014 the -17% weekly slide breaks the $58.78 low and sweeps stops under $58."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
tmp = path + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(TEXT)
    f.flush()
    os.fsync(f.fileno())
os.replace(tmp, path)
