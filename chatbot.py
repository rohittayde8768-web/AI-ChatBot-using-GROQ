from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq


## Load the env variable
load_dotenv()

## Streamlit page setup_
st.set_page_config(
    page_title="Bot-ilda",
    page_icon="🗨️",
    layout="centered",

)

st.title("🗫 Gen-AI Bot-ilda")

## initiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

## Show chat history:
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


import streamlit as st
from langchain_groq import ChatGroq

# Get API key from Streamlit Secrets
api_key = st.secrets["GROQ_API_KEY"].strip()

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.8,
    groq_api_key=api_key
)
## input box:-
user_prompt=st.chat_input("Enter your Question......?")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})

    response=llm.invoke(
        input=[{"role":"system","content":"yoy are a helpful assistant"},*st.session_state.chat_history]
    )

    assistant_response=response.content
    st.session_state.chat_history.append({"role":"assistant","content":assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
