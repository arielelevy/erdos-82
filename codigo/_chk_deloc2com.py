import numpy as np, math
from R1_deloc import comunidades
A = comunidades(2048,[0.75],82)
m=2048; h=m//2
print("densidad global      ", A.sum()/(m*(m-1)))
print("densidad bloque 1    ", A[:h,:h].sum()/(h*(h-1)))
print("densidad bloque 2    ", A[h:,h:].sum()/(h*(h-1)))
print("densidad cruce       ", A[:h,h:].sum()/(h*h))
