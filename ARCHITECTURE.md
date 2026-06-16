# Multi-Agent System Architecture

## Overview

This POC implements a coordinated multi-agent workflow using **LangGraph** where three specialized agents work together to research, synthesize, and report on a given topic.

## Architecture Diagram

### Mermaid Diagram

```mermaid
graph TD
    A[User Query] --> B[LangGraph State Machine]
    B --> C[Research Agent]
    C --> D[Tavily Search API]
    D --> C
    C -->|research_data| E[Synthesis Agent]
    E --> F[LLM Analysis]
    F --> E
    E -->|synthesis| G[Report Agent]
    G --> H[LLM Report Generation]
    H --> G
    G -->|final_report| I[Final Output]
    
    style A fill:#e1f5ff
    style B fill:#fff4e1
    style C fill:#ffe1e1
    style D fill:#e1ffe1
    style E fill:#e1e1ff
    style F fill:#e1ffe1
    style G fill:#ffe1ff
    style H fill:#e1ffe1
    style I fill:#e1f5ff
```

### ASCII Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     Multi-Agent Workflow                        │
└─────────────────────────────────────────────────────────────────┘

                            User Query
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                     LangGraph State Machine                      │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
                    ┌───────────────────┐
                    │   Research Agent  │
                    │                   │
                    │  • Web Search     │
                    │  • Tavily API     │
                    │  • Data Collection│
                    └─────────┬─────────┘
                              │
                              │ research_data
                              ▼
                    ┌───────────────────┐
                    │  Synthesis Agent  │
                    │                   │
                    │  • Analysis       │
                    │  • Summarization  │
                    │  • Pattern ID     │
                    └─────────┬─────────┘
                              │
                              │ synthesis
                              ▼
                    ┌───────────────────┐
                    │   Report Agent    │
                    │                   │
                    │  • Formatting     │
                    │  • Structure      │
                    │  • Markdown Gen   │
                    └─────────┬─────────┘
                              │
                              │ final_report
                              ▼
                        Final Output
```

## Component Details

### 1. Research Agent
**Purpose**: Gather information from external sources

**Responsibilities**:
- Accept user query
- Perform web search using Tavily API
- Extract relevant content from search results
- Return structured research data

**Tools**:
- TavilySearchResults (web search API)
- OpenAI GPT-4o-mini (query refinement)

**Output**: List of sources with content

### 2. Synthesis Agent
**Purpose**: Analyze and synthesize research findings

**Responsibilities**:
- Process research data from Research Agent
- Identify key themes and patterns
- Highlight important findings
- Note contradictions or gaps
- Create coherent narrative

**Tools**:
- OpenAI GPT-4o-mini (analysis and synthesis)

**Output**: Structured synthesis document

### 3. Report Agent
**Purpose**: Format and structure final output

**Responsibilities**:
- Receive synthesis and research data
- Apply professional formatting
- Structure report with sections
- Generate markdown output

**Tools**:
- OpenAI GPT-4o-mini (report generation)

**Output**: Professional markdown report

## State Management

The workflow uses a shared state object (`AgentState`) that contains:

```python
class AgentState(TypedDict):
    messages: List[Message]           # Communication history
    research_data: List[str]          # Collected research
    synthesis: str                    # Synthesized analysis
    final_report: str                 # Final formatted report
    query: str                        # Original user query
    current_step: str                 # Workflow progress
```

## Agent Communication

Agents communicate through the shared state:

1. **Research Agent** → Writes to `research_data`
2. **Synthesis Agent** → Reads `research_data`, writes to `synthesis`
3. **Report Agent** → Reads `research_data` and `synthesis`, writes to `final_report`

### Message Exchange Logging

All agent communications are logged to `agent_communication.log` with:
- Timestamp for each message
- Agent identification (Research Agent, Synthesis Agent, Report Agent, Workflow)
- Message direction (→ outgoing, ← incoming)
- Data size and content summaries
- State transitions between agents

Example log format:
```
2024-06-12 10:30:45 - __main__ - INFO - [Research Agent] Starting search for query: 'AI developments'
2024-06-12 10:30:45 - __main__ - INFO - [Research Agent] → Message sent to Tavily Search API
2024-06-12 10:30:47 - __main__ - INFO - [Research Agent] ← Received 5 search results from Tavily
2024-06-12 10:30:47 - __main__ - INFO - [Research Agent] → Sending research_data to Synthesis Agent
2024-06-12 10:30:47 - __main__ - INFO - [Workflow] Transition: Research Agent → Synthesis Agent
```

## Workflow Orchestration

LangGraph manages the workflow:

1. **Entry Point**: Research Agent
2. **Transitions**: Sequential (Research → Synthesis → Report)
3. **Termination**: After Report Agent completes
4. **State Persistence**: Maintained across agent executions

## External Integration

**Tavily Search API**:
- Provides real-time web search capabilities
- Returns structured search results with URLs and content
- Configurable number of results (default: 5)

## Technology Stack

- **LangGraph**: Workflow orchestration and state management
- **LangChain**: LLM integration and tool management
- **OpenAI GPT-4o-mini**: Language model for agent reasoning
- **Tavily**: Web search API integration
- **Python**: Implementation language

## Key Design Patterns

1. **Specialized Agents**: Each agent has a single, well-defined responsibility
2. **Shared State**: Agents communicate through a common state object
3. **Sequential Flow**: Linear progression through workflow stages
4. **Tool Integration**: External APIs integrated as agent tools
5. **Type Safety**: TypedDict for state structure validation

## Advantages of This Architecture

- **Modularity**: Each agent can be modified independently
- **Scalability**: Easy to add new agents or parallel workflows
- **Observability**: Clear state transitions and agent outputs
- **Flexibility**: Can be extended with additional tools or agents
- **Maintainability**: Clean separation of concerns
