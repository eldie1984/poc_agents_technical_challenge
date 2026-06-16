# Multi-Agent Research System POC

A proof-of-concept implementation of a coordinated multi-agent workflow using **LangGraph**. Three specialized agents work together to research, synthesize, and report on any given topic.

## 🎯 Purpose

This POC demonstrates:
- **Agent Communication**: How agents share information through a common state
- **Cooperation**: Sequential collaboration between specialized agents
- **Decision Making**: Each agent makes autonomous decisions within its domain
- **External Integration**: Web search API integration for real-time data
- **Workflow Orchestration**: LangGraph-based state machine for agent coordination
- **Message Logging**: Complete traceability of agent message exchanges
- **Architecture Visualization**: Mermaid diagram for system architecture

## 🏗️ Architecture

The system implements a **Research → Synthesis → Report** flow:

```
User Query → Research Agent → Synthesis Agent → Report Agent → Final Report
```

### Agents

1. **Research Agent**: Gathers information via web search (Tavily API)
2. **Synthesis Agent**: Analyzes and synthesizes research findings
3. **Report Agent**: Formats and structures the final output

For detailed architecture documentation, see [ARCHITECTURE.md](ARCHITECTURE.md).

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- OpenAI API key
- Tavily API key (free tier available at [tavily.com](https://tavily.com))

### Installation

1. Clone or download this project

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### Usage

Run with a custom query:
```bash
python main.py "What are the latest developments in quantum computing?"
```

Run with the default query:
```bash
python main.py
```

## 📁 Project Structure

```
multi-agent-poc/
├── agents.py              # Agent implementations (Research, Synthesis, Report)
├── workflow.py            # LangGraph workflow orchestration
├── config.py              # Configuration management
├── main.py                # Entry point and CLI interface
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── ARCHITECTURE.md       # Detailed architecture documentation
```

## 🔧 Configuration

Edit `config.py` to customize:

- **Model**: Change the OpenAI model (default: `gpt-4o-mini`)
- **Temperature**: Adjust creativity/randomness (default: `0.7`)
- **Search Results**: Number of search results (default: `5`)
- **Iterations**: Max research iterations (default: `3`)

## 📊 Example Output

```
============================================================
🚀 Starting Multi-Agent Workflow
============================================================

🔍 Research Agent: Searching for 'latest AI developments 2024'
📊 Research Agent: Found 5 relevant sources
🧠 Synthesis Agent: Analyzing and synthesizing research data
✅ Synthesis Agent: Synthesis completed
📝 Report Agent: Generating final report
✅ Report Agent: Final report generated

============================================================
✅ Multi-Agent Workflow Completed
============================================================

============================================================
📋 FINAL REPORT
============================================================

# Executive Summary
[Generated report content...]

============================================================
📊 WORKFLOW STATISTICS
============================================================
Query: latest AI developments 2024
Research Sources: 5
Final Step: report_completed
============================================================
```

## 🛠️ Technology Stack

- **LangGraph**: Workflow orchestration and state management
- **LangChain**: LLM integration and tool management
- **OpenAI GPT-4o-mini**: Language model for agent reasoning
- **Tavily**: Web search API integration
- **Python**: Implementation language

## 🔍 How It Works

1. **User Input**: You provide a research query
2. **Research Phase**: The Research Agent searches the web using Tavily API
3. **Synthesis Phase**: The Synthesis Agent analyzes the collected data
4. **Report Phase**: The Report Agent formats the findings into a professional report
5. **Output**: A comprehensive markdown report is generated

## 🎓 Key Concepts Demonstrated

- **Multi-Agent Systems**: Coordinated agent workflows
- **State Management**: Shared state across agents
- **Tool Integration**: External API integration
- **Sequential Processing**: Linear agent workflows
- **Type Safety**: Typed state structures

## 🚧 Limitations

- Sequential execution (no parallel processing)
- Single research iteration per query
- No persistent storage
- No user interaction during workflow
- Limited to web search as external tool

## 🔮 Future Enhancements

- Add parallel agent execution
- Implement iterative research refinement
- Add vector database integration
- Support for multiple external tools
- Interactive workflow with user feedback
- Persistent state storage
- Web UI for workflow visualization

## 📝 License

This is a proof-of-concept project for educational purposes.

## 🤝 Contributing

This is a POC, but feel free to fork and experiment with different agent configurations, workflows, and integrations.

## 📚 Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [Tavily API](https://docs.tavily.com/)
- [OpenAI API](https://platform.openai.com/docs)
