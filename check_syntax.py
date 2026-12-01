# 1. Check if JS has syntax error using Node
import subprocess, os
try:
    r = subprocess.run(["node","--check","script.js"], capture_output=True, text=True)
    print("Node check output:", r.stdout)
    print("Node check ERROR:", r.stderr)
    if r.returncode==0:
        print("✅ JS syntax is CLEAN - no error in file!")
    else:
        print("❌ JS HAS SYNTAX ERROR - this kills ALL buttons!")
except Exception as e:
    print("Node not installed, trying another check...", e)

# 2. Check for common killer: missing IDs
import re
html=open("index.html",encoding="utf-8").read()
js=open("script.js",encoding="utf-8").read()
ids_needed=re.findall(r"getElementById\('([^']+)'\)", js)
print("\nIDs needed by JS:", ids_needed)
for idn in set(ids_needed):
    if f'id="{idn}"' in html:
        print(f"  ✅ {idn} exists in HTML")
    else:
        print(f"  ❌ {idn} MISSING in HTML - THIS KILLS BUTTON!")

# 3. Show last part of script.js - error is often at end
print("\nLast 500 chars of script.js:")
print(js[-500:])
