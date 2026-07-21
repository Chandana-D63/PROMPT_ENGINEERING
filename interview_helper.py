import os
from langchain_groq import ChatGroq
import streamlit as st
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

prompt = PromptTemplate(
    input_variables=['company', 'position',
                     'strengths', 'weaknesses'],
    template="""You are a career coach. Provide tailored interview tips for the
    position of {position} at {company}.
    Highlight your strengths in {strengths} and prepare for questions
    about your weaknesses such as {weaknesses}.""")

llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=GROQ_API_KEY)

st.title("Interview Tips Generator")

company = st.text_input("Company Name")
position = st.text_input("Position Title")
strengths = st.text_area("Your Strengths", height=100)
weaknesses = st.text_area("Your Weaknesses", height=100)

if company and position and strengths and weaknesses:
    response = llm.invoke(prompt.format(company=company,
                                        position=position,
                                        strengths=strengths,
                                        weaknesses=weaknesses))
    st.write(response.content)