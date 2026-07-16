from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
    )
parser=StrOutputParser()

linked_prompt=PromptTemplate(
    template='create a linked post on {topic}',
    input_variables=["topic"]
)

linked_chain=linked_prompt | model | parser

tweet_prompt=PromptTemplate(
    template="create a tweet on the {topic}",
    input_variables=['topic']
)

tweet_chain=tweet_prompt | model | parser

chain=RunnableParallel({
    'tweet':tweet_chain,
    'post':linked_chain
}
)

res=chain.invoke({
    "topic":"AI"
})

print("______tweet____________")
print(res['tweet'])
print("______Post____________")
print(res['post'])