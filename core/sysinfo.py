import os
import uuid
import platform
from datetime import datetime, timezone

def sysinfo() -> dict:
    node = uuid.getnode()
    mac = ":".join(f"{(node >> i) & 0xff:02x}" for i in range(0, 48, 8))[::-1]
    return {
        "hostname": platform.node(),
        "username": os.getenv("USERNAME", ""),
        "os": platform.platform(),
        "arch": platform.machine(),
        "cpu": platform.processor(),
        "mac": mac,
        "hwid": mac.replace(":", "").upper(),
        "time": datetime.now(timezone.utc).isoformat(),
    }
