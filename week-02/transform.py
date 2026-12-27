from matrix import apply
rotate_90 = [[0, 1], [-1, 0]]
rotated_points = []
with open("week-02/rotated.txt") as f:
    for line in f:
        parts = line.split(",")
        point = [float(parts[0]),float(parts[1])]
        rotated = apply(rotate_90, point)
        rotated_points.append(rotated)
        print(rotated)
    
with open("week-02/rotated.txt","w") as f:
    for point in rotated_points:
        f.write(f"{point[0]},{point[1]}\n")