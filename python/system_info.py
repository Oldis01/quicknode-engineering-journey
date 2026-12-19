import platform
import os
import shutil
from datetime import datetime

print("=" * 45)
print("    QUICKNODE ENGINEERING LAB")
print("=" * 45)

print(f"Date: {datetime.now()}")
print(f"Hostname: {platform.node()}")
print(f"Operating System: {platform.system()}")
print(f"OS Version: {platform.release()}")
print(f"Architecture: {platform.machine()}")
print(f"CPU Cores: {os.cpu_count()}")

total, used, free = shutil.disk_usage("/")

print(f"Disk Total: {total // (2**30)} GB")
print(f"Disk Used: {used // (2**30)} GB")
print(f"Disk Free: {free // (2**30)} GB")


print("=" * 45)
