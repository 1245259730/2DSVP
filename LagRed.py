import math
import time
import sys

def norm2(v):
    length = 0
    for i in range(len(v)):
        length += v[i] * v[i]
    return length

def norm1(v):
    result = 0
    for i in range(len(v)):
        result += abs(v[i])
    return result

def swap_vectors(a, b):
    for i in range(len(a)):
        a[i], b[i] = b[i], a[i]

def op_vectors(a, b):
    sum_vector = [a[i] + b[i] for i in range(len(a))]
    diff_vector = [a[i] - b[i] for i in range(len(a))]
    diff2_vector = [b[i] - a[i] for i in range(len(a))]
    return sum_vector, diff_vector, diff2_vector

def main():
    # n = int(input("请输入向量的维数n: "))
    sys.set_int_max_str_digits(0)
    n=2
    a = [0] * n
    b = [0] * n

    print("请输入向量a的坐标: ")
    for i in range(n):
        a[i] = int(input())

    print("请输入向量b的坐标: ")
    for i in range(n):
        b[i] = int(input())

    start = time.time()


    diff_vec = [a[i] - b[i] for i in range(len(a))]
    sum_vec = [a[i] + b[i] for i in range(len(a))]

    temp1 = norm2(a)
    temp2 = norm2(b) 

    if temp1 > temp2:
        swap_vectors(a, b)
        diff_vec = [a[i] - b[i] for i in range(len(a))]
        # sum_vector, diff_vector, _ = op_vectors(a, b)
        sum_vec = [a[i] + b[i] for i in range(len(a))]

    temp1 = norm2(diff_vec)
    temp2 = norm2(sum_vec)

    if temp1 > temp2:
        b = [-x for x in b]
        diff_vec = [a[i] - b[i] for i in range(len(a))]

    temp1 = norm2(b)
    temp2 = norm2(diff_vec)
# print(temp1,temp2,*a,*b)

    if temp1 <= temp2:
        print(*a, *b)
        # exit()

    temp1 = norm2(a)
    temp2 = norm2(diff_vec)

    # start = time.time()
    flag = 0
    if temp1 <= temp2:
        flag = 1

    if flag == 0:
        temp1 = norm2(a)
        temp2 = norm2(b)
        if temp1 == temp2:
            print(*a, *diff_vec)
            exit()
        swap_vectors(a, b)
        for i in range(len(a)):
            a[i] = a[i] - b[i]

    temp1 = norm2(a)
    temp2 = norm2(b)
    temp3 = norm2(diff_vec)
    temp4 = norm2(sum_vec)

    while temp1 > temp3 or temp1 > temp4 or temp2 > temp3 or temp2 > temp4:
        # left = 1
        # right = 2 * temp2 // temp1
        # while left < right:
        #     u = (left + right) // 2
        #     x = sum(abs(b[i] - u * a[i]) for i in range(n))
        #     y = sum(abs(b[i] - (u + 1) * a[i]) for i in range(n))
        #     # x = sum((b[i] - u * a[i])**2 for i in range(n))
        #     # y = sum((b[i] - (u + 1) * a[i])**2 for i in range(n))
        #     if x <= y:
        #         right = u
        #     else:
        #         left = u + 1
        u = (a[0] * b[0] + a[1] * b[1]) // temp1

        m1 = [b[i] - u * a[i] for i in range(n)]
        m2 = [b[i] - (u + 1) * a[i] for i in range(n)]

        temp5 = norm2(m1)
        temp6 = norm2(m2)

        if temp5 <= temp6:
            b = m1
            diff_vec = [a[i] - b[i] for i in range(n)]
            sum_vec = [a[i] + b[i] for i in range(n)]
        if temp5 > temp6:
            b = m2
            diff_vec = [a[i] - b[i] for i in range(n)]
            sum_vec = [a[i] + b[i] for i in range(n)]

        temp3 = norm2(diff_vec)
        temp4 = norm2(sum_vec)

        if temp3 > temp4:
            b = [-b[i] for i in range(n)]
            diff_vec = [a[i] - b[i] for i in range(n)]
            sum_vec = [a[i] + b[i] for i in range(n)]

        swap_vectors(a, b)

        # if norm2(a)>norm2(b):
        #     swap_vectors(a, b)
        diff_vec = [a[i] - b[i] for i in range(n)]
        sum_vec = [a[i] + b[i] for i in range(n)]

        temp1 = norm2(a)
        temp2 = norm2(b)
        temp3 = norm2(diff_vec)
        temp4 = norm2(sum_vec)

    # swap_vectors(a, b)
    print("a的向量为:")
    for ai in a:
        print(ai)
    print("b的向量为:")
    for bi in b:
        print(bi)

    end = time.time()
    elapsed_time = end - start
    print(f"程序运行时间: {elapsed_time} 秒")

if __name__ == "__main__":
    main()
