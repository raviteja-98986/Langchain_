from langchain_core.prompts import PromptTemplate 
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
    )
parser=StrOutputParser()

prompt=PromptTemplate(
    template='Summarize the given {topic}',
    input_variables=["topic"]
)

loader = TextLoader("./topic.txt")


documents = loader.load()

chain=prompt|model|parser

res=chain.invoke({'topic':documents[0].page_content})
print(res)