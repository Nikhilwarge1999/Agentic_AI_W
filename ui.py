# import streamlit as st
# from graph.workflow import build_graph

# st.set_page_config(page_title="Research AI", layout="wide")

# st.title("🧠 Multi-Agent Research AI")

# st.markdown("""
# Enter a research topic below and click **Run** to generate a structured research report using our 4-agent pipeline.
# """)

# # Input box
# query = st.text_area("Enter research topic:", height=100)

# if st.button("Run Research AI"):
#     if not query.strip():
#         st.warning("Please enter a research topic.")
#     else:
#         with st.spinner("Generating research report... 🤖"):
#             # Build graph
#             app = build_graph()

#             # Run the pipeline
#             result = app.invoke({"query": query})

#             # Display outputs
#             st.success("✅ Research completed!")
#             st.subheader("📄 Final Research Report:")
#             st.write(result["final_answer"])


import logging
import streamlit as st
from graph.workflow import build_graph
from core.settings import get_rag_config

logger = logging.getLogger(__name__)

st.set_page_config(page_title="Advanced Research AI", layout="wide")

st.title("Multi-Agent Research AI Dashboard")
st.markdown("""
This dashboard runs a 4-agent research pipeline:
- **Planner**: Breaks your query into research steps  
- **Researcher**: Gathers detailed findings  
- **Critic**: Reviews and critiques  
- **Writer**: Produces the final structured report  

You can view each agent’s output and download the final report.
""")

# Input box
query = st.text_area("Enter your research topic:", height=100)

if st.button("Run Research AI"):
    if not query.strip():
        st.warning("Please enter a research topic.")
    else:
        try:
            with st.spinner("Running multi-agent research pipeline..."):
                # Build graph without vectorstore (standard mode)
                app = build_graph(vectorstore=None)

                # Run the pipeline
                result = app.invoke({"query": query})

            st.success("Research Completed")

            # Show outputs in expandable sections
            with st.expander("Research Plan (Planner Agent)"):
                st.write(result.get("plan", "N/A"))

            with st.expander("Research Details (Researcher Agent)"):
                st.write(result.get("research", "N/A"))

            with st.expander("Critique (Critic Agent)"):
                st.write(result.get("critique", "N/A"))

            with st.expander("Final Research Report (Writer Agent)"):
                st.write(result.get("final_answer", "N/A"))

            # Download final report
            st.download_button(
                "Download Final Report",
                result.get("final_answer", ""),
                file_name="research_report.txt",
                mime="text/plain",
                key="download_report_ui"
            )

            # Info about configuration
            st.info(f"RAG Enabled: False | Configuration: {get_rag_config()}")
            
        except Exception as e:
            st.error(f"Error running workflow: {str(e)}")
            logger.error(f"Workflow error: {str(e)}")