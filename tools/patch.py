#!/usr/bin/env python3
"""Patch config.json + obfuscate AES key before Nuitka build."""
import os
import json
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG  = ROOT / "config.json"
CRYPTO = ROOT / "core" / "crypto.py"

token = os.environ["BOT_TOKEN"]
admin = int(os.environ["ADMIN_ID"])
chat  = int(os.environ.get("C2_CHAT_ID") or "0")

cfg = json.loads(CFG.read_text(encoding="utf-8"))
cfg["bot_token"] = token
cfg["admin_id"] = admin
if chat:
    cfg["c2_chat_id"] = chat
CFG.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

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

print(f"[patch] ok admin={admin} chat={chat} keylen={len(key)}")
