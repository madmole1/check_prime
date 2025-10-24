import math
import random
from sympy import isprime

def pollards_rho(n, c=1):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    if n % 5 == 0:
        return 5
    while True:
        f = lambda x: (pow(x, 2, n) + c) % n
        x, y, d = 2, 2, 1
        for _ in range(100000):
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
            if d != 1:
                return d
        c += 1

def factor(n, max_attempts=3):
    if n == 1:
        return []
    if isprime(n):
        return [n]
    attempts = 0
    while attempts < max_attempts:
        try:
            d = pollards_rho(n)
            if d == n:
                raise ValueError("分解失败")
            return factor(d) + factor(n // d)
        except ValueError:
            attempts += 1
            if attempts == max_attempts:
                raise RuntimeError("多次尝试仍无法分解,赶紧在<起个啥名好>我那文章里面留言哈你这属于倒霉蛋")
    return []

while True:
    phone_input = input("请输入11位手机号码（纯数字，例如13812345678）：")
    if len(phone_input) != 11:
        print("错误：手机号码必须是11位，请重新输入")
        continue
    if not phone_input.isdigit():
        print("错误：手机号码不能包含字母或符号，请重新输入")
        continue
    try:
        phone_number = int(phone_input)
        break
    except ValueError:
        print("错误：输入格式错误，请确保输入的是纯数字")

# 新增：独立素数判断流程
print(f"【素数判断】输入的号码 {phone_number} 是质数：{'是' if isprime(phone_number) else '否'}")

# 仅对合数进行分解
if not isprime(phone_number):
    try:
        factors = sorted(factor(phone_number))
        factor_str = " × ".join(map(str, factors))
        print(f"质因数分解结果：{factor_str} = {phone_number}")
    except RuntimeError as e:
        print(f"分解失败：{e}")
else:
    print("无需分解，该号码本身就是质数,赶紧在<起个啥名好>我那文章里面留言哈你这属于幸运儿")