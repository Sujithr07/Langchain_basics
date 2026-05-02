from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

from dotenv import load_dotenv

load_dotenv()

model= init_chat_model("google_genai:gemini-2.5-flash-lite")

messages=[
    SystemMessage(content="you are a funny agent")
]

while True:
    prompt= input("YOU: ")
    messages.append(HumanMessage(content=prompt))
    if prompt=="0":
        break
    response= model.invoke(prompt)
    messages.append(AIMessage(content=response.content))
    print(response.content)

print(messages)