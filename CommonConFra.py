from sympy import Rational, continued_fraction_iterator
import sys
import time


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


def norm3(v):
    result = 0
    for i in range(len(v)):
        result = max(result, abs(v[i]))
    return result

def com_con(a,b,c):
    # A=a
    # B=b-c
    # C=b+c
    cf1=continued_fraction_iterator(Rational(b-c,a))
    cf2=continued_fraction_iterator(Rational(b+c,a))
    g1,g2=1,0
    h1,h2=0,1
    k=-1
    while True:
        m1=next(cf1)
        m2=next(cf2)
        if m1 == m2:
            g=m1*g1+g2
            h=m1*h1+h2
        else:
            break
        g2,g1=g1,g
        h2,h1=h1,h
        k+=1
    return k

# start = time.time()
sys.set_int_max_str_digits(0)

# 示例值
print("请输入a: ")
a = int(input())

print("请输入b: ")
b = int(input())

print("请输入c: ")
c = int(input())

start = time.time()
# sys.set_int_max_str_digits(0)
rational_number = Rational(b, a)
cf = continued_fraction_iterator(rational_number)
k=com_con(a,b,c)
# A=a
# B=b-c
# C=b+c
g1,g2=1,0
h1,h2=0,1

# q1=B//A
# q2=C//A
v=[]
for i in range(k+3):
    # q1=B//A
    # q2=C//A
    # q=b//a
    # b,a=a,b%a
    m = next(cf)  # 生成下一个连分数系数
    g=m*g1+g2
    h=m*h1+h2
    v.append((-g*a+h*b,h*c))
    g2,g1=g1,g
    h2,h1=h1,h
    # B, A = A, B % A
    # C, A = A, C % A
    # q1=B//A
    # q2=C//A

if norm3(v[k]) <= norm3(v[k+1]):
    min = v[k]
else:
    min = v[k+1]

if norm3(v[k+2]) <= norm3(min):
    min = v[k+2]

print(min)
print(k)

end = time.time()
elapsed_time = end - start
print(f"程序运行时间: {elapsed_time} 秒")
