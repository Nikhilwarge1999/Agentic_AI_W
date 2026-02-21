import logging
import streamlit as st
from graph.workflow import build_graph
from tools.rag_retriever import build_rag_store
from core.settings import get_rag_config

logger = logging.getLogger(__name__)

st.set_page_config(page_title="RAG Research AI", layout="wide")

st.title("Multi-Agent Research AI with RAG")

st.markdown("""
Upload PDFs to provide additional context for your research. 
The AI will retrieve relevant information from uploaded documents during research.
""")

# Initialize session state for vectorstore
if 'vectorstore' not in st.session_state:
    st.session_state.vectorstore = None

# File upload
uploaded_file = st.file_uploader("Upload PDF file", type=["pdf"])

if uploaded_file:
    try:
        st.success(f"File uploaded: {uploaded_file.name}")
        # Save uploaded file temporarily and build RAG vector store
        with st.spinner("Building RAG vector store..."):
            import tempfile
            import os
            
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                tmp_path = tmp_file.name
            
            st.session_state.vectorstore = build_rag_store(tmp_path)
            os.unlink(tmp_path)  # Clean up temporary file
        
        st.info("RAG vector store built successfully from document")
        logger.info(f"RAG vector store built for: {uploaded_file.name}")
        
    except Exception as e:
        st.error(f"Error processing PDF: {str(e)}")
        logger.error(f"Error building RAG store: {str(e)}")
        st.session_state.vectorstore = None

# User query
query = st.text_area("Enter research topic:", height=100)

if st.button("Run Research AI"):
    if not query.strip():
        st.warning("Please enter a research topic.")
    else:
        try:
            with st.spinner("Running multi-agent research pipeline..."):
                # Build graph with vectorstore if available
                app = build_graph(vectorstore=st.session_state.vectorstore)
                result = app.invoke({"query": query})

            st.success("Research Completed")

            with st.expander("Research Plan (Planner Agent)"):
                st.write(result.get("plan", "N/A"))

            with st.expander("Research Details (Researcher Agent)"):
                st.write(result.get("research", "N/A"))

            with st.expander("Critique (Critic Agent)"):
                st.write(result.get("critique", "N/A"))

            with st.expander("Final Research Report (Writer Agent)"):
                st.write(result.get("final_answer", "N/A"))

            st.download_button(
                "Download Final Report",
                result.get("final_answer", ""),
                file_name="research_report.txt",
                mime="text/plain",
                key="download_report_rag"
            )

            st.info(f"RAG Enabled: {st.session_state.vectorstore is not None} | Token Limits: {get_rag_config()}")
            
        except Exception as e:
            st.error(f"Error running workflow: {str(e)}")
            logger.error(f"Workflow error: {str(e)}")

        st.success("Research Completed")

        with st.expander("Research Plan (Planner Agent)"):
            st.write(result.get("plan", "N/A"))

        with st.expander("Research Details (Researcher Agent)"):
            st.write(result.get("research", "N/A"))

        with st.expander("Critique (Critic Agent)"):
            st.write(result.get("critique", "N/A"))

        with st.expander("Final Research Report (Writer Agent)"):
            st.write(result.get("final_answer", "N/A"))

        st.download_button(
            "Download Final Report",
            result.get("final_answer", ""),
            file_name="research_report.txt",
            mime="text/plain"
        )

        st.info("Each agent's output is limited to avoid Groq API token errors (max 1500 tokens per agent).")