# Deloitte Hacksplosion 2026
# Week 1 - Computer System Information

import platform
import os
import shutil

print("=" * 45)
print("COMPUTER SYSTEM INFORMATION")
print("=" * 45)

# Operating system
print("\nOPERATING SYSTEM")

print("System:", platform.system())
print("OS Version:", platform.version())
print("Architecture:", platform.machine())

# Processor
print("\nPROCESSOR INFORMATION")

print("Processor:", platform.processor())

# Python environment
print("\nPYTHON INFORMATION")

print("Python Version:", platform.python_version())

# Disk information
print("\nDISK INFORMATION")

total, used, free = shutil.disk_usage(os.getcwd())

print("Total Disk Space:", round(total / (1024**3), 2), "GB")
print("Used Disk Space:", round(used / (1024**3), 2), "GB")
print("Free Disk Space:", round(free / (1024**3), 2), "GB")

print("\nSystem information collected successfully.")