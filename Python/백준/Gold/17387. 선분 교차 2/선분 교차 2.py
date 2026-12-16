def sign(x):
  if x > 0:
    return 1
  elif x < 0:
    return -1
  return 0

def get_area(x1, y1, x2, y2, x3, y3):
    return sign(x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3)

x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())

a = get_area(x1, y1, x2, y2, x3, y3) * get_area(x1, y1, x2, y2, x4, y4)
b = get_area(x3, y3, x4, y4, x1, y1) * get_area(x3, y3, x4, y4, x2, y2)

if a == 0 and b == 0:
    f1 = (x1, y1)
    f2 = (x2, y2)
    f3 = (x3, y3)
    f4 = (x4, y4)
    if f1 > f2:
        f1, f2 = f2, f1
    if f3 > f4:
        f3, f4 = f4, f3
    print(1 if f1 <= f4 and f3 <= f2 else 0)
elif a <= 0 and b <= 0:
    print(1)
else:
    print(0)