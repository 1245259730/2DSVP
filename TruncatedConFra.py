# from fractions import Fraction

from sympy import Rational, continued_fraction_iterator
import sys
import time

def norm1(v):
    result = 0
    for i in range(len(v)):
        result += abs(v[i])
    return result

def norm3(v):
    result = 0
    for i in range(len(v)):
        result = max(result, abs(v[i]))
    return result


# start = time.time()
sys.set_int_max_str_digits(0)

# 获取用户输入
print("请输入a: ")
a = int(input())

print("请输入b: ")
b = int(input())

print("请输入c: ")
c = int(input())

# start = time.time()
# rational_number = Rational(b, a)
# cf = continued_fraction_iterator(rational_number)
start = time.time()
# 计算范围
l = Rational(b - c, a)
r = Rational(b + c, a)
# l=float((b-c)/a)
# r=((b+c)/a)
# 初始化前两个收敛分数 (p/q)，以便使用递推公式
g1, g2 = 1, 0  # g 表示分子
h1, h2 = 0, 1  # h 表示分母
con=0
k=0
a1,b1=a,b
# start = time.time()
start_rational=0
while con<l or con>r:
    # m=next(cf)
    start1 = time.time()
    m=b//a
    t=b
    (b,a)=(a,t%a)
    # 更新收敛分数
    g = m * g1 + g2
    h = m * h1 + h2
    con = Rational(g, h)  # 使用 SymPy 计算分数的精确值
    # con=float(g)/float(h)
    # con=g//h
    end1 = time.time()
    # start_rational = start_rational + (end1 - start1)
    g2, g1 = g1, g
    h2, h1 = h1, h
    k+=1
    # if k%100==0:
    #     elapsed_time1 = end1 - start1
    #     print(f"程序运行时间: {elapsed_time1} 秒")

start2 = time.time()

v1=(-g1*a1+h1*b1,h1*c)
v2=(-g2*a1+h2*b1,h2*c)

# print(v1)
# print(v2)

if norm3(v1)<=norm3(v2):
    print(v1)
else:
    print(v2)
print(k)

end = time.time()
elapsed_time = end - start
# elapsed_time2 = end - start2

# print(f"程序运行时间: {start_rational} 秒")
# print(f"程序运行时间: {elapsed_time2} 秒")
print(f"程序运行时间: {elapsed_time} 秒")
