def apply(matrix, vector):
    x, y = vector
    i_hat, j_hat = matrix
    new_x = x * i_hat[0] + y * j_hat[0]
    new_y = x * i_hat[1] + y * j_hat[1]
    return [new_x, new_y]
def multiply(A, B):
    new_i_hat = apply(A, B[0])  
    new_j_hat = apply(A, B[1])  
    return [new_i_hat, new_j_hat]


if __name__ == "__main__":
    shear = [[1, 0], [1, 1]]
    print(apply(shear, [2, 3]))   
    print(apply(shear, [1, 2])) 
    rotate_90 = [[0, 1], [-1, 0]]
    print(apply(rotate_90, [3, 2]))

    print(apply(shear, apply(rotate_90, [1, 0])))  
    print(apply(rotate_90, apply(shear, [1, 0])))
    print(multiply(shear, rotate_90))   
    combined = multiply(shear, rotate_90)
    print(apply(combined, [1, 0]))
    print(multiply(rotate_90, shear))
    rotate_180 = multiply(rotate_90, rotate_90)
    rotate_360 = multiply(rotate_180, rotate_180)
    print(rotate_180)
    print(rotate_360)