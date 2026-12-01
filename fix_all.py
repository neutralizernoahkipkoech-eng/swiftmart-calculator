# === STEP 1: Backup broken files ===
Copy-Item index.html index-broken.html -ErrorAction SilentlyContinue
Copy-Item script.js script-broken.js -ErrorAction SilentlyContinue
Write-Host "Backup done ✅"

# === STEP 2: Write CLEAN script.js that WORKS for ALL calculators ===
$cleanJS = @"
const globalRates = {KES:1, USD:130, GBP:165, EUR:140, AED:35, CAD:95, AUD:85, UGX:0.035, TZS:0.05, RWF:0.10, ETB:0.95, ZAR:7};
const globalSymbols = {KES:'KSh', USD:'\$', GBP:'£', EUR:'€', AED:'AED ', CAD:'C\$', AUD:'A\$', UGX:'UGX ', TZS:'TSh ', RWF:'RWF ', ETB:'ETB ', ZAR:'R '};
function getCur(){ const el=document.getElementById('globalCurrency'); return el?el.value:'KES'; }
function convertAmt(ksh){ const cur=getCur(); if(cur==='KES') return ''; const rate=globalRates[cur]; const sym=globalSymbols[cur]; if(rate<1){ return ' (= '+sym+Math.round(ksh/rate).toLocaleString()+' '+cur+')'; } else { return ' (= '+sym+(ksh/rate).toFixed(2)+' '+cur+')'; } }
function fmt(n){ return 'KSh '+Number(n).toLocaleString() + convertAmt(n); }
function updateAllCurrency(){ alert('Currency changed to '+getCur()+'! Re-calculate to see your money.'); }

function calcLipa(){
  const price=+document.getElementById('lipaPrice').value||0;
  const dep=+document.getElementById('lipaDeposit').value||0;
  const months=+document.getElementById('lipaMonths').value||1;
  const bal=price-dep; const monthly=bal/months;
  document.getElementById('lipaResult').innerText = 'Price: '+fmt(price)+'\\nDeposit: '+fmt(dep)+'\\nBalance: '+fmt(bal)+'\\nPay '+fmt(Math.round(monthly))+' per month for '+months+' months\\n\\nPay Deposit via M-Pesa to SwiftMart!';
}
function calcDiscount(){
  const orig=+document.getElementById('discOrig').value||0;
  const perc=+document.getElementById('discPerc').value||0;
  const save=orig*perc/100; const pay=orig-save;
  document.getElementById('discResult').innerText = 'You Save: '+fmt(Math.round(save))+'\\nYou Pay Only: '+fmt(Math.round(pay))+' ('+perc+'% OFF!)';
}
function calcBestDeal(){
  const p1=document.getElementById('prod1'); const p2=document.getElementById('prod2');
  if(!p1 || !p2){ document.getElementById('bestResult').innerText='Please select 2 products'; return; }
  const a=p1.value.split('|'); const b=p2.value.split('|');
  const price1=+a[0], w1=+a[1], name1=a[2];
  const price2=+b[0], w2=+b[1], name2=b[2];
  const per1=price1/w1, per2=price2/w2;
  const winner=per1<per2?name1:name2;
  const save=Math.abs(per1-per2)*Math.min(w1,w2);
  document.getElementById('bestResult').innerText = name1+': '+fmt(price1)+' = '+fmt(Math.round(per1))+' per Kg/L\\n'+name2+': '+fmt(price2)+' = '+fmt(Math.round(per2))+' per Kg/L\\n\\nWINNER: '+winner+' is CHEAPER!\\nYou SAVE '+fmt(Math.round(save));
}
function calcDelivery(){
  const fee=+document.getElementById('delTown').value||0;
  const amt=+document.getElementById('delAmount').value||0;
  const sel=document.getElementById('delTown');
  const town=sel.options[sel.selectedIndex].text;
  let finalFee=fee; let time='1-2 Days';
  if(amt>=2000 && fee===0) finalFee=0;
  if(fee>=1500 && fee<3000) time='3-5 Days (East Africa)';
  if(fee>=3500) time='5-10 Days (International - DHL)';
  if(fee>=100 && fee<1500) time='1-3 Days (Kenya)';
  const total=amt+finalFee;
  document.getElementById('delResult').innerText = 'Town: '+town+'\\nOrder: '+fmt(amt)+'\\nDelivery: '+fmt(finalFee)+'\\nTotal: '+fmt(total)+'\\nTime: '+time;
}
function calcLoan(){
  const amt=+document.getElementById('loanAmt').value||0;
  const months=+document.getElementById('loanMonths').value||1;
  const rate=+document.getElementById('loanRate').value||10;
  const interest=amt*rate/100*months;
  const total=amt+interest; const monthly=total/months;
  document.getElementById('loanResult').innerText = 'Loan: '+fmt(amt)+'\\nInterest: '+fmt(Math.round(interest))+'\\nTotal to Pay Back: '+fmt(Math.round(total))+'\\nMonthly: '+fmt(Math.round(monthly));
}
function calcBulk(){
  const price=+document.getElementById('bulkPrice').value||0;
  const qty=+document.getElementById('bulkQty').value||0;
  const disc=+document.getElementById('bulkDisc').value||0;
  const total=price*qty; const save=total*disc/100; const pay=total-save;
  document.getElementById('bulkResult').innerText = 'Total: '+fmt(total)+'\\nBulk Discount: '+fmt(Math.round(save))+'\\nYou Pay: '+fmt(Math.round(pay))+'\\nYou Save: '+fmt(Math.round(save));
}
function calcCurrency(){
  const amt=+document.getElementById('curAmt').value||0;
  const from=document.getElementById('curFrom').value;
  const to=document.getElementById('curTo').value;
  const inKsh = from==='KES' ? amt : amt*globalRates[from];
  const result = to==='KES' ? inKsh : inKsh/globalRates[to];
  const sym=globalSymbols[to]||to;
  document.getElementById('curResult').innerText = amt+' '+from+' = '+sym+result.toLocaleString(undefined,{maximumFractionDigits:2})+' '+to;
}
"@
$cleanJS | Out-File -Encoding utf8 script.js
Write-Host "script.js REBUILT ✅ - All 7 calculators restored!"

# === STEP 3: Check if index.html is broken - count cards ===
$html=Get-Content index.html -Raw
$cardCount=([regex]::Matches($html,'class=\"card\"')).Count
Write-Host "Cards found: $cardCount"
Write-Host "If cards = 0, your index.html is broken - tell me and I will rebuild it too!"
Write-Host "DONE! Now press Ctrl+F5 in browser and test!"
