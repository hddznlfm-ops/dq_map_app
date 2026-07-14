#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一个有趣的 Python 综合示例程序
包含：斐波那契数列、素数检测、简易计算器、猜数字游戏、天气模拟等功能
"""

import random
import time
import math
from datetime import datetime
from typing import List, Optional


# ==================== 工具函数 ====================

def print_header(title: str) -> None:
    """打印美观的标题"""
    width = 60
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)


def print_result(label: str, value: any) -> None:
    """格式化打印结果"""
    print(f"  📌 {label}: {value}")


# ==================== 数学功能 ====================

def fibonacci(n: int) -> List[int]:
    """
    生成斐波那契数列的前 n 项
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib


def is_prime(num: int) -> bool:
    """
    判断一个数是否为素数
    """
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    sqrt_num = int(math.sqrt(num))
    for i in range(3, sqrt_num + 1, 2):
        if num % i == 0:
            return False
    return True


def find_primes(limit: int) -> List[int]:
    """
    使用埃拉托斯特尼筛法找出小于等于 limit 的所有素数
    """
    if limit < 2:
        return []
    
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    
    for i in range(2, int(math.sqrt(limit)) + 1):
        if sieve[i]:
            for j in range(i*i, limit + 1, i):
                sieve[j] = False
    
    return [i for i in range(2, limit + 1) if sieve[i]]


def calculator(a: float, b: float, operator: str) -> Optional[float]:
    """
    简易计算器
    """
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else None,
        '**': lambda x, y: x ** y,
        '%': lambda x, y: x % y if y != 0 else None,
    }
    
    if operator not in operations:
        print(f"  ❌ 不支持的运算符: {operator}")
        return None
    
    result = operations[operator](a, b)
    if result is None:
        print("  ❌ 除数不能为 0")
    return result


# ==================== 游戏功能 ====================

def guess_number_game() -> None:
    """
    猜数字游戏
    """
    print_header("🎮 猜数字游戏")
    print("  我已经想好了一个 1-100 之间的数字，你来猜猜看！")
    
    target = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"  第 {attempts + 1}/{max_attempts} 次猜测: "))
        except ValueError:
            print("  ❌ 请输入有效的数字！")
            continue
        
        attempts += 1
        
        if guess < target:
            print("  ⬆️ 太小了！")
        elif guess > target:
            print("  ⬇️ 太大了！")
        else:
            print(f"  🎉 恭喜你猜对了！用了 {attempts} 次机会！")
            return
    
    print(f"  😅 很遗憾，机会用完了！答案是: {target}")


# ==================== 实用功能 ====================

def generate_password(length: int = 12) -> str:
    """
    生成随机密码
    """
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(length))


def simulate_weather(city: str = "北京") -> dict:
    """
    模拟天气数据
    """
    conditions = ["☀️ 晴天", "⛅ 多云", "🌧️ 下雨", "🌨️ 下雪", "🌫️ 雾天"]
    weather = {
        "城市": city,
        "温度": f"{random.randint(-5, 38)}°C",
        "湿度": f"{random.randint(30, 95)}%",
        "风速": f"{random.randint(0, 40)} km/h",
        "天气状况": random.choice(conditions),
        "更新时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return weather


# ==================== 主程序 ====================

def main() -> None:
    """主函数 - 展示所有功能"""
    
    print_header("🌟 Python 综合示例程序")
    print(f"  运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Python 版本: 3.x")
    
    # 1. 斐波那契数列
    print_header("📊 斐波那契数列")
    n = 15
    fib_seq = fibonacci(n)
    print_result(f"前 {n} 项", fib_seq)
    
    # 2. 素数检测
    print_header("🔢 素数检测")
    test_nums = [2, 17, 29, 50, 97, 100]
    for num in test_nums:
        result = "是素数" if is_prime(num) else "不是素数"
        print_result(f"{num}", result)
    
    # 3. 找出素数
    print_header("🔍 埃拉托斯特尼筛法")
    limit = 50
    primes = find_primes(limit)
    print_result(f"小于等于 {limit} 的素数", primes)
    
    # 4. 简易计算器
    print_header("🧮 简易计算器")
    a, b = 15, 4
    for op in ['+', '-', '*', '/', '**', '%']:
        result = calculator(a, b, op)
        if result is not None:
            print_result(f"{a} {op} {b}", f"{result:.2f}" if isinstance(result, float) else result)
    
    # 5. 猜数字游戏
    guess_number_game()
    
    # 6. 生成密码
    print_header("🔑 密码生成器")
    for length in [8, 12, 16]:
        pwd = generate_password(length)
        print_result(f"{length} 位密码", pwd)
    
    # 7. 天气模拟
    print_header("🌤️ 天气模拟")
    cities = ["北京", "上海", "广州", "哈尔滨", "拉萨"]
    for city in cities:
        weather = simulate_weather(city)
        print(f"\n  📍 {city}:")
        for key, value in weather.items():
            print(f"    {key}: {value}")
        time.sleep(0.5)  # 模拟加载延迟
    
    # 8. 一些有趣的数学特性
    print_header("🎯 有趣的数学")
    print(f"  π 的近似值: {math.pi:.10f}")
    print(f"  e 的近似值: {math.e:.10f}")
    print(f"  黄金分割比 φ: {(1 + math.sqrt(5)) / 2:.10f}")
    
    print_header("✨ 程序运行结束")


if __name__ == "__main__":
    main()
