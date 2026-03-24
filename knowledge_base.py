import os
# Deferring imports to allow MOCK_AI=true to work without installing heavy dependencies

class KnowledgeBase:
    """RAG-based Knowledge Base for Telecom Standards (3GPP)."""
    
    def __init__(self, data_path="data/3gpp_spec_example.md"):
        self.data_path = data_path
        self.vector_db = None
        self.is_mock = os.getenv("MOCK_AI", "false").lower() == "true"
        
    def initialize(self):
        """Load and index the standards data."""
        if self.is_mock:
            print("[KB] Initializing in MOCK mode (No dependencies required)...")
            return

        # Real imports only when needed
        try:
            from langchain.text_splitter import MarkdownTextSplitter
            from langchain_community.vectorstores import FAISS
            from langchain_openai import OpenAIEmbeddings
        except ImportError:
            print("[Error] Required libraries (langchain, faiss, etc.) not found.")
            print("Please run: pip install -r requirements.txt")
            return

        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Data file not found at {self.data_path}")
            
        with open(self.data_path, "r") as f:
            content = f.read()
            
        splitter = MarkdownTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.create_documents([content])
        
        # In a real environment, you need an API key for OpenAIEmbeddings
        self.vector_db = FAISS.from_documents(chunks, OpenAIEmbeddings())
        print("[KB] Standards indexed successfully.")

    def query(self, question):
        """Retrieve relevant standard sections for a question."""
        if self.is_mock:
            return "Mock Context: 3GPP TS 38.331 Sec 5.3.5 describes RRC Reconfiguration. The procedure is used to modify an RRC connection, perform handover, and manage Radio Bearers (RB)."
            
        if not self.vector_db:
            return "Knowledge base not initialized."
            
        docs = self.vector_db.similarity_search(question, k=2)
        return "\n".join([doc.page_content for doc in docs])
