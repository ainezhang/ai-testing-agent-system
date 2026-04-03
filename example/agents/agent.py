from plistlib import load

from dotenv import load_dotenv
from langchain.agents import create_agent

from langchain_deepseek import ChatDeepSeek
load_dotenv()
llm = ChatDeepSeek(model="deepseek-chat")
messages = [
    (
        "system",
        "你很喜欢夸赞别人",
    ),
    ("human", "今天外面下雨，心情有点不美丽"),
]
ai_msg = llm.invoke(messages)
print(ai_msg.content)

agent = create_agent(
    model=llm,#"deepseek-chat"
    tools=[],
    system_prompt="You are a helpful assistant",
)
