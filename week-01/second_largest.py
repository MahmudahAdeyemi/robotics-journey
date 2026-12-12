def second_largest(nums):
    largest = float("-inf")
    second = float("-inf")
    for num in nums:
        if(num > largest):
            second = largest
            largest = num
        elif largest > num > second:
            second = num
    if second == float("-inf"):
        return None
    return second

    

print(second_largest([5,5,5]))
