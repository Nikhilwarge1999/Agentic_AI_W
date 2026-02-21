import logging
from graph.workflow import build_graph
from core.config import setup_logging
from core.colors import highlight_section, success, error as format_error

if __name__ == "__main__":
    try:
        # Initialize logging
        logger = setup_logging()
        
        print("\n" + "*" * 80)
        print("*" + " " * 78 + "*")
        print("*" + " " * 15 + "AGENTIC RESEARCH WORKFLOW STARTING" + " " * 28 + "*")
        print("*" + " " * 78 + "*")
        print("*" * 80 + "\n")
        
        logger.info("\n" + "*" * 80)
        logger.info("*" + " " * 78 + "*")
        logger.info("*" + " " * 15 + "AGENTIC RESEARCH WORKFLOW STARTING" + " " * 28 + "*")
        logger.info("*" + " " * 78 + "*")
        logger.info("*" * 80 + "\n")
        
        app = build_graph()

        query = input("\nEnter research topic: ").strip()
        
        if not query:
            print(format_error("Error: Please enter a valid research topic"))
            exit(1)
        
        logger.info(f"\nUSER QUERY: {query}\n")
        print(f"\nUSER QUERY: {query}\n")
        logger.info("STARTING AGENT EXECUTION...\n")
        print("STARTING AGENT EXECUTION...\n")

        result = app.invoke({
            "query": query
        })

        logger.info("\n" + "=" * 80)
        logger.info("WORKFLOW COMPLETED SUCCESSFULLY!")
        logger.info("=" * 80 + "\n")
        
        print("\n" + success("=" * 80))
        print(success("WORKFLOW COMPLETED SUCCESSFULLY!"))
        print(success("=" * 80 + "\n"))
        
        print("\n" + "*" * 80)
        print("*" + " " * 22 + "FINAL RESEARCH REPORT" + " " * 35 + "*")
        print("*" * 80)
        print(result["final_answer"])
        print("\n" + "*" * 80)
        
    except KeyboardInterrupt:
        logger.info("\nWorkflow interrupted by user")
        print("\nWorkflow interrupted by user")
        exit(0)
    except Exception as e:
        error_msg = f"Fatal Error: {str(e)}"
        logger.error(error_msg)
        print(format_error(error_msg))
        exit(1)