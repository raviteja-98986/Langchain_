from pydantic import BaseModel
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA")

class Schema(BaseModel):
    type: str
    title: str
    character: list[str]


parser = JsonOutputParser(
    pydantic_object=Schema
)


prompt = PromptTemplate(
    template="""
Generate a {topic} story.

{format_instructions}
""",
    input_variables=["topic"],
    partial_variables={
        "format_instructions":
        parser.get_format_instructions()
    }
)

query = prompt.invoke({
    "topic": "love"
})
chain=prompt|model|parser
parsed=chain.invoke(query)
print(parsed['character'])