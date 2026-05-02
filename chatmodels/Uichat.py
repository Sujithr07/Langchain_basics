import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

# Initialize model (same as your code)
model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# Initialize session state (acts like your messages list)
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="you are a funny agent")
    ]

st.title("😂 Funny AI Chatbot")

# Display chat history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# Input box (replaces input())
prompt = st.chat_input("Say something... (type 0 to exit)")

if prompt:
    # Append human message
    st.session_state.messages.append(HumanMessage(content=prompt))
    st.chat_message("user").write(prompt)

    # Exit condition (same logic)
    if prompt == "0":
        st.write("Chat ended.")
    else:
        # Invoke model (same as your code)
        response = model.invoke(prompt)

        # Append AI message
        st.session_state.messages.append(AIMessage(content=response.content))

        # Display response
        st.chat_message("assistant").write(response.content)

# Debug (optional - shows full message list like your print)
with st.expander("Show Messages List"):
    st.write(st.session_state.messages)