import json
import math

def solver(x, y, w, h, a):
    centers = []
    dx = 1.5 * a
    dy = a * math.sqrt(3)
    half_dy = dy / 2.0
    c = 0
    while True:
        cx = x + c * dx
        if cx - a >= x + w:
            break
        y_offset = -half_dy if (c % 2 == 1) else 0
        r = 0
        while True:
            cy = y + r * dy + y_offset
            if cy - half_dy >= y + h:
                break
            if cy + half_dy > y:
                centers.append((round(cx, 6), round(cy, 6)))
            r += 1
        c += 1
    return centers

with open("Milestone1_input.json", "r") as f:
    data = json.load(f)
final_output = []
for item in data:
    a = item["side"]
    care_areas = item["care_areas"]
    unique_centers = set()
    for area in care_areas:
        x, y, w, h = area[0], area[1], area[2], area[3]
        for pt in solver(x, y, w, h, a):
            unique_centers.add(pt)
    sorted_centers = [list(pt) for pt in sorted(unique_centers)]
    final_output.append(sorted_centers)
print(final_output)
with open("output_milestone_1.json", "w") as ot:
    json.dump(final_output, ot, indent=2)
