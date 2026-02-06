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

def detdim2mat(a1, a2, b1, b2):
    """
    计算2x2矩阵行列式的符号
    [[a1, a2],
     [b1, b2]]
    返回:
      1 如果行列式 ≥ 0
     -1 如果行列式 < 0
    """
    multp1 = a1 * b2
    multp2 = a2 * b1

    if multp1 < multp2:
        return -1
    else:
        return 1


def updateAB( A, B, a1, a2, b1, b2):
    # 计算 C = A*b2 - B*a2
    C = A * b2 - B * a2

    # 计算 D = -A*b1 + B*a1
    D = -A * b1 + B * a1

    # 如果行列式为负，取反
    if detdim2mat(a1, a2, b1, b2) < 0:
        C = -C
        D = -D

    return C, D


def bitlen(A, B):
    """适用于普通整数的版本"""
    maxlen = A.bit_length() if A != 0 else 0
    minlen = B.bit_length() if B != 0 else 0

    if maxlen < minlen:
        maxlen, minlen = minlen, maxlen  # 优雅的数值交换

    return maxlen, minlen

def hgcd(A, B, C):
    """
    纯Python实现的Half-GCD算法，同时返回变换矩阵和新的A', B'
    返回: (matrix, A', B')，其中 matrix = [[a1, a2], [b1, b2]]
    """
    def bit_length(x):
        return x.bit_length() if x != 0 else 0

    # 基础情况处理
    # if abs(A - B) <= 1:
    #     return [[1, 0], [0, 1]], A, B

    # 初始化变量
    maxlen = max(bit_length(A), bit_length(B))
    minlen = min(bit_length(A), bit_length(B))
    Clen=bit_length(C)
    N = maxlen + Clen -1
    # N = max(math.log2(A), math.log2(B))+math.log2(C)-1
    S = (N // 2) + 1

    if bit_length(A-B) <= (N//2)+1:
        return [[1, 0], [0, 1]], A, B

    # 第一阶段：高位截断
    # M1 = [[1, 0], [0, 1]]
    if minlen >= (3 * N // 4 + 2):
        p1 = N // 2
        mask = (1 << p1) - 1
        alp = A >> p1
        bet = B >> p1
        Ao = A & mask
        Bo = B & mask

        # 递归调用
        M1,alp, bet = hgcd(alp, bet,C)
        # M1, A1, B1 = hgcd(alp, bet)
        m1a1, m1a2, m1b1, m1b2 = M1[0][0], M1[0][1], M1[1][0], M1[1][1]

        # 更新Ao和Bo
        # TPA = m1b2 * Ao - m1a2 * Bo
        # TPB = -m1b1 * Ao + m1a1 * Bo
        # if (m1a1 * m1b2 - m1a2 * m1b1) < 0:
        #     TPA, TPB = -TPA, -TPB

        TPA, TPB=updateAB( Ao,Bo, m1a1, m1a2, m1b1, m1b2)

        A = (alp << p1) + TPA
        B = (bet << p1) + TPB
    else:
        M1 = [[1, 0], [0, 1]]

    # 第二阶段：欧几里得步骤
    A_Blen = bit_length(A - B)
    while max(bit_length(A), bit_length(B)) > ((3 * N // 4) + 1) and A_Blen > S:
        if A >= B:
            q, r = divmod(A, B)
            if bit_length(r) < S:
                q -= 1
                r += B
            A, B = B, r

            # 更新矩阵
            M1[0][0], M1[0][1] = M1[0][1], M1[0][0]
            M1[1][0], M1[1][1] = M1[1][1], M1[1][0]
            M1[0][0] += q * M1[0][1]
            M1[1][0] += q * M1[1][1]
        else:
            q, r = divmod(B, A)
            if bit_length(r) <= S:
                q -= 1
                r += A
            # B = r
            # M1[0][0] += q * M1[0][1]
            # M1[1][0] += q * M1[1][1]
            B,A=A,r
            M1[0][0], M1[0][1] = M1[0][1], M1[0][0]
            M1[1][0], M1[1][1] = M1[1][1], M1[1][0]
            M1[0][1] += q * M1[0][0]
            M1[1][1] += q * M1[1][0]

        A_Blen = bit_length(A - B)



    # 第三阶段：第二次高位截断
    M2 = [[1, 0], [0, 1]]
    if min(bit_length(A), bit_length(B)) > S + 2:
        N2 = max(bit_length(A), bit_length(B))
        p2 = 2 * S - N2 + 1
        mask = (1 << p2) - 1
        alp = A >> p2
        bet = B >> p2
        Ao = A & mask
        Bo = B & mask

        # 递归调用
        M2, alp, bet = hgcd(alp, bet,C)
        # M2, A1, B1 = hgcd(alp, bet)
        m2a1, m2a2, m2b1, m2b2 = M2[0][0], M2[0][1], M2[1][0], M2[1][1]

        # 更新Ao和Bo
        # TPA = m2b2 * Ao - m2a2 * Bo
        # TPB = -m2b1 * Ao + m2a1 * Bo
        # if (m2a1 * m2b2 - m2a2 * m2b1) < 0:
        #     TPA, TPB = -TPA, -TPB
        TPA, TPB = updateAB(Ao, Bo, m2a1, m2a2, m2b1, m2b2)

        A = (alp << p2) + TPA
        B = (bet << p2) + TPB

    # 合并矩阵
    a1 = M1[0][0] * M2[0][0] + M1[0][1] * M2[1][0]
    a2 = M1[0][0] * M2[0][1] + M1[0][1] * M2[1][1]
    b1 = M1[1][0] * M2[0][0] + M1[1][1] * M2[1][0]
    b2 = M1[1][0] * M2[0][1] + M1[1][1] * M2[1][1]
    matrix = [[a1, a2], [b1, b2]]

    # 最终欧几里得步骤
    while bit_length(A - B) > S:
        if A >= B:
            q, r = divmod(A, B)
            if bit_length(r) <= S:
                q -= 1
                r += B
            A, B = B, r

            # 更新矩阵
            a1, a2 = a2, a1
            b1, b2 = b2, b1
            a1 += q * a2
            b1 += q * b2
        else:
            q, r = divmod(B, A)
            if bit_length(r) <= S:
                q -= 1
                r += A
            # B = r
            # a1 += q * a2
            # b1 += q * b2
            B,A=A,r
            a1, a2 = a2, a1
            b1, b2 = b2, b1
            a2 += q * a1
            b2 += q * b1
        matrix = [[a1, a2], [b1, b2]]

    return matrix, A, B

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

    start = time.time()
    start_rational = 0

    c0,c1,d0,d1=a[0],a[1],b[0],b[1]

    v = None
    vi = None

    if b[0]>b[1] and 2*math.log2(b[0]) + 1 > math.log2(a[0])+math.log2(b[1]):
        start3 = time.time()
        M, c, d = hgcd(a[0], b[0], b[1])
        end3 = time.time()
        # elapsed_time3 = end3 - start3
        # print(b[1])
        if c > d:
            c0 = c
            d0 = d
            c1 = -b[1] * M[0][1]
            d1 = b[1] * M[0][0]
        else:
            c0 = d
            d0 = c
            d1 = -b[1] * M[0][1]
            c1 = b[1] * M[0][0]
        if c0>abs(c1) and d0<=abs(d1) and abs(c1)<=abs(d1):
            v = (c0, c1)
            vi = (d0, d1)
        if c0>abs(c1) and d0<=abs(d1) and abs(c1)>abs(d1):
            q1=abs(c1)//abs(d1)
            v = (c0+q1*d0, c1+q1*d1)
            vi = (d0, d1)
        if c0<=abs(c1) and d0>abs(d1):
            q1=c0//d0
            v = (d0, d1)
            vi = (c0 - q1 * d0, c1 - q1 * d1)

    # if norm3(v) <= norm3(vi):
    #     print(v)
    # else:
    #     print(vi)


    start1 = time.time()
    # elapsed_time1 = start1 - start
    print(c0)
    # print(c1)
    print(d0)
    # print(d1)

    # 初始赋值
    v1.append(c0)
    v1.append(d0)
    v2.append(c1)
    v2.append(d1)
    # print(c0, d0, c1, d1)
    # print(M[0][0], M[0][1], M[1][0], M[1][1])

    i = 1

    k=0
    # 主循环：逐步简化向量
    while v1[i] > abs(v2[i]):
        q = v1[i-1] // v1[i]  # 整数除法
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
    # elapsed_time2 = end - start1
    elapsed_time = end - start

    # print(f"程序运行时间: {elapsed_time3} 秒")
    # print(f"程序运行时间: {elapsed_time1} 秒")
    # print(f"程序运行时间: {elapsed_time2} 秒")
    print(f"程序运行时间: {elapsed_time} 秒")

