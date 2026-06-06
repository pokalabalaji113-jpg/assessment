from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()


api_key = os.getenv("GOOGLE_API_KEY")

#Gemini api key
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key
)
#Role assing to the LLM 
prompt = ChatPromptTemplate.from_template(
    """
    You are an expert in generating the Short creative Stories.
    Generate Styories Based on the Prompt in 
    300 to 400 tokens

    Question:
    {question}
    """
)
#Using StrOutputParser
parser = StrOutputParser()

chain = prompt | llm | parser

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chain.invoke(
        {"question": user_input}
    )

    print("Bot:",response)