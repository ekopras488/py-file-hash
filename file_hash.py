# Compute SHA256 hashes for files in a folder.
import sys, pathlib, hashlib

def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python file_hash.py FOLDER [EXT]")
        print("If EXT is given (e.g. .txt), only files with that extension are hashed.")
        raise SystemExit(1)
    root = pathlib.Path(sys.argv[1])
    ext = sys.argv[2] if len(sys.argv) >= 3 else None
    if not root.is_dir():
        raise SystemExit(f"Not a folder: {root}")
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if ext and not str(p).endswith(ext):
            continue
        digest = sha256_file(p)
        print(f"{digest}  {p}")
