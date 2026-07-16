from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

loader = TextLoader("./topic.txt")
documents = loader.load()

# Add custom metadata
for doc in documents:
    doc.metadata["category"] = "AI"

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

embedding = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"

)

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embedding
)


results = vector_store.similarity_search(
    "LangChain",
    filter={"category": "AI"}
)

for doc in results:
    print(doc.page_content)