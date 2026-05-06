from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://api.scnet.cn/api/llm/v1")
    
    response = client.chat.completions.create(
        model="Qwen3-235B-A22B",
        messages=[
            {"role": "system", "content": "你是一个智能助手"},
            {"role": "user", "content": "你好"},
        ],
        stream=False
    )

    print(response.choices[0].message.content)

# 主程序
if __name__ == "__main__":
    main()
