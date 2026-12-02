"""
Python 学习环境测试脚本
运行这个文件，如果没有报错说明环境配好了
"""

# 1. 基础语法
name = "余大少爷"
print(f"你好，{name}！Python 环境配置成功 ✅\n")

# 2. 一个简单的函数
def greet(name):
    return f"欢迎开始 Python 学习之旅，{name}！"

print(greet(name))
print()

# 3. 用 requests 调一个免费 API（不需要 key）
import requests
import json

print("正在调用免费 API 测试 requests 库...")
try:
    response = requests.get("https://httpbin.org/get", timeout=10)
    data = response.json()
    print(f"API 返回状态码: {response.status_code}")
    print(f"你的 IP 地址是: {data['origin']}")
    print("requests 库工作正常 ✅\n")
except Exception as e:
    print(f"API 调用失败（可能是网络问题）: {e}")
    print("没关系，requests 库已安装，换个网络再试就行\n")

# 4. JSON 处理
my_data = {"name": "余大少爷", "goal": "搭 agent", "day": 1}
json_string = json.dumps(my_data, ensure_ascii=False)
print(f"JSON 序列化: {json_string}")
parsed = json.loads(json_string)
print(f"JSON 反序列化: {parsed}")
print("JSON 处理正常 ✅\n")

print("=" * 40)
print("全部测试通过！环境已经准备好了。")
print("下一步：去 B 站看微软 Python 教程开始学习吧")
