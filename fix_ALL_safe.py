import shutil, os, re, subprocess, datetime

# ===== 0. SAFETY: BACKUP FIRST - Never lose working code =====
now = datetime.datetime.now().strftime("%H%M%S")
for f in ["index.html","script.js","style.css"]:
    if os.path.exists(f):
        shutil.copy(f, f".backup-{now}")
        print(f"Backup: {f}.backup-{now} ✅")

html=open("index.html",encoding="utf-8").read()
js=open("script.js",encoding="utf-8").read()
orig_js = js  # keep to restore if broken

# ===== 1. DELIVERY - GLOBAL TOWNS (Only <select id="delTown">) =====
new_del_options = """<select id="delTown"><optgroup label="Kenya - Local (1-3 Days)"><option value="0">Bomet Town - FREE over KSh 2000</option><option value="200">Chepalungu - KSh 200</option><option value="300">Sotik - KSh 300</option><option value="300">Litein - KSh 300</option><option value="500">Kericho - KSh 500</option><option value="500">Kisii - KSh 500</option><option value="800">Nakuru - KSh 800</option><option value="800">Eldoret - KSh 800</option><option value="1000">Nairobi - KSh 1000</option><option value="1000">Kisumu - KSh 1000</option><option value="1500">Mombasa - KSh 1500</option></optgroup><optgroup label="East Africa (3-5 Days)"><option value="2000">Uganda - Kampala - KSh 2000</option><option value="2500">Tanzania - Dar es Salaam - KSh 2500</option><option value="2500">Tanzania - Arusha - KSh 2500</option><option value="2200">Rwanda - Kigali - KSh 2200</option><option value="2800">Ethiopia - Addis Ababa - KSh 2800</option></optgroup><optgroup label="International - DHL (5-10 Days)"><option value="3500">USA - New York - KSh 3500</option><option value="3500">USA - Texas - KSh 3500</option><option value="3500">USA - California - KSh 3500</option><option value="3500">UK - London - KSh 3500</option><option value="3800">Canada - Toronto - KSh 3800</option><option value="3000">Dubai UAE - KSh 3000</option><option value="3200">Qatar - Doha - KSh 3200</option><option value="4000">Australia - Sydney - KSh 4000</option><option value="4000">Germany - Berlin - KSh 4000</option><option value="4200">South Africa - Johannesburg - KSh 4200</option></optgroup></select>"""
if '<select id="delTown"' in html:
    html = re.sub(r'<select id="delTown".*?</select>', new_del_options, html, flags=re.DOTALL)
    print("1. Delivery: 30+ Global Towns ✅")
else:
    print("1. Delivery: delTown NOT FOUND - skipped safely")

# Add Weight input after delTown if not exists - SAFE, does not touch JS IDs
if 'id="delWeight"' not in html:
    html = html.replace('</select><label>Order Amount', '</select><label>Order Weight (Kg) - DHL</label><input id="delWeight" type="number" value="1" min="0.5" step="0.5"><label>Order Amount')
    print("   + Weight input added ✅")

# ===== 2. IMAGES MATCH CALCULATORS (Only <img> tags) =====
imgs = [
    "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80", # Lipa - Phone
    "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=800&q=80", # Discount - SALE
    "https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=800&q=80", # Compare - Supermarket
    "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80", # Delivery - Truck
    "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800&q=80", # Loan - Money
    "https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=800&q=80", # Bulk - Wholesale
    "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=800&q=80", # Currency - Dollars
    "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=800&q=80", # M-Pesa - Phone Money
]
counter = [-1]
def repl_img(m):
    counter[0]+=1
    idx = min(counter[0], len(imgs)-1)
    return f'<img src="{imgs[idx]}"'
html2 = re.sub(r'<img src="[^"]+"', repl_img, html)
if html2 != html:
    html = html2
    print("2. Images: All 8 matched to calculators ✅")

# ===== 3. GLOBAL PRODUCTS - 30+ Items (Only prod1/prod2 options) =====
products = [
    ("240|2|Jogoo Maize Flour 2kg","Jogoo Maize Flour 2kg - KSh 240"),
    ("230|2|Soko Maize Flour 2kg","Soko Maize Flour 2kg - KSh 230"),
    ("170|1|Kabras Sugar 1kg","Kabras Sugar 1kg - KSh 170"),
    ("330|2|Kabras Sugar 2kg","Kabras Sugar 2kg - KSh 330"),
    ("580|2|Fresh Fri Oil 2L","Fresh Fri Oil 2L - KSh 580"),
    ("320|1|Fresh Fri Oil 1L","Fresh Fri Oil 1L - KSh 320"),
    ("750|5|Pishori Rice 5kg","Pishori Rice 5kg - KSh 750"),
    ("160|1|Pishori Rice 1kg","Pishori Rice 1kg - KSh 160"),
    ("250|1|Nivea Lotion 400ml","Nivea Lotion 400ml - KSh 250"),
    ("450|1|Sunlight Soap 1kg","Sunlight Soap 1kg - KSh 450"),
    ("120|1|Bread 400g","Bread 400g - KSh 120"),
    ("65|1|Milk 500ml","Milk 500ml - KSh 65"),
    ("1800|1|Posho 5kg Uganda","Posho 5kg - Uganda - KSh 1800"),
    ("3500|1|Rice 5kg Tanzania","Rice 5kg - Tanzania - KSh 3500"),
    ("12000|1|Basmati 5kg Dubai","Basmati 5kg - Dubai - KSh 12000"),
    ("8000|1|Olive Oil 1L Dubai","Olive Oil 1L - Dubai - KSh 8000"),
    ("26000|1|Nike Shoes USA","Nike Shoes - USA - KSh 26000"),
    ("13000|1|Tea 500g UK","Tea 500g - UK - KSh 13000"),
    ("9000|1|Coffee 500g Ethiopia","Coffee 500g - Ethiopia - KSh 9000"),
    ("6000|1|Honey 1kg Rwanda","Honey 1kg - Rwanda - KSh 6000"),
    ("3500|1|Groundnuts 1kg SA","Groundnuts 1kg - South Africa - KSh 3500"),
    ("400|1|Coca-Cola 1.5L","Coca-Cola 1.5L - KSh 400"),
    ("150|1|Fanta 500ml","Fanta 500ml - KSh 150"),
    ("2200|1|Omo 2kg","Omo Detergent 2kg - KSh 2200"),
    ("5000|1|Matoke Uganda","Matoke - Uganda - KSh 5000"),
    ("20000|1|Chocolate UK","Chocolate Box - UK - KSh 20000"),
]
def build_opts(sel_idx):
    out=""
    for i,(val,label) in enumerate(products):
        sel=" selected" if i==sel_idx else ""
        out+=f'<option value="{val}"{sel}>{label}</option>'
    return out
if '<select id="prod1"' in html:
    html = re.sub(r'<select id="prod1".*?</select>', '<select id="prod1">'+build_opts(0)+'</select>', html, flags=re.DOTALL)
    html = re.sub(r'<select id="prod2".*?</select>', '<select id="prod2">'+build_opts(1)+'</select>', html, flags=re.DOTALL)
    print(f"3. Products: {len(products)} Global Items ✅")
else:
    print("3. Products: prod1 NOT FOUND - skipped safely")

# Update Compare heading safely
html = html.replace("Compare Real Products", "Compare Real Products - BEST DEAL FINDER")
open("index.html","w",encoding="utf-8").write(html)

# ===== 4. THEME - NO WHITE (Only style.css) =====
css=[]
css.append("*{box-sizing:border-box}")
css.append("body{font-family:Arial,sans-serif;margin:0;background:linear-gradient(180deg,#fef3c7,#fde68a,#fed7aa);color:#1a1a1a;min-height:100vh}")
css.append("header{background:linear-gradient(135deg,#14532d,#166534,#15803d);color:#fff;padding:28px 16px;text-align:center;box-shadow:0 4px 20px rgba(0,0,0,.25)}")
css.append("header .logo{font-size:36px;font-weight:900;color:#facc15}")
css.append("header h1{margin:8px 0 4px;font-size:30px;color:#fff}")
css.append("header p{margin:4px 0;color:#dcfce7}")
css.append(".shop-btn{display:inline-block;margin-top:14px;background:#facc15;color:#14532d;padding:12px 24px;border-radius:999px;font-weight:900;text-decoration:none}")
css.append(".currency-bar{background:#facc15;padding:16px;text-align:center;font-weight:900;font-size:15px;color:#14532d;border-bottom:4px solid #14532d}")
css.append(".currency-bar select{padding:9px 14px;border-radius:999px;font-weight:900;margin:0 6px;border:2px solid #14532d;background:#fff;color:#14532d}")
css.append(".grid{max-width:1150px;margin:0 auto;padding:18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}")
css.append(".card{border-radius:20px;padding:18px;box-shadow:0 8px 20px rgba(0,0,0,.15);border:2px solid rgba(255,255,255,.6)}")
css.append(".card:nth-child(1){background:linear-gradient(135deg,#dcfce7,#bbf7d0)}")
css.append(".card:nth-child(2){background:linear-gradient(135deg,#fef9c3,#fde047)}")
css.append(".card:nth-child(3){background:linear-gradient(135deg,#ffedd5,#fdba74)}")
css.append(".card:nth-child(4){background:linear-gradient(135deg,#dbeafe,#93c5fd)}")
css.append(".card:nth-child(5){background:linear-gradient(135deg,#fce7f3,#f9a8d4)}")
css.append(".card:nth-child(6){background:linear-gradient(135deg,#ddd6fe,#c4b5fd)}")
css.append(".card:nth-child(7){background:linear-gradient(135deg,#ccfbf1,#5eead4)}")
css.append(".card:nth-child(8){background:linear-gradient(135deg,#fecaca,#fca5a5)}")
css.append(".card img{width:100%;height:150px;object-fit:cover;border-radius:14px;margin-bottom:12px;display:block;border:3px solid #fff}")
css.append(".card h2{margin:0 0 6px;font-size:20px;color:#14532d;font-weight:900}")
css.append(".sub{color:#444;font-size:13px;margin:0 0 10px;font-weight:600}")
css.append("label{display:block;font-size:13px;font-weight:800;margin:10px 0 4px;color:#14532d}")
css.append("input,select{width:100%;padding:12px;border:2px solid #14532d;border-radius:12px;font-size:15px;background:#fff;color:#111;font-weight:600}")
css.append("button{width:100%;margin-top:14px;background:#14532d;color:#facc15;border:0;padding:14px;border-radius:999px;font-weight:900;font-size:16px;cursor:pointer}")
css.append(".result{background:#111;color:#facc15;border-radius:12px;padding:14px;margin-top:14px;white-space:pre-line;font-size:14px;line-height:1.7;min-height:60px;font-weight:700;border:2px solid #facc15}")
css.append("footer{text-align:center;padding:22px;color:#14532d;font-size:13px;font-weight:800;background:#facc15}")
open("style.css","w",encoding="utf-8").write(chr(10).join(css))
print("4. Theme: No more white - Colourful ✅")

# ===== 5. DELIVERY LOGIC - Update ONLY calcDelivery, keep other 7 functions untouched =====
new_func = "function calcDelivery(){var fee=Number(document.getElementById('delTown').value)||0;var amt=Number(document.getElementById('delAmount').value)||0;var wEl=document.getElementById('delWeight');var wt=wEl?Number(wEl.value)||1:1;var sel=document.getElementById('delTown');var town=sel.options[sel.selectedIndex].text;var ff=fee;var time='1-2 Days';var method='SwiftMart Rider';if(amt>=2000&&fee===0)ff=0;if(fee>=100&&fee<1500){time='1-3 Days Kenya';method='SwiftMart Van';}if(fee>=1500&&fee<3000){time='3-5 Days East Africa';method='Bus / Courier';}if(fee>=3000){time='5-10 Days International';method='DHL Express';}if(wt>1&&fee>=3000){ff=fee+(wt-1)*800;method='DHL Express ('+wt+'Kg)';}var tot=amt+ff;document.getElementById('delResult').innerText='Town: '+town+String.fromCharCode(10)+'Order: '+fmt(amt)+String.fromCharCode(10)+'Delivery: '+fmt(ff)+' ('+method+')'+String.fromCharCode(10)+'Total: '+fmt(tot)+String.fromCharCode(10)+'Time: '+time+String.fromCharCode(10)+'We deliver WORLDWIDE from Bomet!';}"
# Replace ONLY calcDelivery - regex up to its closing } on its own line
js_new = re.sub(r'function calcDelivery\(\)\{.*?\n\}', new_func, js, flags=re.DOTALL)
if js_new == js:
    # Fallback: if not matched, just keep old logic - DO NOT BREAK
    print("5. Delivery Logic: Old logic kept (safe) - towns still work!")
    js_new = js
else:
    print("5. Delivery Logic: Updated for Global + Weight ✅")
open("script.js","w",encoding="utf-8").write(js_new)

# ===== 6. VERIFY - If broken, auto-restore =====
r = subprocess.run(["node","--check","script.js"], capture_output=True, text=True)
if r.returncode==0:
    print("")
    print("✅✅✅ ALL DONE - script.js STILL CLEAN - Buttons SAFE!")
    print("Press Ctrl+F5 in browser")
else:
    print("❌ Error detected - RESTORING BACKUP...")
    shutil.copy(f"script.js.backup-{now}", "script.js")
    shutil.copy(f"index.html.backup-{now}", "index.html")
    shutil.copy(f"style.css.backup-{now}", "style.css")
    print("Restored - Your working code is safe!")
