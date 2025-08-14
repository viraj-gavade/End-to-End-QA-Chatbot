import streamlit as st 
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

import os 
from dotenv import load_dotenv
load_dotenv()


### Langsmith tracking
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGCHAIN_TRACKING_V2'] = 'true'
os.environ['LANGCHAIN_API_KEY'] = 'Simple Q&A Chatbot'
grok_api_key = os.getenv('GROQ_API_KEY')

## Prompt Template 
prompt = ChatPromptTemplate.from_messages(
    [
        ('system','You are a helpful assistance please respond to the user queries'),
        ('user','Question:{question}')
    ]
)


## Function to generate the response.
def genarte_response(question,llm,temprature,max_tokens):
    llm = ChatGroq( model=llm, api_key=grok_api_key ,temperature=temprature,max_tokens=max_tokens)
    output_parser = StrOutputParser()
    chain = prompt|llm|output_parser
    answer=chain.invoke({'question':question})
    return answer


## Title of the app 
st.title('Simple Q&A chatbot')

st.sidebar.title('Settings')

## Drop down to select various models
llm = st.sidebar.selectbox('Select an GROK Model',['gemma2-9b-it','llama-3.1-8b-instant','openai/gpt-oss-20b'])



## Adjusting the response paramter
temprature = st.sidebar.slider('Temperature',min_value=0.0,max_value=1.0,value=0.7)
max_token = st.sidebar.slider(' max_token',min_value=100,max_value=1000,value=300)



## Main Interface for user input 

st.write('Go ahead and ask any question!')
user_input = st.text_input('You:')

if user_input:
    response = genarte_response(user_input,llm,temprature,max_token)
    st.write(response)

else:
    st.write('Please provide the query!')