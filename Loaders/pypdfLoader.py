from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)


class ResumeAnalyser(BaseModel):
    name: str
    email: str
    skills: list[str]
    projects: list[str]
    experience: int | None = None


parser = PydanticOutputParser(
    pydantic_object=ResumeAnalyser
)

prompt = PromptTemplate(
    template="""
Extract the following information from the resume.

{format_instructions}

Resume:
{resume}
""",
    input_variables=["resume"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)
print(parser.get_format_instructions())
loader = PyPDFLoader("./Likhith_Full Stack Developer.pdf")
docs = loader.load()

resume = "\n".join(page.page_content for page in docs)

chain = prompt | model | parser

result = chain.invoke({
    "resume": resume
})

print(result.skills)