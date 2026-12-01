import re
# 1. Add Currency Selector to index.html
html=open('index.html',encoding='utf-8').read()
if 'globalCurrency' not in html:
    currency_box = """<div style="background:#111;color:white;text-align:center;padding:10px;"><label style="font-weight:800;">🌍 YOUR CURRENCY: </label><select id="globalCurrency" onchange="updateAllCurrency()" style="padding:8px 12px;border-radius:999px;border:2px solid #facc15;background:white;color:#111;font-weight:800;font-size:15px;"><option value="KES">🇰🇪 Kenya - KSh</option><option value="USD">🇺🇸 USA - $ USD</option><option value="GBP">🇬🇧 UK - £ GBP</option><option value="EUR">🇪🇺 Europe - € EUR</option><option value="AED">🇦🇪 Dubai - AED</option><option value="CAD">🇨🇦 Canada - C$</option><option value="AUD">🇦🇺 Australia - A$</option><option value="UGX">🇺🇬 Uganda - UGX</option><option value="TZS">🇹🇿 Tanzania - TSh</option><option value="RWF">🇷🇼 Rwanda - RWF</option><option value="ETB">🇪🇹 Ethiopia - ETB</option><option value="ZAR">🇿🇦 South Africa - R</option></select><p style="margin:5px 0 0;font-size:12px;opacity:0.8;">All calculators will show your money automatically</p></div>"""
    html=html.replace('<header>', currency_box + '<header>')
    open('index.html','w',encoding='utf-8').write(html)
    print("index.html - Currency Selector ADDED ✅")
else:
    print("Currency selector already exists")

# 2. Fix script.js - Make fmt() global
js=open('script.js',encoding='utf-8').read()
# Add global currency helper at top if not exists
if 'globalRates' not in js:
    helper = """
// GLOBAL CURRENCY SYSTEM - SwiftMart Worldwide
const globalRates = {KES:1, USD:130, GBP:165, EUR:140, AED:35, CAD:95, AUD:85, UGX:0.035, TZS:0.05, RWF:0.10, ETB:0.95, ZAR:7};
const globalSymbols = {KES:'KSh', USD:'$', GBP:'£', EUR:'€', AED:'AED ', CAD:'C$', AUD:'A$', UGX:'UGX ', TZS:'TSh ', RWF:'RWF ', ETB:'ETB ', ZAR:'R '};
function getCur(){ const el=document.getElementById('globalCurrency'); return el?el.value:'KES'; }
function convertAmt(ksh){
  const cur=getCur(); if(cur==='KES') return '';
  const rate=globalRates[cur]; const sym=globalSymbols[cur];
  if(rate<1){ return ` (= ${sym}${Math.round(ksh/rate).toLocaleString()} ${cur})`; }
  else { return ` (= ${sym}${(ksh/rate).toFixed(2)} ${cur})`; }
}
function updateAllCurrency(){ alert('Currency changed to '+getCur()+'! Now re-calculate any calculator to see your money.'); }
"""
    js = helper + js
    # Make old fmt show both currencies - replace fmt definition
    js = re.sub(r'function fmt\(.*?\{.*?\}', 'function fmt(n){ const base="KSh "+Number(n).toLocaleString(); return base + convertAmt(n); }', js, count=1, flags=re.DOTALL)
    open('script.js','w',encoding='utf-8').write(js)
    print("script.js - ALL Calculators now GLOBAL ✅")
else:
    print("Already global")
print("DONE! Refresh browser!")
