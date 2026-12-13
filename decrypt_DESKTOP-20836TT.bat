pyinstaller --noconfirm --clean --onefile --console ^
  --name decrypt ^
  --hidden-import Crypto.Cipher.AES ^
  --hidden-import Crypto.Cipher._mode_gcm ^
  --hidden-import Crypto.Protocol.KDF ^
  --hidden-import Crypto.Random ^
  decrypt.py

copy dist\decrypt.exe "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\decrypt.exe"
