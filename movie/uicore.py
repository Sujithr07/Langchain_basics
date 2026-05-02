import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(page_title="Info Extractor", layout="centered")

st.title("📄 Information Extraction Tool")

# Input box
paragraph = st.text_area("Enter your paragraph here:", height=200)

# Button
if st.button("Extract Information"):

    if paragraph.strip() == "":
        st.warning("Please enter a paragraph.")
    else:
        # Initialize model
        model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

        # Prompt template
        template = ChatPromptTemplate.from_messages([
            ("system",
            """
You are an intelligent information extraction assistant.

Your task is to analyze the given paragraph and extract useful information in a clean, structured, human-readable format.

Follow this exact format:

Title: 
Type: 
Genre: 
Release Year: 
Director: 
Cast: 
Plot Summary: 
Themes: 
Notable Features: 
Ratings: 
Setting: 
Keywords: 
Short Summary: 

Instructions:
1. Extract only information present in the text.
2. If something is not available, write "Not mentioned".
3. Genre and themes can be inferred if reasonable.
4. Keep "Cast" as comma-separated names.
5. Keep "Keywords" to 5–10 important words.
6. "Short Summary" should be 2–3 lines maximum.
7. Do NOT add any extra explanation before or after the output.
8. Keep the output neat and aligned exactly as shown.

Now analyze the following text:
            """),
            ("human", "{paragraph}")
        ])

        # Invoke prompt
        prompt = template.invoke({"paragraph": paragraph})
        response = model.invoke(prompt)

        # Output
        st.subheader("📌 Extracted Information")
        st.text(response.content)