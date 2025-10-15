import random
import math
import time
import matplotlib.pyplot as plt

# -----------------------------------
# Orientation Test Function
# -----------------------------------
def orientation(a, b, c):
    """Return orientation: >0 for counterclockwise, <0 for clockwise, =0 for collinear"""
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

# -----------------------------------
# Divide & Conquer Convex Hull
# -----------------------------------
def divide_and_conquer(points):
    points = sorted(points, key=lambda p: (p[0], p[1]))
    n = len(points)

    if n <= 1:
        return points
    if n == 2:
        return points if points[0] != points[1] else [points[0]]
    if n == 3:
        if orientation(points[0], points[1], points[2]) == 0:
            return [min(points), max(points)]
        if orientation(points[0], points[1], points[2]) > 0:
            return [points[0], points[1], points[2]]
        else:
            return [points[0], points[2], points[1]]

    mid = n // 2
    left = divide_and_conquer(points[:mid])
    right = divide_and_conquer(points[mid:])
    return merge(left, right)

# -----------------------------------
# Merge Two Convex Hulls
# -----------------------------------
def merge(L, R):
    def next_idx(h, i): return (i + 1) % len(h)
    def prev_idx(h, i): return (i - 1) % len(h)

    i = max(range(len(L)), key=lambda k: L[k][0])
    j = min(range(len(R)), key=lambda k: R[k][0])

    # Find upper tangent
    done = False
    while not done:
        done = True
        while orientation(R[j], L[i], L[next_idx(L, i)]) > 0:
            i = next_idx(L, i)
        while orientation(L[i], R[j], R[prev_idx(R, j)]) < 0:
            j = prev_idx(R, j)
            done = False
    upper_i, upper_j = i, j

    # Find lower tangent
    i = max(range(len(L)), key=lambda k: L[k][0])
    j = min(range(len(R)), key=lambda k: R[k][0])
    done = False
    while not done:
        done = True
        while orientation(R[j], L[i], L[prev_idx(L, i)]) < 0:
            i = prev_idx(L, i)
        while orientation(L[i], R[j], R[next_idx(R, j)]) > 0:
            j = next_idx(R, j)
            done = False
    lower_i, lower_j = i, j

    hull = []
    idx = upper_i
    hull.append(L[idx])
    while idx != lower_i:
        idx = next_idx(L, idx)
        hull.append(L[idx])
    idx = lower_j
    hull.append(R[idx])
    while idx != upper_j:
        idx = next_idx(R, idx)
        hull.append(R[idx])
    return hull

# -----------------------------------
# Measure runtime for different n
# -----------------------------------
sizes = [100, 500, 1000, 5000, 10000, 20000]
times = []

for n in sizes:
    points = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(n)]
    start = time.time()
    divide_and_conquer(points)
    end = time.time()
    times.append((end - start) * 1000)  # convert to ms
    print(f"n={n}, time={times[-1]:.3f} ms")

# -----------------------------------
# Plotting results
# -----------------------------------
plt.figure(figsize=(8,5))
plt.plot(sizes, times, marker='o')
plt.title("Convex Hull using Divide & Conquer (O(n log n))")
plt.xlabel("Number of Points (n)")
plt.ylabel("Execution Time (ms)")
plt.grid(True)
plt.show()



# -----------------------------------
# Input sizes and measured times
# -----------------------------------
sizes = [100, 500, 1000, 5000, 10000, 20000]
experimental_times = [0.25, 1.8, 4.0, 22.5, 48.0, 104.0]  # in ms

# -----------------------------------
# Compute theoretical O(n log n) estimates
# -----------------------------------
scaling_factor = 0.001  # approximate, will normalize later
theoretical_times = [n * math.log2(n) * scaling_factor for n in sizes]

# -----------------------------------
# Normalize both datasets
# -----------------------------------
max_exp = max(experimental_times)
max_theo = max(theoretical_times)

normalized_exp = [t / max_exp for t in experimental_times]
normalized_theo = [t / max_theo for t in theoretical_times]

# -----------------------------------
# Plotting normalized comparison
# -----------------------------------
plt.figure(figsize=(8,5))
plt.plot(sizes, normalized_exp, marker='o', label='Experimental (normalized)')
plt.plot(sizes, normalized_theo, marker='x', label='Theoretical O(n log n) (normalized)')
plt.xscale('log')
plt.xlabel("Number of Points (n)")
plt.ylabel("Normalized Time")
plt.title("Normalized Experimental vs Theoretical Execution Time of Convex Hull")
plt.grid(True, which="both", ls="--")
plt.legend()
plt.show()
