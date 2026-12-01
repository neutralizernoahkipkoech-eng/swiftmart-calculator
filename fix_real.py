import re
html = open("index.html", encoding="utf-8").read()
print("Before cards:", html.count("card"))

# 1. ADD IMAGES - Use regex, not split (works even with hidden spaces)
imgs = [
 "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80",
 "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=800&q=80",
 "https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=800&q=80",
 "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80",
 "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800&q=80",
 "https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=800&q=80",
 "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=800&q=80",
]
# Find all card openings
pattern = re.compile(r'(<div class="card"[^>]*>)')
parts = pattern.split(html)
# parts = [before, card1_open, content1, card2_open, content2...]
new_html = parts[0]
img_idx = 0
for i in range(1, len(parts), 2):
    opening = parts[i]
    content = parts[i+1] if i+1 < len(parts) else ""
    if "<img" not in content[:600]:
        img_tag = f'<img src="{imgs[img_idx % len(imgs)]}" style="width:100%;height:150px;object-fit:cover;border-radius:12px;margin-bottom:12px;display:block;">'
        new_html += opening + img_tag + content
        print(f"Image added to card {img_idx+1}")
    else:
        new_html += opening + content
        print(f"Card {img_idx+1} already has image")
    img_idx += 1
open("index.html","w",encoding="utf-8").write(new_html)
print("IMAGES DONE ✅")

# 2. WRITE script.js WITH YOUR REAL IDs
js_lines = []
js_lines.append("const globalRates={KES:1,USD:130,GBP:165,EUR:140,AED:35,CAD:95,AUD:85,UGX:0.035,TZS:0.05,RWF:0.10,ETB:0.95,ZAR:7};")
js_lines.append("const globalSymbols={KES:'KSh',USD:'$',GBP:'£',EUR:'€',AED:'AED ',CAD:'C$',AUD:'A$',UGX:'UGX ',TZS:'TSh ',RWF:'RWF ',ETB:'ETB ',ZAR:'R '};")
js_lines.append("function getCur(){var e=document.getElementById('globalCurrency');return e?e.value:'KES';}")
js_lines.append("function convertAmt(k){var c=getCur();if(c==='KES')return '';var r=globalRates[c];var s=globalSymbols[c];if(r<1)return ' (= '+s+Math.round(k/r).toLocaleString()+' '+c+')';return ' (= '+s+(k/r).toFixed(2)+' '+c+')';}")
js_lines.append("function fmt(n){return 'KSh '+Number(n).toLocaleString()+convertAmt(n);}")
js_lines.append("function updateAllCurrency(){alert('Currency changed to '+getCur()+'! Re-calculate to see your money.');}")
# Lipa - YOUR IDs: lpPrice, lpDeposit, lpMonths, lpResult
js_lines.append("function calcLipa(){var p=+document.getElementById('lpPrice').value||0;var d=+document.getElementById('lpDeposit').value||0;var m=+document.getElementById('lpMonths').value||1;var b=p-d;var mo=b/m;document.getElementById('lpResult').innerText='Price: '+fmt(p)+'\\nDeposit: '+fmt(d)+'\\nBalance: '+fmt(b)+'\\nPay '+fmt(Math.round(mo))+' per month for '+m+' months';}")
# Also support old name if button calls calcLipaPole
js_lines.append("function calcLipaPole(){calcLipa();}")
# Delivery - delTown, delAmount, delResult
js_lines.append("function calcDelivery(){var fee=+document.getElementById('delTown').value||0;var amt=+document.getElementById('delAmount').value||0;var sel=document.getElementById('delTown');var town=sel.options[sel.selectedIndex].text;var ff=fee;var time='1-2 Days';if(amt>=2000&&fee===0)ff=0;if(fee>=1500&&fee<3000)time='3-5 Days East Africa';if(fee>=3500)time='5-10 Days International DHL';if(fee>=100&&fee<1500)time='1-3 Days Kenya';var tot=amt+ff;document.getElementById('delResult').innerText='Town: '+town+'\\nOrder: '+fmt(amt)+'\\nDelivery: '+fmt(ff)+'\\nTotal: '+fmt(tot)+'\\nTime: '+time;}")
# Loan - loanAmt, loanInt, loanMonths, loanResult
js_lines.append("function calcLoan(){var a=+document.getElementById('loanAmt').value||0;var m=+document.getElementById('loanMonths').value||1;var r=+document.getElementById('loanInt').value||10;var intr=a*r/100*m;var tot=a+intr;var mo=tot/m;document.getElementById('loanResult').innerText='Loan: '+fmt(a)+'\\nInterest: '+fmt(Math.round(intr))+'\\nTotal: '+fmt(Math.round(tot))+'\\nMonthly: '+fmt(Math.round(mo));}")
# Best Deal - aPrice, aKg, bPrice, bKg, dealResult - NOW WITH REAL PRODUCTS helper
js_lines.append("function setProduct(which, val){var p=val.split('|');if(which===1){document.getElementById('aPrice').value=p[0];document.getElementById('aKg').value=p[1];}else{document.getElementById('bPrice').value=p[0];document.getElementById('bKg').value=p[1];}}")
js_lines.append("function calcDeal(){var pr1=+document.getElementById('aPrice').value||0;var w1=+document.getElementById('aKg').value||1;var pr2=+document.getElementById('bPrice').value||0;var w2=+document.getElementById('bKg').value||1;var per1=pr1/w1,per2=pr2/w2;var win=per1<per2?'Product A':'Product B';var save=Math.abs(per1-per2)*Math.min(w1,w2);document.getElementById('dealResult').innerText='A: '+fmt(pr1)+' = '+fmt(Math.round(per1))+' per Kg/L\\nB: '+fmt(pr2)+' = '+fmt(Math.round(per2))+' per Kg/L\\n\\nWINNER: '+win+' CHEAPER! Save '+fmt(Math.round(save));}")
js_lines.append("function calcBestDeal(){calcDeal();}")
# M-Pesa - mpesaAmt, mpesaResult
js_lines.append("function calcMpesa(){var a=+document.getElementById('mpesaAmt').value||0;var fee=0;if(a<=100)fee=0;else if(a<=500)fee=7;else if(a<=1000)fee=13;else if(a<=5000)fee=29;else if(a<=10000)fee=51;else fee=103;document.getElementById('mpesaResult').innerText='Send: '+fmt(a)+'\\nM-Pesa Fee: '+fmt(fee)+'\\nTotal Cost: '+fmt(a+fee);}")
# Budget / Salary - sal, budgetResult
js_lines.append("function calcBudget(){var s=+document.getElementById('sal').value||0;var rent=s*0.30;var food=s*0.30;var save=s*0.20;var other=s*0.20;document.getElementById('budgetResult').innerText='Salary: '+fmt(s)+'\\nRent (30%): '+fmt(Math.round(rent))+'\\nFood (30%): '+fmt(Math.round(food))+'\\nSavings (20%): '+fmt(Math.round(save))+'\\nOther (20%): '+fmt(Math.round(other));}")
open("script.js","w",encoding="utf-8").write("\\n".join(js_lines))
print("script.js REBUILT with YOUR REAL IDs ✅")
print("DONE! Press Ctrl+F5")
