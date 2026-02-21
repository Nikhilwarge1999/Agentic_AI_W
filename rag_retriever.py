import os
import logging
import faiss
import numpy as np
from typing import List, Optional, Tuple
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_text_splitters import CharacterTextSplitter

from core.llm import llm

load_dotenv()

logger = logging.getLogger(__name__)

# Initialize embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")


def load_pdf(file_path: str, max_pages: Optional[int] = None) -> str:
    """
    Load and extract text from PDF file
    
    Args:
        file_path: Path to PDF file
        max_pages: Maximum number of pages to read (None for all)
        
    Returns:
        Extracted text from PDF
        
    Raises:
        FileNotFoundError: If PDF file doesn't exist
        ValueError: If PDF is corrupted or cannot be read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    
    try:
        text = ""
        reader = PdfReader(file_path)
        total_pages = len(reader.pages)
        
        logger.info(f"Loading PDF: {file_path} ({total_pages} pages)")
        
        for i, page in enumerate(reader.pages):
            if max_pages and i >= max_pages:
                break
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        if not text.strip():
            raise ValueError("No text could be extracted from PDF")
        
        logger.info(f"Successfully extracted {len(text)} characters from PDF")
        return text
        
    except Exception as e:
        logger.error(f"Error loading PDF: {str(e)}")
        raise


def create_vectorstore_from_text(texts: List[str]) -> Tuple:
    """
    Create FAISS vector store from a list of text chunks using SentenceTransformer
    
    Args:
        texts: List of text chunks
        
    Returns:
        Tuple of (index, embeddings, texts) for retrieval
        
    Raises:
        ValueError: If texts list is empty
    """
    if not texts:
        raise ValueError("texts list cannot be empty")
    
    try:
        logger.info(f"Creating vector store from {len(texts)} text chunks")
        
        # Generate embeddings using SentenceTransformer
        embeddings = embed_model.encode(texts, show_progress_bar=False)
        logger.info(f"Generated embeddings shape: {embeddings.shape}")
        
        # Create FAISS index
        dim = embeddings.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(np.array(embeddings).astype('float32'))
        
        logger.info("Vector store created successfully")
        return index, embeddings, texts
        
    except Exception as e:
        logger.error(f"Error creating vector store: {str(e)}")
        raise


def get_text_chunks(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Split text into overlapping chunks
    
    Args:
        text: Text to split
        chunk_size: Size of each chunk
        overlap: Number of overlapping characters between chunks
        
    Returns:
        List of text chunks
    """
    if not text or not text.strip():
        raise ValueError("text cannot be empty")
    
    try:
        splitter = CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap
        )
        chunks = splitter.split_text(text)
        logger.info(f"Created {len(chunks)} chunks from text")
        return chunks
        
    except Exception as e:
        logger.error(f"Error splitting text: {str(e)}")
        raise


def build_rag_store(file_path: str, chunk_size: int = 500, overlap: int = 50) -> Tuple:
    """
    Build RAG vector store from PDF file
    
    Args:
        file_path: Path to PDF file
        chunk_size: Size of text chunks
        overlap: Overlap between chunks
        
    Returns:
        Tuple of (index, embeddings, chunks) for retrieval
    """
    try:
        logger.info(f"Building RAG store from {file_path}")
        text = load_pdf(file_path)
        chunks = get_text_chunks(text, chunk_size=chunk_size, overlap=overlap)
        index, embeddings, chunks_list = create_vectorstore_from_text(chunks)
        logger.info("RAG store built successfully")
        return (index, embeddings, chunks_list)
        
    except Exception as e:
        logger.error(f"Error building RAG store: {str(e)}")
        raise


def query_rag_store(vectorstore: Tuple, query: str, top_k: int = 3) -> Tuple[str, List]:
    """
    Retrieve relevant chunks using vector similarity
    
    Args:
        vectorstore: Tuple of (index, embeddings, chunks) from build_rag_store
        query: Search query
        top_k: Number of top results to return
        
    Returns:
        Tuple of (concatenated_text, list_of_chunks)
    """
    if not query or not query.strip():
        raise ValueError("query cannot be empty")
    
    if top_k < 1:
        raise ValueError("top_k must be at least 1")
    
    try:
        index, embeddings, chunks = vectorstore
        
        logger.info(f"Querying RAG store with: {query[:100]}...")
        
        # Encode query
        q_embed = embed_model.encode([query], show_progress_bar=False)
        
        # Search in FAISS index
        distances, indices = index.search(np.array(q_embed).astype('float32'), top_k)
        
        if indices is None or len(indices[0]) == 0:
            logger.warning("No documents found for query")
            return "", []
        
        # Retrieve documents
        retrieved_chunks = [chunks[i] for i in indices[0]]
        
        logger.info(f"Found {len(retrieved_chunks)} relevant documents")
        concatenated_text = "\n---\n".join(retrieved_chunks)
        return concatenated_text, retrieved_chunks
        
    except Exception as e:
        logger.error(f"Error querying RAG store: {str(e)}")
        raise