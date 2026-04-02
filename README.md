# 🤖 Multi-Agent AI Research Crew

> 3 autonomous AI agents collaborate in sequence — Research → Analyze → Write a professional report on any topic

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-Multi_Agent-purple)
![Gemini](https://img.shields.io/badge/Gemini-1.5_Pro-orange)
![Tavily](https://img.shields.io/badge/Search-Tavily-green)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)

---

## 🏗️ Multi-Agent Architecture

```
🎯 Topic Input
        ↓
┌──────────────────────────────────────┐
│  🔍 AGENT 1 — Senior Researcher      │
│  Role: Web search + data gathering   │
│  Tool: Tavily Search API             │
│  Output: Comprehensive research notes│
└──────────────────┬───────────────────┘
                   ↓ (passes output)
┌──────────────────────────────────────┐
│  📊 AGENT 2 — Strategic Analyst      │
│  Role: Extract insights + patterns   │
│  Input: Researcher's findings        │
│  Output: Structured analysis         │
└──────────────────┬───────────────────┘
                   ↓ (passes output)
┌──────────────────────────────────────┐
│  ✍️ AGENT 3 — Technical Writer       │
│  Role: Write professional report     │
│  Input: Research + Analysis          │
│  Output: Final formatted report      │
└──────────────────────────────────────┘
        ↓
📄 Downloadable Research Report
```

**Process:** Sequential (each agent receives previous agent's output)

---

## ⚙️ Setup

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/multi-agent-research-crew
cd multi-agent-research-crew

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

---

## 🔑 API Keys Required

| Service | Purpose | Cost | Link |
|---------|---------|------|------|
| Google Gemini | LLM for all 3 agents | Free | [Get Key](https://aistudio.google.com) |
| Tavily Search | Web research tool for Agent 1 | Free (1000/month) | [Get Key](https://tavily.com) |

---

## 🚀 Features

- **🤖 3 Specialized Agents** — Each with unique role, goal, and backstory
- **🔗 Sequential Pipeline** — Each agent builds on previous agent's output
- **🌐 Real Web Search** — Researcher uses Tavily for live information
- **📊 Insight Extraction** — Analyst identifies patterns and recommendations
- **📄 Multiple Formats** — Detailed Report, Executive Summary, Academic Style
- **⬇️ Export** — Download complete report as text file
- **📋 History** — Track previous research sessions

---

## 🤖 Agent Details

### Agent 1 — Senior Researcher
- **Goal:** Gather comprehensive information on the topic
- **Tools:** Tavily Search (5-10 results, advanced depth)
- **Outputs:** Research notes with facts, statistics, expert opinions, trends

### Agent 2 — Strategic Analyst
- **Goal:** Extract key insights from research
- **Outputs:** Top 5 insights, key trends, strategic recommendations
- **Context:** Receives Agent 1's full research output

### Agent 3 — Technical Writer
- **Goal:** Transform analysis into professional report
- **Formats:** Detailed Report / Executive Summary / Academic Style
- **Context:** Receives both Agent 1 and Agent 2 outputs

---

## 📁 Project Structure

```
multi-agent-research-crew/
├── app.py              ← Streamlit UI
├── crew_engine.py      ← CrewAI + LangGraph agent logic
├── requirements.txt    ← Dependencies
└── README.md
```

---

## 🔄 Alternative: LangGraph Implementation

The `crew_engine.py` also includes a `run_research_crew_langgraph()` function
using LangGraph StateGraph — use this if CrewAI is unavailable.

```python
from crew_engine import run_research_crew_langgraph
results = run_research_crew_langgraph(topic="AI in Healthcare")
```

---

## 🧠 Key Concepts Demonstrated

| Concept | Implementation |
|---------|---------------|
| **Multi-Agent Systems** | 3 specialized CrewAI agents |
| **Agent Roles** | Unique role, goal, backstory per agent |
| **Sequential Pipeline** | Output chaining via `context=[]` |
| **Tool Use** | Tavily web search tool for Researcher |
| **Agentic AI** | Autonomous task execution without human input |
| **LangGraph** | StateGraph for alternative implementation |

---

## 💡 Example Topics

- "Impact of AI in Healthcare 2025"
- "Electric Vehicle Market Trends and Future"
- "Quantum Computing Real-World Applications"
- "Future of Remote Work Post-COVID"
- "Blockchain Applications in Supply Chain"

---

## 🏷️ Tech Stack

```
Framework     : CrewAI + LangGraph (alternatives)
LLM           : Google Gemini 1.5 Pro
Search Tool   : Tavily Search API
UI            : Streamlit
Language      : Python 3.10+
```

---

*Built as a portfolio project demonstrating Agentic AI and Multi-Agent System engineering*
