def apply(matrix, vector):
    x, y = vector
    i_hat, j_hat = matrix
    new_x = x * i_hat[0] + y * j_hat[0]
    new_y = x * i_hat[1] + y * j_hat[1]
    return [new_x, new_y]


if __name__ == "__main__":
    shear = [[1, 0], [1, 1]]
    print(apply(shear, [2, 3]))   
    print(apply(shear, [1, 2])) 
    rotate_90 = [[0, 1], [-1, 0]]
    print(apply(rotate_90, [3, 2]))

    print(apply(shear, apply(rotate_90, [1, 0])))  
    print(apply(rotate_90, apply(shear, [1, 0])))