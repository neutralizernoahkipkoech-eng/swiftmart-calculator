import re
html=open("index.html",encoding="utf-8").read()
js=open("script.js",encoding="utf-8",errors="ignore").read()
print("index.html size:", len(html))
print("script.js size:", len(js))
print("script.js first 200 chars:", js[:200])
# Check buttons vs functions
buttons=re.findall(r'onclick="([a-zA-Z]+)\(\)"', html)
print("Buttons in HTML:", buttons)
for b in buttons:
    if f"function {b}" in js:
        print(f"  ✅ {b} FOUND in script.js")
    else:
        print(f"  ❌ {b} MISSING in script.js - THIS IS THE PROBLEM!")
# Check if script tag exists
print("Has <script src=...>: ", "script.js" in html)
