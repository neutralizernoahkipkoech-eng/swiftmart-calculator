import re
html=open('index.html',encoding='utf-8').read()

# 1. Add Images to ALL Calculator Cards - Add image style
# We add images by inserting <img> after each <div class="card">
images = {
  'Lipa Pole': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80',
  'Discount': 'https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=800&q=80',
  'Delivery': 'https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80',
  'Loan': 'https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800&q=80',
  'Bulk': 'https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=800&q=80',
  'Currency': 'https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=800&q=80',
  'Best Deal': 'https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=800&q=80',
}
# Simple: Add a top banner image before each card title if not already there
# We will replace Best Deal card completely
new_best_deal = """<div class="card">
<img src="https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=800&q=80" style="width:100%;height:140px;object-fit:cover;border-radius:12px;margin-bottom:10px;">
<h2>4. 🛒 Compare Real Products - Which Is Cheaper?</h2>
<p class="sub">Pick any 2 products from SwiftMart - we tell you which saves you money!</p>
<label>Product 1 - Choose Item
<select id="prod1">
<option value="240|2|Jogoo Maize Flour 2kg">🌽 Jogoo Maize Flour 2kg - KSh 240</option>
<option value="230|2|Soko Maize Flour 2kg">🌽 Soko Maize Flour 2kg - KSh 230</option>
<option value="170|1|Kabras Sugar 1kg">🍚 Kabras Sugar 1kg - KSh 170</option>
<option value="330|2|Kabras Sugar 2kg">🍚 Kabras Sugar 2kg - KSh 330</option>
<option value="580|2|Fresh Fri Cooking Oil 2L">🛢️ Fresh Fri Oil 2L - KSh 580</option>
<option value="320|1|Fresh Fri Cooking Oil 1L">🛢️ Fresh Fri Oil 1L - KSh 320</option>
<option value="750|5|Pishori Rice 5kg">🍚 Pishori Rice 5kg - KSh 750</option>
<option value="160|1|Pishori Rice 1kg">🍚 Pishori Rice 1kg - KSh 160</option>
<option value="450|2|Exe Wheat Flour 2kg">🍞 Exe Wheat Flour 2kg - KSh 450</option>
<option value="120|1|Exe Wheat Flour 500g">🍞 Exe Wheat Flour 500g - KSh 120</option>
</select></label>
<label>Product 2 - Choose Item To Compare
<select id="prod2">
<option value="230|2|Soko Maize Flour 2kg">🌽 Soko Maize Flour 2kg - KSh 230</option>
<option value="240|2|Jogoo Maize Flour 2kg">🌽 Jogoo Maize Flour 2kg - KSh 240</option>
<option value="170|1|Kabras Sugar 1kg">🍚 Kabras Sugar 1kg - KSh 170</option>
<option value="330|2|Kabras Sugar 2kg">🍚 Kabras Sugar 2kg - KSh 330</option>
<option value="580|2|Fresh Fri Cooking Oil 2L">🛢️ Fresh Fri Oil 2L - KSh 580</option>
<option value="320|1|Fresh Fri Cooking Oil 1L">🛢️ Fresh Fri Oil 1L - KSh 320</option>
<option value="750|5|Pishori Rice 5kg">🍚 Pishori Rice 5kg - KSh 750</option>
<option value="160|1|Pishori Rice 1kg">🍚 Pishori Rice 1kg - KSh 160</option>
<option value="450|2|Exe Wheat Flour 2kg">🍞 Exe Wheat Flour 2kg - KSh 450</option>
</select></label>
<button onclick="calcBestDeal()">Which Is Cheaper? 🛒</button>
<div id="bestResult" class="result">Pick 2 products to compare...</div>
</div>"""

# Replace old Best Deal card (find card containing Best Deal)
html = re.sub(r'<div class="card">.*?Best Deal Calculator.*?</div>\s*</div>', new_best_deal, html, flags=re.DOTALL, count=1)
# Fallback: if not matched, try simpler
if 'Compare Real Products' not in html:
    # Find any card with Pack A
    html = re.sub(r'<div class="card">.*?Pack A.*?</div>', new_best_deal, html, flags=re.DOTALL, count=1)

# 2. Add images to other cards - insert image after <div class="card"> for first 6 cards if no img
# We add a generic image injection: add style for card img
if 'card-img' not in html:
    html = html.replace('</style>', '.card img{width:100%;height:130px;object-fit:cover;border-radius:12px;margin-bottom:10px;} </style>')

open('index.html','w',encoding='utf-8').write(html)
print("index.html - Best Deal REPLACED with Real Products ✅")

# 3. Fix script.js for new Best Deal
js=open('script.js',encoding='utf-8').read()
new_best_func = """function calcBestDeal(){
  const p1=document.getElementById('prod1').value.split('|');
  const p2=document.getElementById('prod2').value.split('|');
  const price1=+p1[0], w1=+p1[1], name1=p1[2];
  const price2=+p2[0], w2=+p2[1], name2=p2[2];
  const per1=price1/w1, per2=price2/w2;
  let winner = per1<per2 ? name1 : name2;
  let save = Math.abs(per1-per2)*Math.min(w1,w2);
  document.getElementById('bestResult').innerText = `🛒 ${name1}: ${fmt(price1)} = ${fmt(Math.round(per1))} per Kg/L\\n🛒 ${name2}: ${fmt(price2)} = ${fmt(Math.round(per2))} per Kg/L\\n\\n🏆 WINNER: ${winner} is CHEAPER!\\n💰 You SAVE ${fmt(Math.round(save))} if you buy ${winner}!\\n\\n👉 Add to Cart on SwiftMart!`;
}"""
# Replace old calcBestDeal if exists
if 'calcBestDeal' in js:
    js=re.sub(r'function calcBestDeal.*?^\\}', new_best_func, js, flags=re.DOTALL|re.MULTILINE)
else:
    js += "\\n" + new_best_func
open('script.js','w',encoding='utf-8').write(js)
print("script.js - New Compare Logic ✅")
print("DONE! Refresh!")
