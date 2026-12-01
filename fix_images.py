html=open('index.html',encoding='utf-8').read()
# List of professional images - one for each calculator in order
imgs=[
"https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80", # 1 Lipa Pole - Phone
"https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=800&q=80", # 2 Discount - Sale
"https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=800&q=80", # 3 Best Deal - Supermarket
"https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80", # 4 Delivery - Truck
"https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800&q=80", # 5 Loan - Money
"https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=800&q=80", # 6 Bulk - Wholesale
"https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=800&q=80", # 7 Currency - Dollars
]
parts=html.split('<div class="card">')
print(f"Found {len(parts)-1} cards")
new_html=parts[0]
for i, part in enumerate(parts[1:]):
    img_url = imgs[i % len(imgs)]
    # Only add if this card doesn't already have an image
    if '<img' not in part[:500]:
        img_tag = f'<img src="{img_url}" style="width:100%;height:150px;object-fit:cover;border-radius:12px;margin-bottom:12px;display:block;">'
        new_html += '<div class="card">' + img_tag + part
    else:
        new_html += '<div class="card">' + part
        print(f"Card {i+1} already has image, skipped")
open('index.html','w',encoding='utf-8').write(new_html)
print("✅ DONE! Images added to ALL cards!")
print("Now refresh browser with Ctrl+F5 (hard refresh)")
