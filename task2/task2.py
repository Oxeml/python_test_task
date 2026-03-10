# The Ellipse Equation
# https://www.cuemath.com/geometry/ellipse/
# https://developer.arm.com/documentation/den0042/0100/Floating-Point/Floating-point-basics-and-the-IEEE-754-standard
# 
# if (h, k) - center coordinates, a and b - are hor and vert radius, semi-axes
# (x, y) - point's coordinates
# formula: (x - h)**2 / a**2 + (y - k)** 2 / b**2
# result interpretation: equals 1 - on the boundary, less than 1 - inside the ellips, more than 1 - outside
# range is rational numbers

import sys

#parsing files, calculation of semi-axes
def parse_files():
    if len(sys.argv) < 3:
        print("Usage: python (py) task2.py <path to the file with center> <path to the file with points to evaluate>")
        return
    
    try:
        # extraction data from file 1, center coordinate and 
        with open(sys.argv[1], 'r') as f1:
            ellipce_data = f1.read().split()
            h, k = float(ellipce_data[0]), float(ellipce_data[1])
            px, py = float(ellipce_data[2]), float(ellipce_data[3])

            # semi-axes calculation:
            a = abs(px - h)
            b = abs(py - k)

        points =  []

        #extraction data from file 2 - random points to evaluate
        with open(sys.argv[2], 'r') as f2:
            for line in f2:
                coords = line.split()
                if coords:
                    points.append((float(coords[0]), float(coords[1])))

            return (h, k, a, b), points
    except Exception:
        return None

def solve():
    data = parse_files()
    if data is None:
        return
    
    (h, k, a, b), points = data
    print(f"Parsed Successfully! Center: ({h},{k}), Radii: a={a}, b={b}")
    print(f"Found {len(points)} points.")

    if a == 0 or b == 0:
        return
    
    for x, y in points:
        res = ((x - h)**2 / a**2) + ((y - k)**2 / b**2)

        if abs(res - 1.0) < 1e-15: #float precision or math.isclose()
            print(0)
        elif res < 1.0:
            print(1)
        else:
            print(2)
    

if __name__ == "__main__":
    solve()