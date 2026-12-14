import json
import os
import sys
budget =  json.load(open("budget.json"))
limit_image = budget["max_image_kb"]
limit_total = budget["max_total_kb"]
rows, problems, total = [], [], 0.0
for folder, _, files in os.walk("site"):
  for name in sorted(files):
    path = os.path.join(folder, name)
    kb = os.path.getsize(path) / 1024
    total += kb
    if name.lower().endswith((".jpg", ".png", ".webp")):
      over = kb > limit_image
      rows.append((path, kb, over))
      if over:
        problems.append(f"{path} is {kb:.0f} KB, over the {limit_image} KB image limit")
if total > limit_total:
  problems.append(f"the site is {total:.0f} KB in total, over the {limit_total} KB limit")
with open("report.md", "w") as f:
  f.write("### Page weight report\n\n")
  f.write("| Image | Size | Status |\n|---|---|---|\n")
  for path, kb, over in sorted(rows, key=lambda r: -r[1]):
    f.write(f"| {path} | {kb:.0f} KB | {'OVER' if over else 'ok'} |\n")
  f.write(f"\nTotal: {total:.0f} KB of {limit_total} KB\n")
  for p in problems:
    f.write(f"\n- {p}\n")
  if not problems:
    f.write("\nWithin budget.\n")
for p in problems:
  print(p)
print(f"{len(rows)} images, {total:.0f} KB in total")
sys.exit(1 if problems else 0)
