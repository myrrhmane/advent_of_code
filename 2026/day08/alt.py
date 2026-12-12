# Tn = (n(n+1)/2)
# Tn = (n^2 + n)/2
# n^2 + n - 2Tn = 0

import cmath

index = 5
while True:
    c = index * -1
    b = 1
    a = 1
    d =  -(4 * c)
    ans1 = (-b-cmath.sqrt(d))/(2)
    ans2 = (-b + cmath.sqrt(d))/(2)
    print(index, ans1, ans2)
    index += 1
    input()