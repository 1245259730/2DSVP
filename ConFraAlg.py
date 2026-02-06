from sympy import Rational, continued_fraction_iterator
import sys
import time

def gcd(a, b):
    while b != 0:
        a, b = b, a % b  # 使用欧几里得算法交换值
    return a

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

def norm3(v):
    result = 0
    for i in range(len(v)):
        result = max(result, abs(v[i]))
    return result

sys.set_int_max_str_digits(0)
# 获取用户输入
print("请输入a: ")
a = int(input())

print("请输入b: ")
b = int(input())

print("请输入c: ")
c = int(input())

start = time.time()

# 计算最大公因数
d = gcd(a, b)

p = b // d
q = a // d
x = -(p // 2) * a + (q // 2) * b
y = (q // 2) * c
v1 = (x, y)
v2 = (a, 0)

# 比较两个向量的 L1 范数
if norm3(v1) <= norm3(v2):
    min_vector = v1
else:
    min_vector = v2

# 定义有理数以生成连分数
# rational_number = Rational(b, a)
# cf = continued_fraction_iterator(rational_number)

# 初始化前两个收敛分数 (p/q)，以便使用递推公式
g1, g2 = 1, 0  # g 表示分子
h1, h2 = 0, 1  # h 表示分母

k = 0  # 初始化渐进分数索引

cf_list = []  # 用于存储连分数项 [a0, a1, ..., ak]
a1=a
b1=b

while a1!=0:
    # m = next(cf)  # 生成下一个连分数系数
    # cf_list.append(m)  # 保存连分数项
    m=b1//a1
    t=b1
    b1,a1=a1,t%a1

    # 更新收敛分数
    g = m * g1 + g2
    h = m * h1 + h2
    # convergent = Rational(g, h)  # 使用 SymPy 计算分数的精确值

    # 更新前两个收敛分数的值
    g2, g1 = g1, g
    h2, h1 = h1, h

    # 更新向量 v
    x = -g * a + h * b
    y = h * c
    v = (x, y)

    # 检查当前向量是否是最小的
    if norm1(v) < norm1(min_vector):
        min_vector = v

    k += 1  # 更新渐进分数的索引

# 输出最小的向量
print("最小的向量:", min_vector)
print(k)

# 输出连分数 [a0, a1, ..., ak]
# print("连分数表示为: [", ', '.join(map(str, cf_list)), "]")

end = time.time()
elapsed_time = end - start
print(f"程序运行时间: {elapsed_time} 秒")
