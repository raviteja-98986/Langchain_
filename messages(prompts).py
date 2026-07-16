
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from typing import TypedDict


model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
   api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)


class Output(TypedDict):
    title: str
    summary: str


structured_model = model.with_structured_output(Output)

messages = [
    SystemMessage(
        content="""
        You are a helpful mentor who teaches only educational topics.
        If the user asks anything else, refuse.
        """
    )
]

while True:
    q = input("User: ")

    if q.lower() == "exit":
        break

    messages.append(HumanMessage(content=q))

    res = structured_model.invoke(messages)

    print("AI:")
    print("Title :", res["title"])
    print("Summary :", res["summary"])

    messages.append(
        AIMessage(
            content=f"Title: {res['title']}\nSummary: {res['summary']}"
        )
    )
print(messages)