from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient

from static import COLLECTION_NAME, QDRANT_URL


class QdrantEmbedding:
    def __init__(self, collection_name=COLLECTION_NAME, url=QDRANT_URL):
        """Initialize with collection name and URL, create embedding model"""
        self.collection_name = collection_name
        self.url = url
        self.embeddings = self._create_embeddings_model()
    
    def _create_embeddings_model(self):
        """Create and return the embeddings model"""
        embeddings = HuggingFaceEmbeddings(
            model_name="intfloat/multilingual-e5-large",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}  
        )
        return embeddings
    
    def store_documents(self, docs,force_recreate) -> QdrantVectorStore:
        """Store documents to Qdrant vector database"""
        vector_store = QdrantVectorStore.from_documents(
            docs,
            self.embeddings,
            url=self.url,
            collection_name=self.collection_name,
            force_recreate=force_recreate
        )
        print(f"Successfully stored {len(docs)} chunks in Qdrant!")
        return vector_store
    
    def embed_and_store(self, text, docx_path,force_recreate=True):
        """Split text and store to Qdrant"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,           # Better for multilingual-e5-large model
            chunk_overlap=200,          # 20% overlap for context preservation
            separators=["\n\n", "\n", ". ", " ", ""]  # Structure-aware splitting
        )

        # Create documents directly with metadata
        docs = text_splitter.create_documents(
            [text],
            metadatas=[{"source": str(docx_path), "type": "docx"}]
        )

        vector_store = self.store_documents(docs,force_recreate)
        return vector_store
    
    def search(self, query, k=5):
        """Search for relevant documents based on user query"""
        vector_store = QdrantVectorStore.from_existing_collection(
            embedding=self.embeddings,
            collection_name=self.collection_name,
            url=self.url,
        )
        results = vector_store.similarity_search(query, k=k)
        return results
    


