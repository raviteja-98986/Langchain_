from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import streamlit as st

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="YOUR_API_KEY"
)

prompt = PromptTemplate.from_template(
    "Explain the topic {topic} in detail treating me as a 5th class student"
)

st.header("LLM App")

topic = st.text_input("Enter the topic you want to learn")

if st.button("Generate"):

    question = prompt.invoke({"topic": topic})

    response = llm.invoke(question)

    st.write(response.content)