from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

print("Loading embedding model...")
# 1. Initialize the EXACT same embedding model you used for ingestion
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3"
)

# 2. Connect to your existing Qdrant vector database
client = QdrantClient(url="http://localhost:6333")

vector_store = QdrantVectorStore(
    client=client,
    collection_name="javascript_tutorial",
    embedding=embeddings,
)

# 3. Define the question you want to ask
query = "Limitations of JavaScript?"

# 4. Perform a similarity search in the database
print(f"Searching for: '{query}'\n")
try:
    results = vector_store.similarity_search(query, k=3)

    # 5. Print the retrieved results
    if not results:
        print("No results found. (Did your main.py finish storing the documents?)")
    else:
        for i, doc in enumerate(results):
            print(f"--- Match {i+1} ---")
            print(doc.page_content.strip())
            print(f"\n(Source: {doc.metadata.get('source')} - Page: {doc.metadata.get('page')})\n")
except Exception as e:
    print(f"An error occurred during search: {e}")
