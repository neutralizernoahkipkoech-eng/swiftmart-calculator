html = open("index.html", encoding="utf-8").read()
import re
# Find all div classes
classes = re.findall(r'class="([^"]+)"', html)
print("All classes in your file:")
for c in sorted(set(classes)):
    print(" -", c)
print("")
# Find all ids
ids = re.findall(r'id="([^"]+)"', html)
print("All IDs:")
for i in ids:
    print(" -", i)
print("")
# Show a small part around first calculator
idx = html.find("Lipa")
print("--- Around Lipa ---")
print(html[max(0,idx-300):idx+500])
