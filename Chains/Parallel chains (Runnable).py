from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)
parser=StrOutputParser()
Prompt1=PromptTemplate(
    template="Write a short summary about {topic}.",
    input_variables=['topic']
)
chain1=Prompt1 | model| parser

Prompt2=PromptTemplate(
    template="Give 5 important keywords related to {topic}.",
    input_variables=['topic']
)

chain2=Prompt2| model| parser

Prompt3=PromptTemplate(
    template="Who is the target audience for blogs on {topic}?.",
    input_variables=['topic']
)
chain3=Prompt3| model| parser

parallel_chains=RunnableParallel({
    "topic":chain1,
    'summary':chain2,
    'audience':chain3
}
    
)

topic=input("topic:")
res=parallel_chains.invoke({
    "topic":topic
})

parallel_chains.get_graph().print_ascii()
for k,v in res.items():
    print(f"______{k}__________")
    print(v)

