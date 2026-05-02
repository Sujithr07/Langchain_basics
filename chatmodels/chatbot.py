from langchain.chat_models import init_chat_model

from dotenv import load_dotenv

load_dotenv()

model= init_chat_model("google_genai:gemini-2.5-flash-lite")

messages=[

]

while True:
    prompt= input("YOU: ")
    messages.append(prompt)
    if prompt=="0":
        break
    response= model.invoke(prompt)
    messages.append(response.content)
    print(response.content)
