def f(x,y):
    if x**2 + y**2 > 1 and x**2 + y**2 < 4:
        return True
    else:
        return False
x1=float(input())
y1=float(input())
print(f(x1,y1))