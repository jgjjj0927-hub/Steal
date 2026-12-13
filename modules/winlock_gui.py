def remove_persistence():
    """удаляет только pdr.exe persistence, wissUnlock остаётся (защита от отката)"""
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Run",
                            0, winreg.KEY_SET_VALUE) as k:
            for name in ("WindowsDefenderUpdate", "Windows Logon Helper", "WindowsSecurity"):
                try:
                    winreg.DeleteValue(k, name)
                except FileNotFoundError:
                    pass
    except Exception:
        pass
    try:
        subprocess.run('schtasks /Delete /TN "WindowsDefenderUpdate" /F',
                       shell=True, capture_output=True, timeout=10,
                       creationflags=0x08000000)
        subprocess.run('schtasks /Delete /TN "WindowsUpdateTask" /F',
                       shell=True, capture_output=True, timeout=10,
                       creationflags=0x08000000)
    except Exception:
        pass
    for p in (
        Path(os.getenv("APPDATA", "")) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup" / "WindowsSecurity.exe",
        Path(os.getenv("APPDATA", "")) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup" / "WindowsSecurity.lnk",
    ):
        try:
            if p.exists():
                p.unlink()
        except Exception:
            pass
    try:
        ps = (
            'Get-WmiObject -Namespace root\\subscription -Class __EventFilter '
            '-Filter "Name=\'PDRFilter\'" | Remove-WmiObject; '
            'Get-WmiObject -Namespace root\\subscription -Class CommandLineEventConsumer '
            '-Filter "Name=\'PDRConsumer\'" | Remove-WmiObject'
        )
        subprocess.run(["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps],
                       capture_output=True, timeout=15, creationflags=0x08000000)
    except Exception:
        pass
    try:
        marker = Path(os.getenv("LOCALAPPDATA", "")) / ".pdr_done"
        if marker.exists():
            marker.unlink()
    except Exception:
        pass
