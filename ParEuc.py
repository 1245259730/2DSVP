import math
import numpy as np
import time
import sys

def norm1(v):
    result = 0
    for i in range(len(v)):
        result += abs(v[i])
    return result

def norm2(v):
    length = 0
    for i in range(len(v)):
        length += v[i] * v[i]
    return length

# 计算向量的无穷范数（即向量中最大绝对值）
def norm3(v):
    return max(abs(val) for val in v)

if __name__ == "__main__":
    sys.set_int_max_str_digits(0)

    n = 2
    a = [0] * 2
    b = [0] * 2
    v1 = []  # 使用动态列表
    v2 = []  # 使用动态列表

    # 输入向量
    print("请输入向量a的坐标: ")
    for i in range(n):
        a[i] = int(input())

    print("请输入向量b的坐标: ")
    for i in range(n):
        b[i] = int(input())

    # 初始赋值
    v1.append(a[0])
    v1.append(b[0])
    v2.append(a[1])
    v2.append(b[1])

    i = 1

    start = time.time()

    k=0
    # 主循环：逐步简化向量
    while v1[i] > abs(v2[i]):
        q = v1[i-1] // v1[i]  # 整数除法
        # q = math.floor(v1[i - 1] / v1[i])
        r = v1[i-1] - q * v1[i]
        v1.append(r)  # 动态增加新元素
        v2.append(v2[i-1] - q * v2[i])  # 动态增加新元素
        i += 1
        k+=1

    v=(v1[i-1],v2[i-1])
    vi=(v1[i],v2[i])


    # print(v)
    # print(vi)
    if norm3(v)<=norm3(vi):
        print(v)
    else:
        print(vi)

    print(k)

    end = time.time()
    elapsed_time = end - start
    print(f"程序运行时间: {elapsed_time} 秒")


    