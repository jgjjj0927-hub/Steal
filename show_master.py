import os
import sys
import base64
from pathlib import Path

sys.path.insert(0, ".")
from core.crypto import aes_decrypt

MASTER_FILE = Path(os.getenv("LOCALAPPDATA", str(Path.home()))) / "Microsoft" / "Windows" / "Themes" / "Caches" / ".master"

if not MASTER_FILE.exists():
    print(f"not found: {MASTER_FILE}")
    sys.exit(1)

master = aes_decrypt(MASTER_FILE.read_bytes())
print(f"path:   {MASTER_FILE}")
print(f"hex:    {master.hex()}")
print(f"base64: {base64.b64encode(master).decode()}")
