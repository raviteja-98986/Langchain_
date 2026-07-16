from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA")

prompt=PromptTemplate(
    template="generate five lines of sentence on {topic}",
    input_variables=['topic']
)

parser=StrOutputParser()
chain=prompt | model | parser
topic=input("topic:")
result=chain.invoke({
    'topic':topic
})
print(result)

chain.get_graph().print_ascii()