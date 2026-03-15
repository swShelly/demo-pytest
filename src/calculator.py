"""被测试的简单计算器模块"""


def add(a, b):
    """加法"""
    return a + b


def subtract(a, b):
    """减法"""
    return a - b


def multiply(a, b):
    """乘法"""
    return a * b


def divide(a, b):
    """除法"""
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b


def is_even(num):
    """判断偶数"""
    return num % 2 == 0


def get_user_by_id(users, user_id):
    """从用户列表中查找用户"""
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def validate_email(email):
    """简单邮箱验证"""
    import re
    pattern = r'^[\w\.\-+]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))
