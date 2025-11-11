# cleanup.py - এই script চালান
import os
import winreg

# 1. Startup থেকে remove
try:
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                         r'Software\Microsoft\Windows\CurrentVersion\Run', 
                         0, winreg.KEY_SET_VALUE)
    winreg.DeleteValue(key, 'ILoveYouProgram')
    winreg.CloseKey(key)
except:
    pass

# 2. Files delete করুন
locations = [
    os.path.expanduser("~"),
    os.path.join(os.path.expanduser("~"), "Desktop"),
    # ... সব locations
]

for loc in locations:
    try:
        file_path = os.path.join(loc, "ILoveYou.pyw")
        if os.path.exists(file_path):
            os.remove(file_path)
    except:
        pass

print("✓ Cleanup complete!")