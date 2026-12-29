"""Build a Vite frontend when its inputs change. Run from the home startup script."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
digest = hashlib.sha256()
files = []
for directory in ("src", "public", "scripts"):
    base = root / directory
    if base.exists():
        files.extend(p for p in base.rglob("*") if p.is_file())
files.extend(p for p in root.iterdir() if p.is_file() and (
    p.name.startswith((".env", "vite.config", "vite-security", "tsconfig")) or
    p.name in ("index.html", "package.json", "package-lock.json")
))
for path in sorted(files):
    digest.update(path.relative_to(root).as_posix().encode())
    digest.update(b"\0")
    digest.update(hashlib.sha256(path.read_bytes()).digest())
for key, value in sorted(os.environ.items()):
    if key.startswith("VITE_") or key == "NODE_ENV":
        digest.update((key + "=" + value + "\0").encode())
digest.update(sys.version.encode())
stamp = root / "dist" / ".build-fingerprint"
index = root / "dist" / "index.html"
fingerprint = digest.hexdigest()
if index.exists() and stamp.exists() and stamp.read_text(encoding="ascii").strip() == fingerprint:
    print(f"{root.name}: build unchanged")
    sys.exit(0)
npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
if not npm:
    sys.exit("npm not found")
command = ["cmd.exe", "/d", "/c", npm, "run", "build"] if os.name == "nt" else [npm, "run", "build"]
result = subprocess.run(command, cwd=root)
if result.returncode:
    sys.exit(result.returncode)
if not index.exists():
    sys.exit("Build did not produce dist/index.html")
stamp.write_text(fingerprint, encoding="ascii")
