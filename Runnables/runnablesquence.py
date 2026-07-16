from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
    )
parser=StrOutputParser()

linked_prompt=PromptTemplate(
    template='create a linked post on {topic}',
    input_variables=["topic"]
)
chain=RunnableSequence(linked_prompt,model,parser)
print(chain.invoke({
    'topic':'B.Tech'
}))