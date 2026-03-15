"""
pytest 配置文件 - 全局 fixture 和配置
"""
import pytest


# ========== 共享的 fixture ==========
@pytest.fixture
def mock_config():
    """模拟配置数据"""
    return {
        "debug": True,
        "timeout": 30,
        "max_retries": 3,
    }


@pytest.fixture
def api_base_url():
    """API 基础 URL"""
    return "https://jsonplaceholder.typicode.com"


# ========== pytest 配置 ==========
def pytest_configure(config):
    """pytest 启动时的配置"""
    config.addinivalue_line("markers", "slow: 标记慢速测试")
    config.addinivalue_line("markers", "api: 标记 API 测试")
