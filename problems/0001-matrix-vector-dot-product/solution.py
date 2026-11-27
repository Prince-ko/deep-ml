import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    a_num = np.array(a)
    b_num = np.array(b)

    a_shape = a_num.shape
    b_shape = b_num.shape

    if a_shape[1] != b_shape[0]:
        return -1
    # a_num = np.array(a)
    # b_num = np.array(b)

    c_num = a_num.dot(b_num)

    return c_num
    
    # return a_num
    # print(a_num)

a = [[1, 2], [2, 4]]
b = [1, 2]
(matrix_dot_vector([[1, 2, 3], [2, 4, 5], [6, 8, 9]], [1, 2, 3]))