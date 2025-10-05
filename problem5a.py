import random
import math

def distance_to_center(x, y):
    return math.sqrt(x**2 + y**2)

def distance_to_edge(x, y, edge_length=2):
    mid = edge_length / 2
    # Distance to each side (perpendicular distance)
    dist_to_top = mid - y                  # distance to top edge
    dist_to_bottom = abs(-mid - y)   # distance to bottom edge
    dist_to_right = mid - x                # distance to right edge
    dist_to_left = abs(-mid - x)     # distance to left edge

    return min(dist_to_top, dist_to_bottom, dist_to_right, dist_to_left)

def main(num=10000000):
    count = 0

    print("Simulation for square")
    print("Number of trials: 10,000,000")
    for _ in range(num):
        # Generate random point uniformly in square [-1, 1] x [-1, 1]
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        # Calculate PC (distance to center)
        pc = distance_to_center(x, y)

        # Calculate PQ (distance to closest edge point)
        pq = distance_to_edge(x, y, edge_length=2)
        
        # Check if PC < PQ
        if pc < pq:
            count += 1

    probability = count / num

    print("Number of PC < PQ:", count)
    print(f"Final Estimate: {probability:.6f}")
    print(f"This is approximately {probability*100:.4f}%")
    return 0

main(10000000)

