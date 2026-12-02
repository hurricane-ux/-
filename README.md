# Python Learning

学习 Python 的项目集合，包含一个带持久记忆的 AI 对话 Agent。

## 项目内容

| 文件 | 说明 |
|---|---|
| `memory_agent.py` | 带持久记忆的对话 Agent（基于 DeepSeek API） |
| `memory.json` | Agent 的对话记忆存储文件 |
| `weather.py` | 天气查询工具 |
| `practice.py` | Python 练习代码 |
| `addtion.py` | 加法练习 |
| `test_env.py` | 环境测试 |

## 功能

- **记忆对话**：Agent 能记住最近的 20 条对话，实现连续对话
- **天气查询**：输入 `/weather 城市名` 查询天气
- **历史查看**：输入 `/history` 查看记忆中的对话

## 快速开始

1. 克隆仓库：
```bash
git clone git@github.com:hurricane-ux/python-learning.git
cd python-learning
```

2. 创建虚拟环境并安装依赖：
```bash
python -m venv venv
source venv/Scripts/activate   # Windows
pip install requests
```

3. 复制配置文件并填入你的 API Key：
```bash
cp env_example.py env.py
# 编辑 env.py，填入你的 DeepSeek API Key
```

4. 运行：
```bash
python memory_agent.py
```

## 技术栈

- Python 3
- DeepSeek API（大模型对话）
- requests（HTTP 请求）

## 作者

余华东
