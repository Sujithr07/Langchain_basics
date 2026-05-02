from langchain.chat_models import init_chat_model

from dotenv import load_dotenv

load_dotenv()

model= init_chat_model("google_genai:gemini-2.5-flash-lite")

response= model.invoke(" what is 4+7")

print(response.content)