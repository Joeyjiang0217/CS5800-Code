import random
import math

def generate_point_in_circle(radius):
    while True:
        x = random.uniform(-radius, radius)
        y = random.uniform(-radius, radius)
    
        # Check if point is inside circle
        if x*x + y*y <= radius*radius:
            return (x, y)


def main(num=10000000):
    radius = 1.0
    count = 0

    print("Simulation for triangle")
    print("Number of trials: 10,000,000")
    
    for _ in range(num):
        # Generate random point uniformly inside circle using rejection sampling
        x, y = generate_point_in_circle(radius)
        
        # Calculate pc
        pc = math.sqrt(x*x + y*y)
        
        # Calculate pq
        pq = radius - pc
        
        # Check if PC < PQ
        if pc < pq:
            count += 1

    probability = count / num
    print("Number of PC < PQ:", count)
    print(f"Final Estimate: {probability:.6f}")
    print(f"This is approximately {probability*100:.4f}%")
    return probability

main(10000000)