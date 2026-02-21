import logging
from core.llm import llm
from core.state import ResearchState
from core.colors import agent_message, highlight_section
from core.settings import TEXT_LIMITS, get_rag_config
from tools.rag_retriever import query_rag_store
from tools.search import web_search, is_search_enabled

logger = logging.getLogger(__name__)

def researcher_agent(state: ResearchState):
    """Gather research findings using RAG and web search"""
    try:
        print(highlight_section("RESEARCHER AGENT STARTED", "researcher"))
        logger.info(highlight_section("RESEARCHER AGENT STARTED", "researcher"))
        
        plan = state["plan"][:TEXT_LIMITS.get('plan', 3000)]
        user_query = state["query"]

        # Track what tools were used
        tools_used = []
        
        # 1. RAG context from uploaded PDFs
        rag_context = ""
        rag_used = False
        vectorstore = state.get("vectorstore")
        if vectorstore and get_rag_config('enabled'):
            try:
                logger.info("Retrieving context from uploaded documents (RAG)...")
                print(agent_message("researcher", "[TOOL] Using RAG - Document Retrieval..."))
                rag_context, _ = query_rag_store(vectorstore, user_query, top_k=get_rag_config('top_k'))
                rag_used = True
                tools_used.append("RAG")
                logger.info("[RAG USED] Documents retrieved successfully")
            except Exception as e:
                logger.warning(f"RAG retrieval failed: {str(e)}")
                rag_context = ""
        
        if not rag_used:
            logger.info("[RAG NOT USED] No vectorstore available")

        # 2. Web search context
        search_results = ""
        search_used = False
        if is_search_enabled():
            try:
                logger.info("Running web search...")
                print(agent_message("researcher", "[TOOL] Using Web Search..."))
                search_results = web_search(user_query)
                search_used = "[WEB SEARCH DISABLED" not in search_results
                if search_used:
                    tools_used.append("WEB_SEARCH")
                    logger.info("[WEB SEARCH USED] Results retrieved successfully")
                else:
                    logger.info("[WEB SEARCH NOT USED] Search tool is disabled")
            except Exception as e:
                logger.warning(f"Web search failed: {str(e)}")
        else:
            logger.info("[WEB SEARCH NOT USED] Search API not configured")

        # 3. Construct prompt for LLM
        prompt = f"""
        You are a deep researcher.
        Follow this research plan and provide detailed findings.
        Include relevant context from documents and web searches.

        Plan:
        {plan}

        Document Context:
        {rag_context}

        Web Search Results:
        {search_results}
        """

        logger.debug(f"PROMPT SENT TO LLM:\n{prompt}")
        
        # Show which tools were used
        if tools_used:
            logger.info(f"[TOOLS USED] {', '.join(tools_used)}")
            print(agent_message("researcher", f"[TOOLS USED] {', '.join(tools_used)}"))
        else:
            logger.info("[NO EXTERNAL TOOLS USED] Using plan-based research only")
            print(agent_message("researcher", "[NO EXTERNAL TOOLS USED] Using plan-based research only"))
        
        print(agent_message("researcher", "RESEARCHER THINKING AND RESEARCHING..."))
        logger.info("RESEARCHER THINKING AND RESEARCHING...")
        
        response = llm.invoke(prompt)
        output = response.content
        
        print(agent_message("researcher", "\nRESEARCHER OUTPUT:"))
        print(output)
        logger.info(f"\nRESEARCHER OUTPUT:\n{output}")
        logger.info("RESEARCHER AGENT COMPLETED\n")
        
        return {
            "research": output,
            "rag_context": rag_context,
            "web_context": search_results,
            "tools_used": ', '.join(tools_used) if tools_used else "NONE"
        }
        
    except Exception as e:
        error_msg = f"RESEARCHER AGENT ERROR: {str(e)}"
        logger.error(error_msg)
        print(agent_message("researcher", error_msg))
        return {"research": f"Error in researcher agent: {str(e)}"}