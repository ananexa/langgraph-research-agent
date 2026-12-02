# 🤖 Self-Correcting Research & Writing Agent (LangGraph)

An autonomous, multi-step AI research and writing agent built with LangGraph, Groq API, DuckDuckGo Search, and Streamlit. Unlike linear LLM chains, this agent uses a stateful cyclic graph to search the web, draft structured reports, evaluate quality, and self-correct before delivering the final output.

![Demo Screenshot](demo.png)

---

## 🧠 Agent Architecture & Workflow

The agent operates as a stateful directed graph (StateGraph) with three specialized nodes and a conditional self-correction loop:

[User Topic] 
     │
     ▼
🔍 Researcher Node (DuckDuckGo Web Search)
     │
     ▼
✍️ Writer Node (Drafts / Revises Report via Groq LLM) ◄───┐
     │                                                   │ (If incomplete)
     ▼                                                   │
🧐 Reviewer Node (Quality & Completeness Check) ─────────┘
     │
     ▼ (APPROVED)
✅ Final Report Output
---

## ✨ Key Features
- Agentic Workflow (LangGraph): Uses shared AgentState and conditional routing (add_conditional_edges) for iterative self-correction.
- Live Web Research: Integrates DuckDuckGo Search as an external tool to gather up-to-date context.
- Automated Quality Control: A dedicated Reviewer node critiques the generated draft and triggers automatic rewrites if key details are missing.
- Bilingual Capability: Supports research and report generation in both Persian (فارسی) and English.
- Execution Trace UI: Displays real-time step-by-step agent decisions in Streamlit.

---

## 🛠️ Tech Stack
- Orchestration: LangGraph & LangChain
- LLM Inference: Groq API (openai/gpt-oss-20b)
- Search Tool: DuckDuckGo Search (langchain-community)
- Frontend UI: Streamlit
- Language: Python

---

## 📂 Project Structure

langgraph-research-agent/
├── app.py              # Streamlit web interface & execution log viewer
├── agent_graph.py      # LangGraph state, nodes, conditional edges & workflow compilation
├── requirements.txt    # Python dependencies
├── demo.png            # Application screenshot
└── .gitignore          # Excluded environment and cache files
---

## 💻 Core Graph Implementation (agent_graph.py)

workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher_node)
workflow.add_node("writer", writer_node)
workflow.add_node("reviewer", reviewer_node)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")

workflow.add_conditional_edges(
    "reviewer",
    should_continue,
    {
        "rewrite": "writer",  # Self-correction loop
        "end": END
    }
)

app_graph = workflow.compile()
---

## 🚀 Getting Started

### 1. Clone the Repository
git clone [https://github.com/ananexa/langgraph-research-agent.git](https://github.com/ananexa/langgraph-research-agent.git)
cd langgraph-research-agent
### 2. Create Virtual Environment & Install Dependencies
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
### 3. Configure Environment Variables
Create a .env file in the project root and add your Groq API key:
GROQ_API_KEY=your_groq_api_key_here
### 4. Run the Application
streamlit run app.py