import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI # 导入用于连接 OpenAI 兼容接口的类

load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"在{city}，天气总是很晴朗!"

def main():
    # 1. 配置 MiniMax-M2.5 模型
    # 将 api-key 替换为你真实的 API Key
    my_model = ChatOpenAI(
        model="MiniMax-M2.5", # 指定模型名称
        api_key=os.getenv("OPENAI_API_KEY"), # 设置你的 API Key
        base_url="https://api.scnet.cn/api/llm/v1" # 设置模型服务商的 API 地址
    )

    # 2. 创建 Agent，使用配置好的 MiniMax-M2.5 模型
    agent = create_agent(
        model=my_model, # 传入模型实例
        tools=[get_weather],
        system_prompt="你是一个智能助手",
    )

    # 3. 调用并获取结果
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "北京的天气怎么样？"}]}
    )
    print(result["messages"][-1].content_blocks)
    # print("================================================================")
    # for message in result["messages"]:
    #     print(message.model_dump_json(indent=2))

# 主程序
if __name__ == "__main__":
    main()
