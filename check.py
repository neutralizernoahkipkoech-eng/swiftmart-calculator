html = open("index.html", encoding="utf-8", errors="ignore").read()
print("OLD HTML length:", len(html))
print("First 500 chars:")
print(html[:500])
