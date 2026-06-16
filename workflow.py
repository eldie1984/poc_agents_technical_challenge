from typing import Literal
import logging
from langgraph.graph import StateGraph, END
from agents import AgentState, ResearchAgent, SynthesisAgent, ReportAgent

logger = logging.getLogger(__name__)

class MultiAgentWorkflow:
    """Multi-agent workflow using LangGraph"""
    
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.synthesis_agent = SynthesisAgent()
        self.report_agent = ReportAgent()
        
        # Build the workflow graph
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(AgentState)
        
        # Add nodes (agents)
        workflow.add_node("researcher", self._research_node)
        workflow.add_node("synthesizer", self._synthesis_node)
        workflow.add_node("reporter", self._report_node)
        
        # Set entry point
        workflow.set_entry_point("researcher")
        
        # Add edges (agent transitions)
        workflow.add_edge("researcher", "synthesizer")
        workflow.add_edge("synthesizer", "reporter")
        workflow.add_edge("reporter", END)
        
        return workflow.compile()
    
    def _research_node(self, state: AgentState) -> AgentState:
        """Research agent node"""
        logger.info("[Workflow] Entering Research Agent node")
        logger.info(f"[Workflow] Current state: query='{state['query']}', step='{state['current_step']}'")
        
        query = state["query"]
        
        # Perform initial search
        research_data = self.research_agent.search(query)
        
        # Update state
        state["research_data"] = research_data
        state["current_step"] = "research_completed"
        
        logger.info(f"[Workflow] Exiting Research Agent node. State updated: research_data={len(research_data)} items, step='research_completed'")
        logger.info("[Workflow] Transition: Research Agent → Synthesis Agent")
        
        return state
    
    def _synthesis_node(self, state: AgentState) -> AgentState:
        """Synthesis agent node"""
        logger.info("[Workflow] Entering Synthesis Agent node")
        logger.info(f"[Workflow] Current state: query='{state['query']}', step='{state['current_step']}', research_data={len(state['research_data'])} items")
        
        query = state["query"]
        research_data = state["research_data"]
        
        # Synthesize research data
        synthesis = self.synthesis_agent.synthesize(query, research_data)
        
        # Update state
        state["synthesis"] = synthesis
        state["current_step"] = "synthesis_completed"
        
        logger.info(f"[Workflow] Exiting Synthesis Agent node. State updated: synthesis_length={len(synthesis)} chars, step='synthesis_completed'")
        logger.info("[Workflow] Transition: Synthesis Agent → Report Agent")
        
        return state
    
    def _report_node(self, state: AgentState) -> AgentState:
        """Report agent node"""
        logger.info("[Workflow] Entering Report Agent node")
        logger.info(f"[Workflow] Current state: query='{state['query']}', step='{state['current_step']}', synthesis_length={len(state['synthesis'])} chars")
        
        query = state["query"]
        synthesis = state["synthesis"]
        research_data = state["research_data"]
        
        # Generate final report
        final_report = self.report_agent.generate_report(query, synthesis, research_data)
        
        # Update state
        state["final_report"] = final_report
        state["current_step"] = "report_completed"
        
        logger.info(f"[Workflow] Exiting Report Agent node. State updated: report_length={len(final_report)} chars, step='report_completed'")
        logger.info("[Workflow] Transition: Report Agent → END")
        
        return state
    
    def run(self, query: str) -> AgentState:
        """Execute the multi-agent workflow"""
        logger.info("="*60)
        logger.info("[Workflow] Starting Multi-Agent Workflow")
        logger.info(f"[Workflow] Initial query: '{query}'")
        logger.info("="*60)
        
        print("\n" + "="*60)
        print("🚀 Starting Multi-Agent Workflow")
        print("="*60 + "\n")
        
        # Initialize state
        initial_state: AgentState = {
            "messages": [],
            "research_data": [],
            "synthesis": "",
            "final_report": "",
            "query": query,
            "current_step": "initialized"
        }
        
        logger.info(f"[Workflow] Initial state created: {initial_state['current_step']}")
        
        # Execute workflow
        final_state = self.workflow.invoke(initial_state)
        
        logger.info("="*60)
        logger.info("[Workflow] Multi-Agent Workflow Completed Successfully")
        logger.info(f"[Workflow] Final state: {final_state['current_step']}")
        logger.info(f"[Workflow] Statistics: sources={len(final_state['research_data'])}, synthesis_length={len(final_state['synthesis'])}, report_length={len(final_state['final_report'])}")
        logger.info("="*60)
        
        print("\n" + "="*60)
        print("✅ Multi-Agent Workflow Completed")
        print("="*60 + "\n")
        
        return final_state
    
    def get_graph_description(self) -> str:
        """Get a textual description of the workflow graph"""
        return """
Multi-Agent Workflow Architecture:
==================================

1. Research Agent (researcher)
   - Input: User query
   - Action: Performs web search using Tavily
   - Output: Research data (list of sources and content)
   - Transition: → Synthesizer

2. Synthesis Agent (synthesizer)
   - Input: Query + Research data
   - Action: Analyzes and synthesizes information
   - Output: Coherent synthesis with key findings
   - Transition: → Reporter

3. Report Agent (reporter)
   - Input: Query + Synthesis + Research data
   - Action: Formats and structures final report
   - Output: Professional markdown report
   - Transition: → END

Flow: User Query → Researcher → Synthesizer → Reporter → Final Report
        """
