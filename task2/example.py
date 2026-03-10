#precision in float math
import math

a = 0.1 + 0.2
b = 0.3

print(a == b)
print(a)
print(abs(a - b) < 1e-15)

# with math.inclose
if math.isclose(a, b, abs_tol=1e-15):
    print("tolerance value used")