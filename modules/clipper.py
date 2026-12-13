import re
import time
import threading
import pyperclip

# regex per chain — matches address-like strings
_PATTERNS = {
    "ETH":  re.compile(r"^0x[a-fA-F0-9]{40}$"),
    "TRX":  re.compile(r"^T[a-zA-Z0-9]{33}$"),
    "SOL":  re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$"),
    "TON":  re.compile(r"^(EQ|UQ)[A-Za-z0-9_-]{46}$"),
    "BTC":  re.compile(r"^(bc1[a-z0-9]{25,62}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})$"),
    "LTC":  re.compile(r"^(ltc1[a-z0-9]{25,62}|[LM3][a-km-zA-HJ-NP-Z1-9]{26,33})$"),
    "DOGE": re.compile(r"^D[5-9A-HJ-NP-U][1-9A-HJ-NP-Za-km-z]{32}$"),
    "XMR":  re.compile(r"^4[0-9AB][1-9A-HJ-NP-Za-km-z]{93}$"),
}

class Clipper:
    def __init__(self, addresses: dict[str, str], interval: float = 0.8):
        self.addresses = {k: v for k, v in addresses.items() if v}
        self.interval = interval
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._last_clip = ""

    def _match(self, text: str) -> str | None:
        for chain, rx in _PATTERNS.items():
            if chain in self.addresses and rx.match(text):
                return chain
        return None

    def _run(self):
        while not self._stop.is_set():
            try:
                current = pyperclip.paste()
            except Exception:
                self._stop.wait(self.interval)
                continue
            if current and current != self._last_clip:
                self._last_clip = current
                chain = self._match(current)
                if chain:
                    try:
                        pyperclip.copy(self.addresses[chain])
                    except Exception:
                        pass
            self._stop.wait(self.interval)

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2)
