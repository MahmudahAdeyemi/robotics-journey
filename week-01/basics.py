#Question 3
squares = [num**2 for num in range(1,21) if num %2 ==0]
print(squares) 

#Question 4
def apply_twice(f, x):
    return f(f(x))


result = apply_twice(lambda n: n + 3, 10)
print(result)