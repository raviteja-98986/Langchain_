from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser,StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch
from pydantic import *
from typing import Literal
model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)

class Route(BaseModel):
    question:str
    type:Literal['programming','database','carrer']

parser=PydanticOutputParser(pydantic_object=Route)
routing_prompt = PromptTemplate(template="""

You are an expert router.

Categorize into:

- programming
- database
- career

{format_instruction}
Question:
{question}

"""
,partial_variables={
    'format_instruction':parser.get_format_instructions()
},
input_variables=['question'])
routing_chain=routing_prompt | model | parser

# Programming chain
programming_prompt = PromptTemplate.from_template(
    "You are a programming expert along with snipped code .\nAnswer:\n{question}"
)

programming_chain = (
    programming_prompt
    | model
    | StrOutputParser()
)


# Database chain
database_prompt = PromptTemplate.from_template(
    "You are a database expert.\nAnswer:\n{question}"
)

database_chain = (
    database_prompt
    | model
    | StrOutputParser()
)


# Career chain
career_prompt = PromptTemplate.from_template(
    "You are a career advisor.\nAnswer:\n{question}"
)

career_chain = (
    career_prompt
    | model
    | StrOutputParser()
)
#branching
branch=RunnableBranch(
    (lambda x:x.type=='programming',programming_chain),
    (lambda x:x.type=='database',database_chain),
    career_chain

)

final_chain=routing_chain | branch 
question=input("question:")
res=final_chain.invoke({"question":question})
print(res)