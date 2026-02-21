import logging
from langgraph.graph import StateGraph, END
from core.state import ResearchState
from core.colors import highlight_section

from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.critic import critic_agent
from agents.writer import writer_agent

logger = logging.getLogger(__name__)

def build_graph(vectorstore=None):
    """Build and return the compiled research workflow graph"""
    try:
        print(highlight_section("BUILDING AGENTIC WORKFLOW", "info"))
        logger.info("\n" + "#" * 80)
        logger.info("# BUILDING AGENTIC WORKFLOW")
        logger.info("#" * 80 + "\n")
        
        graph = StateGraph(ResearchState)

        graph.add_node("planner", planner_agent)
        graph.add_node("researcher", researcher_agent)
        graph.add_node("critic", critic_agent)
        graph.add_node("writer", writer_agent)

        graph.set_entry_point("planner")

        graph.add_edge("planner", "researcher")
        graph.add_edge("researcher", "critic")
        graph.add_edge("critic", "writer")
        graph.add_edge("writer", END)
        
        logger.info("WORKFLOW GRAPH BUILT SUCCESSFULLY")
        logger.info("PIPELINE: planner -> researcher -> critic -> writer\n")
        print("PIPELINE: planner -> researcher -> critic -> writer\n")

        compiled_graph = graph.compile()
        
        # Return wrapper that injects vectorstore into state
        return create_graph_wrapper(compiled_graph, vectorstore)
        
    except Exception as e:
        logger.error(f"Error building graph: {str(e)}")
        raise

def create_graph_wrapper(graph, vectorstore):
    """Create a wrapper that injects vectorstore into initial state"""
    class GraphWrapper:
        def __init__(self, graph, vectorstore):
            self.graph = graph
            self.vectorstore = vectorstore
        
        def invoke(self, initial_state):
            """Invoke graph with vectorstore injected"""
            if self.vectorstore:
                initial_state['vectorstore'] = self.vectorstore
            return self.graph.invoke(initial_state)
    
    return GraphWrapper(graph, vectorstore)