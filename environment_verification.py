# Deloitte Hacksplosion 2026
# Week 1 - Environment Verification

import sys
import platform
import subprocess

print("=" * 45)
print("DELOITTE HACKSPLOSION 2026")
print("WEEK 1 - ENVIRONMENT VERIFICATION")
print("=" * 45)

# Python verification
print("\n1. PYTHON INFORMATION")

print("Python Version:", sys.version)
print("Python Executable:", sys.executable)

# Operating system verification
print("\n2. OPERATING SYSTEM")

print("Operating System:", platform.system())
print("OS Version:", platform.version())
print("Machine Architecture:", platform.machine())

# Git verification
print("\n3. GIT VERIFICATION")

try:
    result = subprocess.run(
        ["git", "--version"],
        capture_output=True,
        text=True,
        check=True
    )

    print(result.stdout.strip())
    print("Git is available.")

except (FileNotFoundError, subprocess.CalledProcessError):
    print("Git is not available.")

print("\nEnvironment verification completed.")