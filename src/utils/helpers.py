# utils/helpers.py
import os
import sys
import json
import yaml
import logging
import time
from functools import wraps
import time
from leanproAuto import QtAuto
import datetime

def get_project_root():
    """获取项目根目录"""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def ensure_directory_exists(path):
    """确保目录存在，如果不存在则创建"""
    os.makedirs(path, exist_ok=True)
    return path

def normalize_path(path):
    """规范化路径，处理相对路径和绝对路径"""
    if not os.path.isabs(path):
        path = os.path.join(get_project_root(), path)
    return os.path.normpath(path)

def get_relative_path(full_path, base_path=None):
    """获取相对于项目根目录或指定基路径的相对路径"""
    if base_path is None:
        base_path = get_project_root()
    return os.path.relpath(full_path, base_path)

def load_json_config(file_path):
    """加载JSON配置文件"""
    file_path = normalize_path(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json_config(data, file_path):
    """保存JSON配置文件"""
    file_path = normalize_path(file_path)
    ensure_directory_exists(os.path.dirname(file_path))
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_yaml_config(file_path):
    """加载YAML配置文件"""
    file_path = normalize_path(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def setup_logging(level=logging.INFO):
    """设置日志配置"""
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("automation.log", encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def timing_decorator(func):
    """计时装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} 执行时间: {end_time - start_time:.2f}秒")
        return result
    return wrapper

def retry_decorator(max_retries=3, delay=1, exceptions=(Exception,)):
    """重试装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == max_retries - 1:
                        raise e
                    time.sleep(delay)
                    print(f"重试 {func.__name__}，第 {attempt + 1} 次")
            return None
        return wrapper
    return decorator

def wait_for_element(model, element_name, timeout=10000, interval=500):
    """等待元素出现"""
    start_time = time.time() * 1000  # 转换为毫秒
    while (time.time() * 1000 - start_time) < timeout:
        try:
            element = model.getElement(element_name)
            if element.exists():
                return element
        except:
            pass
        time.sleep(interval / 1000)  # 转换为秒
    raise TimeoutError(f"元素 {element_name} 在 {timeout}ms 内未找到")

def safe_click(element, timeout=5000):
    """安全点击元素"""
    if element.waitForExists(timeout):
        element.click()
        return True
    return False

def take_screenshot(model, filename=None):
    """截取屏幕截图"""
    if filename is None:
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    screenshot_path = os.path.join(get_project_root(), "screenshots", filename)
    ensure_directory_exists(os.path.dirname(screenshot_path))

    model.takeScreenshot(screenshot_path)
    return screenshot_path

def get_timestamp():
    """获取当前时间戳"""
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

def format_file_size(size_bytes):
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"

def validate_file_path(file_path):
    """验证文件路径"""
    file_path = normalize_path(file_path)
    if not os.path.exists(os.path.dirname(file_path)):
        raise ValueError(f"目录不存在: {os.path.dirname(file_path)}")
    return file_path