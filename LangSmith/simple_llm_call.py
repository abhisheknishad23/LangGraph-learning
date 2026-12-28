from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
prompt = PromptTemplate.from_template("{question}")

model = ChatGroq(
    model="openai/gpt-oss-20b", # You can also use "llama3-8b-8192"
    temperature=0
)
parser = StrOutputParser()

chain = prompt | model | parser

#run
result = chain.invoke({"question": " what is the capital of Uttar Pradesh"})
print(result)