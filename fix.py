import re
html=open('index.html',encoding='utf-8').read()
new_select=open('new_select.txt',encoding='utf-8').read() if False else """<select id="delTown"><optgroup label="📍 Bomet - HOME"><option value="0">Bomet Town - FREE (Over KSh 2000)</option><option value="100">Sotik - KSh 100</option><option value="100">Mulot - KSh 100</option><option value="150">Litein - KSh 150</option><option value="150">Longisa - KSh 150</option></optgroup><optgroup label="🇰🇪 Rift Valley"><option value="250">Kericho - KSh 250</option><option value="300">Nakuru - KSh 300</option><option value="350">Eldoret - KSh 350</option><option value="300">Narok - KSh 300</option><option value="400">Kitale - KSh 400</option></optgroup><optgroup label="🇰🇪 Nyanza / Western"><option value="300">Kisii - KSh 300</option><option value="350">Kisumu - KSh 350</option><option value="400">Migori - KSh 400</option><option value="450">Kakamega - KSh 450</option><option value="500">Busia - KSh 500</option></optgroup><optgroup label="🇰🇪 Nairobi & Central"><option value="400">Nairobi CBD - KSh 400</option><option value="500">Thika - KSh 500</option><option value="500">Kiambu - KSh 500</option><option value="550">Nyeri - KSh 550</option><option value="600">Nanyuki - KSh 600</option></optgroup><optgroup label="🇰🇪 Coast & Eastern"><option value="600">Mombasa - KSh 600</option><option value="650">Malindi - KSh 650</option><option value="500">Machakos - KSh 500</option><option value="600">Meru - KSh 600</option><option value="700">Garissa - KSh 700</option></optgroup><optgroup label="🌍 East Africa"><option value="1500">Uganda - Kampala - KSh 1,500</option><option value="1800">Tanzania - Dar es Salaam - KSh 1,800</option><option value="1800">Tanzania - Arusha - KSh 1,800</option><option value="2000">Rwanda - Kigali - KSh 2,000</option><option value="2200">Burundi - Bujumbura - KSh 2,200</option><option value="2500">South Sudan - Juba - KSh 2,500</option><option value="2500">Ethiopia - Addis Ababa - KSh 2,500</option></optgroup><optgroup label="🌐 International"><option value="3500">USA - KSh 3,500</option><option value="3500">UK - London - KSh 3,500</option><option value="3500">UAE - Dubai - KSh 3,500</option><option value="4000">Canada - KSh 4,000</option><option value="4000">Australia - KSh 4,000</option><option value="4000">Germany / Europe - KSh 4,000</option><option value="5000">Other Countries - KSh 5,000</option></optgroup></select>"""
html=re.sub(r'<select id="delTown">.*?</select>', new_select, html, flags=re.DOTALL)
open('index.html','w',encoding='utf-8').write(html)
print("index.html FIXED ✅")
js=open('script.js',encoding='utf-8').read()
new_func="""function calcDelivery(){
  const fee=+document.getElementById('delTown').value;
  const amt=+document.getElementById('delAmount').value;
  const town=document.getElementById('delTown').options[document.getElementById('delTown').selectedIndex].text;
  let finalFee=fee; let time="1-2 Days";
  if(amt>=2000 && fee===0) finalFee=0;
  if(fee>=1500 && fee<3000) time="3-5 Days (East Africa)";
  if(fee>=3500) time="5-10 Days (International - DHL)";
  if(fee>=100 && fee<1500) time="1-3 Days (Kenya)";
  document.getElementById('delResult').innerText = `Town / Country: ${town}\\nOrder: ${fmt(amt)}\\nDelivery Fee: ${fmt(finalFee)}\\nTotal to Pay: ${fmt(amt+finalFee)}\\nDelivery Time: ${time}\\n\\n📦 We deliver WORLDWIDE from Bomet, Kenya!`;
}"""
js=re.sub(r'function calcDelivery\\(\\)\\{.*?^\\}', new_func, js, flags=re.DOTALL|re.MULTILINE)
open('script.js','w',encoding='utf-8').write(js)
print("script.js FIXED ✅")
