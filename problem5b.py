import random
import math

def generate_point_in_triangle(v0, v1, v2):
    r1 = random.random()
    r2 = random.random()
    
    # Ensure point is inside triangle
    # Using "Fold-Over" Trick
    if r1 + r2 > 1:
        r1 = 1 - r1
        r2 = 1 - r2
    r3 = 1 - r1 - r2
    
    # Barycentric coordinates to Cartesian
    x = r1 * v0[0] + r2 * v1[0] + r3 * v2[0]
    y = r1 * v0[1] + r2 * v1[1] + r3 * v2[1]
    
    return (x, y)

def distance_point_to_segment(px, py, ax, ay, bx, by):
    """
    Calculate minimum distance from point (px, py) to line segment from (ax, ay) to (bx, by)
    """
    # Vector from a to b
    abx = bx - ax
    aby = by - ay
    
    # Vector from a to p
    apx = px - ax
    apy = py - ay
    
    # Squared length of ab
    ab_squared = abx * abx + aby * aby
    
    # Project p onto line ab
    # rate_ap_to_ab = |ap|cos(theta) / |ab|
    # ap * ab = |ap||ab|cos(theta)
    # rate_ap_to_ab = (|ap|cos(theta)*|ab|) / |ab|^2
    # => rate_ap_to_ab = (ap * ab) / |ab|^2
    rate_ap_to_ab = (apx * abx + apy * aby) / ab_squared
    
    # Closest point on segment
    closest_x = ax + rate_ap_to_ab * abx
    closest_y = ay + rate_ap_to_ab * aby

    # Distance to closest point
    dx = px - closest_x
    dy = py - closest_y
    
    return math.sqrt(dx * dx + dy * dy)

def distance_to_center(x, y):
    return math.sqrt(x**2 + y**2)

def main(num=10000000):

    side = 2.0
    height = math.sqrt(3)
    
    # Vertices of equilateral triangle centered at origin
    v0 = (0, 2 * height / 3)  # Top vertex
    v1 = (-side / 2, -height / 3)  # Bottom left
    v2 = (side / 2, -height / 3)  # Bottom right
    
    # Center is at (0, 0) by construction

    print("Simulation for triangle")
    print("Number of trials: 10,000,000")
    
    count = 0

    for _ in range(num):
        # Generate random point inside triangle
        px, py = generate_point_in_triangle(v0, v1, v2)
        
        # Calculate PC (distance to center at origin)
        pc = distance_to_center(px, py)
        
        # Calculate PQ (distance to closest perimeter point)
        # Check all three sides
        d1 = distance_point_to_segment(px, py, v0[0], v0[1], v1[0], v1[1])
        d2 = distance_point_to_segment(px, py, v1[0], v1[1], v2[0], v2[1])
        d3 = distance_point_to_segment(px, py, v2[0], v2[1], v0[0], v0[1])
        
        pq = min(d1, d2, d3)
        
        # Check if PC < PQ
        if pc < pq:
            count += 1
    
    probability = count / num
    print("Number of PC < PQ:", count)
    print(f"Final Estimate: {probability:.6f}")
    print(f"This is approximately {probability*100:.4f}%")
    return 0

main(10000000)

