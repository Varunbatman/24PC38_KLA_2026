from dataclasses import dataclass , field
import json
import math

result=[] 
def solver(x, y, w, h, a):
  centers = []
  dx = 1.5 * a
  dy = a * math.sqrt(3)
  cols = math.floor(w / dx) + 1
  rows = math.ceil(h / dy)
  for c in range(cols + 1):
    cx = x + c * dx
    if cx - (a / 2) >= x + w:
      break
    y_offset = (dy / 2) if (c % 2 == 1) else 0
    for r in range(rows + 1):
      cy = y + r * dy + y_offset
      if cy - (dy / 2) >= y + h:
        break
      centers.append((cx, cy))
with open("Milestone1_input.json","r") as f:
    data=json.load(f)
n=len(data)
result=[]
for i in range(n):
    a=data[i]["side"]    
    l=data[i]["care_areas"]
    for j in l :
        x=j[0]
        y=j[1]
        w=j[2]
        h=j[3]
        solver(x,y,w,h,a)
