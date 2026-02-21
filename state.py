from typing import TypedDict, Optional, Any

class ResearchState(TypedDict, total=False):
    """Complete state for research pipeline"""
    query: str
    plan: str
    research: str
    critique: str
    final_answer: str
    vectorstore: Optional[Any]  # FAISS vectorstore for RAG
    rag_context: Optional[str]  # Retrieved RAG context
    web_context: Optional[str]  # Web search results