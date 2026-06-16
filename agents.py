from typing import TypedDict, List, Annotated
import logging
from datetime import datetime
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.graph.message import add_messages
from config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('agent_communication.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# State definition for the multi-agent workflow
class AgentState(TypedDict):
    messages: Annotated[List, add_messages]
    research_data: List[str]
    synthesis: str
    final_report: str
    query: str
    current_step: str

class ResearchAgent:
    """Agent responsible for searching and gathering information"""
    
    def __init__(self):
        # self.llm = ChatOpenRouter(
        #     model=Config.MODEL_NAME,
        #     temperature=Config.TEMPERATURE,
        #     api_key=Config.OPENAI_API_KEY
        # )

        self.llm = ChatOpenRouter(model='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free'
        , temperature=Config.TEMPERATURE,
             api_key=Config.OPENAI_API_KEY)
        self.search_tool = TavilySearchResults(
            max_results=Config.MAX_SEARCH_RESULTS,
            api_key=Config.TAVILY_API_KEY
        )
    
    def search(self, query: str) -> List[str]:
        """Perform web search and return results"""
        logger.info(f"[Research Agent] Starting search for query: '{query}'")
        logger.info(f"[Research Agent] → Message sent to Tavily Search API")
        
        print(f"🔍 Research Agent: Searching for '{query}'")
        results = self.search_tool.invoke({"query": query})
        
        logger.info(f"[Research Agent] ← Received {len(results)} search results from Tavily")
        
        # Extract relevant information from search results
        research_data = []
        for i, result in enumerate(results):
            if isinstance(result, dict):
                content = result.get("content", "")
                url = result.get("url", "")
                research_data.append(f"Source: {url}\nContent: {content}")
                logger.info(f"[Research Agent] Source {i+1}: {url}")
        
        print(f"📊 Research Agent: Found {len(research_data)} relevant sources")
        logger.info(f"[Research Agent] Search completed. Total sources: {len(research_data)}")
        logger.info(f"[Research Agent] → Sending research_data to Synthesis Agent")
        
        return research_data
    
    def refine_search_query(self, original_query: str, previous_results: List[str]) -> str:
        """Refine search query based on previous results"""
        prompt = f"""
        Original query: {original_query}
        
        Previous research findings:
        {chr(10).join(previous_results[:3])}
        
        Based on the previous results, suggest a refined search query to find more specific or complementary information.
        Return only the refined query, no explanation.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return response.content.strip()

class SynthesisAgent:
    """Agent responsible for synthesizing and summarizing research data"""
    
    def __init__(self):
        self.llm = ChatOpenRouter(model='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free'
        , temperature=Config.TEMPERATURE,
             api_key=Config.OPENAI_API_KEY)
    
    def synthesize(self, query: str, research_data: List[str]) -> str:
        """Synthesize research data into a coherent summary"""
        logger.info(f"[Synthesis Agent] ← Received research_data from Research Agent (sources: {len(research_data)})")
        logger.info(f"[Synthesis Agent] Starting synthesis for query: '{query}'")
        
        print("🧠 Synthesis Agent: Analyzing and synthesizing research data")
        
        research_text = "\n\n---\n\n".join(research_data)
        
        prompt = f"""
        You are a research synthesis expert. Your task is to analyze the following research data 
        and create a comprehensive synthesis that addresses the original query.
        
        Original Query: {query}
        
        Research Data:
        {research_text}
        
        Create a synthesis that:
        1. Identifies key themes and patterns
        2. Highlights important findings
        3. Notes any contradictions or gaps
        4. Provides a coherent narrative
        5. Cites sources appropriately
        
        Format your response as a well-structured synthesis with clear sections.
        """
        
        logger.info(f"[Synthesis Agent] → Sending prompt to LLM for synthesis")
        response = self.llm.invoke([
            SystemMessage(content="You are an expert research analyst and synthesizer."),
            HumanMessage(content=prompt)
        ])
        
        logger.info(f"[Synthesis Agent] ← Received synthesis from LLM (length: {len(response.content)} chars)")
        print("✅ Synthesis Agent: Synthesis completed")
        logger.info(f"[Synthesis Agent] → Sending synthesis to Report Agent")
        
        return response.content

class ReportAgent:
    """Agent responsible for formatting the final report"""
    
    def __init__(self):
        self.llm = ChatOpenRouter(model='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free'
        , temperature=Config.TEMPERATURE,
             api_key=Config.OPENAI_API_KEY)
    
    def generate_report(self, query: str, synthesis: str, research_data: List[str]) -> str:
        """Generate a well-formatted final report"""
        logger.info(f"[Report Agent] ← Received synthesis from Synthesis Agent (length: {len(synthesis)} chars)")
        logger.info(f"[Report Agent] ← Received research_data from Research Agent (sources: {len(research_data)})")
        logger.info(f"[Report Agent] Starting report generation for query: '{query}'")
        
        print("📝 Report Agent: Generating final report")
        
        prompt = f"""
        You are a professional report writer. Create a comprehensive, well-formatted report 
        based on the synthesis and research data provided.
        
        Original Query: {query}
        
        Synthesis:
        {synthesis}
        
        Create a report with the following structure:
        1. Executive Summary
        2. Introduction (context and objectives)
        3. Key Findings
        4. Analysis and Insights
        5. Conclusion
        6. References
        
        Use markdown formatting with appropriate headers, bullet points, and emphasis.
        Make the report professional, clear, and actionable.
        """
        
        logger.info(f"[Report Agent] → Sending prompt to LLM for report generation")
        response = self.llm.invoke([
            SystemMessage(content="You are an expert technical writer and report generator."),
            HumanMessage(content=prompt)
        ])
        
        logger.info(f"[Report Agent] ← Received final report from LLM (length: {len(response.content)} chars)")
        print("✅ Report Agent: Final report generated")
        logger.info(f"[Report Agent] Workflow completed. Final report ready.")
        
        return response.content
