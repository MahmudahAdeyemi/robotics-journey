# Q1
def print_readings(readings):
    for i, reading in enumerate(readings):
        print(f"{i}: {reading}")

# Q2
def make_points(xs, ys):
    return(list(zip(xs,ys)))

#Q4
def last_three(nums):
    return(nums[-3:])

#Q5
def reverse(nums):
    return(nums[-1::-1])

#6
def unique_ids(nums):
    return(sorted(set(nums)))

#Q7
def sort_by_battery(robots):
    return(sorted(robots, key=lambda robot : robot[1]))

#Q8
def dict_mapping(names):
    return {name: len(name) for name in names}
    
#Q9
def average(nums):
    if not nums:
        return None
    return sum(nums)/len(nums)

#Q10
def battery_status(level):
    if level < 0 or level >100:
        raise ValueError("Invalid levl")
    if level < 20:
        return "LOW"
    if level < 80:
        return "OK"
    return "FULL"
if __name__ == "__main__":
    print_readings([12.5, 13.1, 11.8])
    print(make_points([1, 2, 3], [4, 5]))
    # Q3
    a, b = 5, 9
    a, b = b, a
    print(a, b) 
    print(last_three([1, 2, 3, 4, 5]))
    print(reverse([1, 2, 3, 4, 5]))
    print(unique_ids([3, 1, 3, 2, 1]))
    print(sort_by_battery([("R1", 80), ("R2", 15), ("R3", 50)]))
    print(dict_mapping(["rover", "arm", "drone"]))
    print(average([2, 4, 6]))
    print(battery_status(20) )   # "OK"
    print(battery_status(80) )   # "FULL"
    try:
        battery_status(150)
    except ValueError as e:
        print("Error caught:", e) 
