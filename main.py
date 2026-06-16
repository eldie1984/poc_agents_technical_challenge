"""
Multi-Agent Research System POC
================================

This POC demonstrates a coordinated multi-agent workflow using LangGraph.
Three agents work together to research, synthesize, and report on a topic.

Architecture:
- Research Agent: Gathers information via web search
- Synthesis Agent: Analyzes and synthesizes findings
- Report Agent: Formats the final output

Usage:
    python main.py "your research query here"
"""

import sys
from workflow import MultiAgentWorkflow

def main():
    # Get query from command line or use default
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = "What are the latest developments in artificial intelligence in 2024?"
        print(f"No query provided. Using default: '{query}'")
    
    # Initialize workflow
    workflow = MultiAgentWorkflow()
    
    # Print workflow description
    print(workflow.get_graph_description())
    
    # Execute workflow
    result = workflow.run(query)
    
    # Display results
    print("\n" + "="*60)
    print("📋 FINAL REPORT")
    print("="*60 + "\n")
    print(result["final_report"])
    
    print("\n" + "="*60)
    print("📊 WORKFLOW STATISTICS")
    print("="*60)
    print(f"Query: {result['query']}")
    print(f"Research Sources: {len(result['research_data'])}")
    print(f"Final Step: {result['current_step']}")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
