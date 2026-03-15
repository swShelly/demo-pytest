"""测试计算器模块 - 基础篇"""
import pytest
from src.calculator import add, subtract, multiply, divide, is_even


class TestCalculator:
    """计算器基础测试类"""

    def test_add(self):
        """测试加法"""
        assert add(1, 2) == 3
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    def test_subtract(self):
        """测试减法"""
        assert subtract(5, 3) == 2
        assert subtract(10, 10) == 0
        assert subtract(-5, -3) == -2

    def test_multiply(self):
        """测试乘法"""
        assert multiply(3, 4) == 12
        assert multiply(0, 100) == 0
        assert multiply(-2, 3) == -6

    def test_divide(self):
        """测试除法"""
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
        assert divide(5, 2) == 2.5

    def test_divide_by_zero(self):
        """测试除零异常"""
        with pytest.raises(ValueError, match="除数不能为0"):
            divide(10, 0)

    def test_is_even(self):
        """测试偶数判断"""
        assert is_even(2) is True
        assert is_even(4) is True
        assert is_even(1) is False
        assert is_even(0) is True
