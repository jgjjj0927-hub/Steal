import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CRYPTO = ROOT / "core" / "crypto.py"

key  = secrets.token_bytes(32)
mask = secrets.token_bytes(32)
obf  = bytes(a ^ b for a, b in zip(key, mask))

src = CRYPTO.read_text(encoding="utf-8")
src = src.replace(
    "_OBF_KEY = bytes([0])  # replaced by build script",
    f"_OBF_KEY = {list(obf)!r}  # obfuscated",
).replace(
    "_OBF_MASK = bytes([0])  # replaced by build script",
    f"_OBF_MASK = {list(mask)!r}  # obfuscated",
)
CRYPTO.write_text(src, encoding="utf-8")
print("[patch] AES key regenerated")
