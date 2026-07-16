from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    apikey="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA")
response = llm.invoke("What is Docker?")
print(response.content)