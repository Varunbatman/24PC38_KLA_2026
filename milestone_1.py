import json
import math
from shapely.geometry import Polygon, box

def makehex(cx, cy, a):
    return Polygon([(
            cx + a * math.cos(math.radians(60 * i)),
            cy + a * math.sin(math.radians(60 * i)),
        )
        for i in range(6)
    ])
def solver(x, y, w, h, a, coverage_target, used_indices):
    dx = 1.5 * a
    dy = a * math.sqrt(3)
    half_dy = dy / 2.0
    care_box = box(x, y, x + w, y + h)
    target_area = care_box.area * (coverage_target / 100.0)
    covered_area = 0.0
    candidates = []
    c_start = math.floor((x - a) / dx)
    c_end = math.ceil((x + w + a) / dx)
    for c in range(c_start, c_end + 1):
        cx = c * dx
        y_offset = -half_dy if (c % 2 != 0) else 0.0
        r_start = math.floor((y - half_dy - y_offset) / dy)
        r_end = math.ceil((y + h + half_dy - y_offset) / dy)
        for r in range(r_start, r_end + 1):
            cy = r * dy + y_offset
            hex_poly = makehex(cx, cy, a)
            if hex_poly.intersects(care_box):
                overlap = hex_poly.intersection(care_box).area
                if overlap > 0:
                    if (c, r) in used_indices:
                        covered_area += overlap
                    else:
                        candidates.append((overlap, c, r, cx, cy))
    candidates.sort(key=lambda item: item[0], reverse=True)
    centers = []
    for overlap, c, r, cx, cy in candidates:
        if covered_area >= target_area:
            break
        used_indices.add((c, r))
        covered_area += overlap
        centers.append((round(cx, 6), round(cy, 6)))
    return centers
with open("Milestone1_input.json", "r") as f:
    data = json.load(f)
final_output = []
for item in data:
    a = item["side"]
    care_areas = item["care_areas"]
    coverage_target = item.get("coverage_target", 100)
    unique_centers = set()
    used_indices = set()  
    for area in care_areas:
        x, y, w, h = area[0], area[1], area[2], area[3]
        for pt in solver(x, y, w, h, a, coverage_target, used_indices):
            unique_centers.add(pt)
    sorted_centers = [list(pt) for pt in sorted(unique_centers)]
    final_output.append(sorted_centers)
print(final_output)
with open("output_milestone_1.json", "w") as ot:
    json.dump(final_output, ot, indent=2)
