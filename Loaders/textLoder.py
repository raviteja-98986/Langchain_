from langchain_community.vectorstores import Chroma

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)
vector_store=Chroma(
    persist_directory='Chroma_DB',
    collection_name='sample',
    embedding_function=embedding_model
)

loader = TextLoader("./topic.txt")

documents = loader.load()
print(documents)
splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=20
)
chunks=splitter.split_documents(documents)
print(chunks)