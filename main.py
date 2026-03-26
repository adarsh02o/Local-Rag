from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore


file_path = "./data/javascript_tutorial.pdf"
loader = PyPDFLoader(file_path)
# loader.load resturn list of docs in form json with page content and metadata
docs = loader.load()

# split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=30)
# split_documents return list of docs in form json with page content and metadata
chunks = text_splitter.split_documents(docs)

# create embeddings for the chunks
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3"
)

vector_store = QdrantVectorStore.from_documents(
  
    documents=chunks,
    embedding=embeddings,
    url="http://localhost:6333",
    collection_name="javascript_tutorial",

)

print("Documents have been embedded and stored in Qdrant vector database.")
# embed_documents return list of embeddings for the chunks