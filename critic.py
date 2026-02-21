import logging
from core.llm import llm
from core.state import ResearchState
from core.colors import agent_message, highlight_section
from core.settings import TEXT_LIMITS

logger = logging.getLogger(__name__)

def critic_agent(state: ResearchState):
    """Review and critique research findings"""
    try:
        print(highlight_section("CRITIC AGENT STARTED", "critic"))
        logger.info(highlight_section("CRITIC AGENT STARTED", "critic"))
        
        research = state["research"][:TEXT_LIMITS.get('research', 3500)]

        prompt = f"""
        Review the research below.
        Identify weaknesses, missing points, and areas for improvement.

        Research:
        {research}
        """
        
        logger.debug(f"PROMPT SENT TO LLM:\n{prompt}")
        print(agent_message("critic", "CRITIC ANALYZING RESEARCH..."))
        logger.info("CRITIC ANALYZING RESEARCH...")
        
        response = llm.invoke(prompt)
        output = response.content
        
        print(agent_message("critic", "\nCRITIC OUTPUT:"))
        print(output)
        logger.info(f"\nCRITIC OUTPUT:\n{output}")
        logger.info("CRITIC AGENT COMPLETED\n")
        
        return {"critique": output}
        
    except Exception as e:
        error_msg = f"CRITIC AGENT ERROR: {str(e)}"
        logger.error(error_msg)
        print(agent_message("critic", error_msg))
        return {"critique": f"Error in critic agent: {str(e)}"}