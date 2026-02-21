import logging
from core.llm import llm
from core.state import ResearchState
from core.colors import agent_message, highlight_section
from core.settings import TEXT_LIMITS

logger = logging.getLogger(__name__)

def writer_agent(state: ResearchState):
    """Write final research report"""
    try:
        print(highlight_section("WRITER AGENT STARTED", "writer"))
        logger.info(highlight_section("WRITER AGENT STARTED", "writer"))
        
        research = state["research"][:TEXT_LIMITS.get('research', 3500)]
        critique = state["critique"][:TEXT_LIMITS.get('critique', 1500)]

        prompt = f"""
        Improve the research using the critique provided.
        Synthesize all information into a clear, well-structured report.

        Research:
        {research}

        Critique:
        {critique}

        Produce a final structured report (max 1200 words).
        """
        
        logger.debug(f"PROMPT SENT TO LLM:\n{prompt}")
        print(agent_message("writer", "WRITER COMPOSING FINAL REPORT..."))
        logger.info("WRITER COMPOSING FINAL REPORT...")
        
        response = llm.invoke(prompt)
        output = response.content
        
        print(agent_message("writer", "\nWRITER OUTPUT (FINAL REPORT):"))
        print(output)
        logger.info(f"\nWRITER OUTPUT (FINAL REPORT):\n{output}")
        logger.info("WRITER AGENT COMPLETED\n")
        
        return {"final_answer": output}
        
    except Exception as e:
        error_msg = f"WRITER AGENT ERROR: {str(e)}"
        logger.error(error_msg)
        print(agent_message("writer", error_msg))
        return {"final_answer": f"Error in writer agent: {str(e)}"}