import os

# DeepSeek 国内可直连，不走系统代理
os.environ["NO_PROXY"] = "api.deepseek.com"

# 在这里填你自己的 API Key（去 https://platform.deepseek.com 申请）
DeepSeek_API_key = "sk-你的API密钥"
model_name = "deepseek-chat"
DEBUG = True
APP_ENV = "development"
