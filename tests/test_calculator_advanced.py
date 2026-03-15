"""测试计算器模块 - 进阶篇"""
import pytest
from src.calculator import add, divide, get_user_by_id, validate_email


# ========== parametrize 示例 ==========
class TestParametrize:
    """参数化测试 - 用不同数据跑同一套逻辑"""

    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
    ])
    def test_add_parametrize(self, a, b, expected):
        """参数化加法测试"""
        assert add(a, b) == expected

    @pytest.mark.parametrize("a,b,expected", [
        (10, 2, 5),
        (9, 3, 3),
        (7, 2, 3.5),
        (0, 1, 0),
    ])
    def test_divide_parametrize(self, a, b, expected):
        """参数化除法测试"""
        assert divide(a, b) == expected


# ========== fixture 示例 ==========
@pytest.fixture
def sample_users():
    """测试用的用户数据"""
    return [
        {"id": 1, "name": "Alice", "email": "alice@test.com"},
        {"id": 2, "name": "Bob", "email": "bob@test.com"},
        {"id": 3, "name": "Charlie", "email": "charlie@test.com"},
    ]


@pytest.fixture
def empty_users():
    """空用户列表"""
    return []


class TestWithFixture:
    """使用 fixture 的测试类"""

    def test_get_user_found(self, sample_users):
        """测试找到用户"""
        user = get_user_by_id(sample_users, 2)
        assert user is not None
        assert user["name"] == "Bob"

    def test_get_user_not_found(self, sample_users):
        """测试未找到用户"""
        user = get_user_by_id(sample_users, 999)
        assert user is None

    def test_get_user_empty_list(self, empty_users):
        """测试空列表"""
        user = get_user_by_id(empty_users, 1)
        assert user is None


# ========== 邮箱验证测试 ==========
class TestEmailValidation:
    """邮箱验证测试"""

    @pytest.mark.parametrize("email,expected", [
        ("test@example.com", True),
        ("user.name@domain.co", True),
        ("user+tag@domain.com", True),
        ("invalid", False),
        ("@domain.com", False),
        ("user@", False),
        ("", False),
    ])
    def test_validate_email(self, email, expected):
        """参数化邮箱验证"""
        assert validate_email(email) == expected
