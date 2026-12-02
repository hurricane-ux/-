"""
带持久记忆的对话 agent（DeepSeek API 版）
核心思路：
1. 启动时 load 历史记忆
2. 每轮对话把"历史记忆 + 用户发言"一起发给 DeepSeek
3. AI 的回复存回记忆
"""
import json
import os
import requests

from env import DeepSeek_API_key, model_name
from weather import get_weather

MEMORY_FILE = "memory.json"


def load_memory():
    """读取记忆文件，不存在就返回空结构"""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    return {"conversations": []}


def save_memory(memory):
    """把记忆存进文件"""
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=4)


def add_message(memory, role, content):
    """往记忆里追加一条对话记录"""
    memory["conversations"].append({"role": role, "content": content})
    # 防止记忆无限膨胀，只保留最近 20 条
    if len(memory["conversations"]) > 20:
        memory["conversations"] = memory["conversations"][-20:]


def show_history(memory):
    """打印历史对话"""
    if not memory["conversations"]:
        print("（还没有记忆）")
        return
    print("\n===== 历史记忆 =====")
    for msg in memory["conversations"]:
        print(f"[{msg['role']}] {msg['content']}")
    print("====================\n")


def call_deepseek(messages):
    """
    调 DeepSeek API
    messages 是对话历史列表，格式：
    [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
    """
    try:
        response = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers={
                "Authorization": f"Bearer {DeepSeek_API_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model_name,
                "messages": messages,
            },
            timeout=30,
        )
        result = response.json()

        # 按你学过的：先检查有没有出错，再取值
        if "choices" not in result:
            return f"API 出错了: {result.get('error', result)}"

        # 从"包裹"里剥出答案
        return result["choices"][0]["message"]["content"]

    except requests.exceptions.Timeout:
        return "请求超时了，再试一次"
    except Exception as e:
        return f"出错了: {e}"


def chat_with_memory(memory, user_input):
    """带记忆对话：历史 + 新发言 一起发给 AI"""
    # 系统提示词，告诉 AI 它是谁
    messages = [
        {"role": "system", "content": "你是一个简洁友好的中文助手。"},
    ]
    # 把历史对话加进去（API 里 assistant 就代表 AI 自己）
    for msg in memory["conversations"]:
        role = "assistant" if msg["role"] == "agent" else "user"
        #if msg["role"] == "agent":
        #role= "assistant"
        #else: role="user"
        messages.append({"role": role, "content": msg["content"]})
    # 加上用户这句新话
    messages.append({"role": "user", "content": user_input})

    return call_deepseek(messages)


def main():
    memory = load_memory()
    print("记忆加载完成！当前记住的对话条数:", len(memory["conversations"]))
    print("输入 /history 查看记忆，输入 /quit 退出\n")

    while True:
        user_input = input("你: ").strip()

        if user_input == "/quit":
            save_memory(memory)
            print("记忆已保存，再见！")
            break
        elif user_input == "/history":
            show_history(memory)
            continue
        elif user_input == "":
            continue
        elif  user_input.startswith("/weather"):
            parts = user_input.split(maxsplit=1)
            city =parts[1] if len(parts)>1 else "南京"
            print(get_weather(city))
            continue

        # 记住用户说的话
        add_message(memory, "user", user_input)

        # 调 AI 拿回复
        print("agent: (思考中...)")
        reply = chat_with_memory(memory, user_input)
        print(f"agent: {reply}")

        # 记住 AI 的回复
        add_message(memory, "agent", reply)

        # 每轮都存一次
        save_memory(memory)


if __name__ == "__main__":
    main()
