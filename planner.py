import logging
from core.llm import llm
from core.state import ResearchState
from core.colors import agent_message, highlight_section
from core.settings import TEXT_LIMITS

logger = logging.getLogger(__name__)

def planner_agent(state: ResearchState):
    """Plan research steps for the given query"""
    try:
        print(highlight_section("PLANNER AGENT STARTED", "planner"))
        logger.info(highlight_section("PLANNER AGENT STARTED", "planner"))
        
        prompt = f"""
        You are a research planner.
        Break this query into structured research steps.

        Query:
        {state['query']}
        """
        
        logger.debug(f"PROMPT SENT TO LLM:\n{prompt}")
        print(agent_message("planner", "PLANNER THINKING..."))
        logger.info("PLANNER THINKING...")
        
        response = llm.invoke(prompt)
        output = response.content
        
        print(agent_message("planner", "\nPLANNER OUTPUT:"))
        print(output)
        logger.info(f"\nPLANNER OUTPUT:\n{output}")
        logger.info("PLANNER AGENT COMPLETED\n")
        
        return {"plan": output}
        
    except Exception as e:
        error_msg = f"PLANNER AGENT ERROR: {str(e)}"
        logger.error(error_msg)
        print(agent_message("planner", error_msg))
        return {"plan": f"Error in planner agent: {str(e)}"}