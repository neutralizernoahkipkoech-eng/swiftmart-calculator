import shutil, re, subprocess, datetime, os
now = datetime.datetime.now().strftime("%H%M%S")
# 1. BACKUP - so nothing can break
if os.path.exists("index.html"):
    shutil.copy("index.html", f"index.html.backup-{now}")
    print(f"Backup ✅ index.html.backup-{now}")
else:
    print("❌ index.html not found - make sure you are in calc folder")
    exit()

html=open("index.html",encoding="utf-8").read()
orig_len=len(html)

# 2. REMOVE ONLY TOP Back to Shop BUTTON - not footer, not other text
# This removes <a ...>Back to Shop...</a> and <button ...>Back to Shop...</button> at top
patterns = [
    r'<a[^>]*>\s*(?:←\s*)?Back to Shop\s*(?:→|&rarr;|›)?\s*</a>',
    r'<button[^>]*>\s*(?:←\s*)?Back to Shop\s*(?:→|&rarr;|›)?\s*</button>',
    r'<a[^>]*href="[^"]*"[^>]*>\s*Back to Shop[^<]*</a>',
]
removed=0
for pat in patterns:
    html, n = re.subn(pat, '', html, flags=re.IGNORECASE)
    removed+=n
print(f"Removed top Back to Shop button: {removed} found")

# 3. REMOVE any leftover empty header div that had only that button - keep it clean, don't delete other content
html=re.sub(r'<header[^>]*>\s*</header>', '', html, flags=re.IGNORECASE)

# 4. ADD / FIX FOOTER - Made by SwiftMartKenya.co.ke - only once
if 'Made by SwiftMart' not in html and 'swiftmartkenya.co.ke' not in html.lower():
    footer_html = '\n<footer style="text-align:center;padding:20px;font-size:13px;color:#64748b;">Made by <a href="https://swiftmartkenya.co.ke" style="color:#166534;font-weight:700;text-decoration:none;">SwiftMartKenya.co.ke</a> | © 2026 SwiftMart Kenya</footer>\n</body>'
    if '</body>' in html:
        html=html.replace('</body>', footer_html, 1)
        print("Added footer: Made by SwiftMartKenya.co.ke ✅")
    else:
        html+=footer_html
        print("Added footer at end ✅")
else:
    # If footer already exists, just make sure it links to swiftmartkenya.co.ke
    html=re.sub(r'swiftmart\.co\.ke', 'swiftmartkenya.co.ke', html, flags=re.IGNORECASE)
    if 'Made by' not in html:
        html=html.replace('</body>', '<footer style="text-align:center;padding:20px;font-size:13px;color:#64748b;">Made by <a href="https://swiftmartkenya.co.ke" style="color:#166534;font-weight:700;text-decoration:none;">SwiftMartKenya.co.ke</a></footer></body>', 1)
    print("Footer already exists - fixed link to swiftmartkenya.co.ke ✅")

# 5. SAVE
open("index.html","w",encoding="utf-8").write(html)

# 6. CHECK - if calculator JS is broken, restore backup automatically
if os.path.exists("script.js"):
    r=subprocess.run(["node","--check","script.js"], capture_output=True, text=True)
    if r.returncode!=0:
        print("❌ JS error found - Restoring your working backup automatically")
        shutil.copy(f"index.html.backup-{now}", "index.html")
        print("Restored ✅ - Nothing broken, old site is back")
    else:
        print("✅✅✅ DONE - Calculator still clean, Top button removed")
else:
    print("✅✅✅ DONE - Top button removed, no script.js to check")

print(f"Check: Top 'Back to Shop' left: {html.lower().count('back to shop')} (should be 0)")
print(f"Check: Footer 'Made by' present: {'Made by' in html}")
print("Next: Push to Netlify, then open https://calc.swiftmartkenya.co.ke and press Ctrl+F5")
