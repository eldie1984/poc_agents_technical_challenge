import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    
    # Model configuration
    MODEL_NAME = "gpt-4o-mini"
    TEMPERATURE = 0.7
    
    # Agent configurations
    MAX_SEARCH_RESULTS = 5
    MAX_RESEARCH_ITERATIONS = 3
