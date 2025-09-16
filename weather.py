import math
a = 1
b = 2
c = 1 
d = b*b - 4*a*c
if d >= 0:
    print(f"roots are {(-b- pow(d,1/2))/2*a} and {(-b+pow(d,1/2))/2*a}")
else:
    print("Imaginaryy roots")
   