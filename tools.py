# from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel,Field
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)

class UserInputs(BaseModel):
    a:int=Field(
        description='first input for the tools',gt=0
    )
    b:int=Field(
        description='second input for the tools',gt=0
    )

# from tools import multiply
# @tool(args_schema=UserInputs)
def multiply(a:int ,b:int ):
    # '''multiplying the two integers'''
    return a*b

mul_tool=tool.from_function(
func=multiply,
args_schema=UserInputs,
name='multiply',
description='multiplying the two numbers'
)
# res=multiply.invoke({'a':4,'b':5})
# print(res)
# print(multiply.args_schema.model_json_schema())
llm_with_tools=llm.bind_tools(mul_tool)
print(llm_with_tools.invoke('multiply 2 and 3'))

# search = DuckDuckGoSearchRun()

# result = search.invoke("Who won the recent IPL cup?")
# print(result)