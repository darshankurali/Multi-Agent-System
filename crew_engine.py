

import os
import time
from typing import Dict, Any
from datetime import datetime


def run_research_crew(
    topic: str,
    report_format: str = "Detailed Report",
    search_depth: str = "advanced",
    max_results: int = 5,
    verbose: bool = False
) -> Dict[str, Any]:
    """
    Orchestrate 3 AI agents to research, analyze, and write a report.

    Flow:
    1. Researcher Agent — Web search + data gathering
    2. Analyst Agent — Process + extract insights
    3. Writer Agent — Generate final formatted report
    """
    from crewai import Agent, Task, Crew, Process
    from crewai_tools.tools.tavily_search_tool import TavilySearchTool
    from langchain_google_genai import ChatGoogleGenerativeAI

    start_time = time.time()

    # ── LLM Setup ────────────────────────────────────────────────────────────
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.3,
        google_api_key=os.environ.get("GOOGLE_API_KEY")
    )

    # ── Tools ────────────────────────────────────────────────────────────────
    search_tool = TavilySearchResults(
        max_results=max_results,
        search_depth=search_depth,
        include_answer=True,
        include_raw_content=False,
        include_images=False,
        tavily_api_key=os.environ.get("TAVILY_API_KEY")
    )

    # ════════════════════════════════════════════════════════════════════════
    # AGENT 1 — RESEARCHER
    # Role: Autonomous web search and data gathering
    # ════════════════════════════════════════════════════════════════════════
    researcher = Agent(
        role="Senior Research Analyst",
        goal=f"Conduct comprehensive research on: {topic}. "
             f"Gather information from multiple reliable sources, "
             f"collect facts, statistics, expert opinions, and recent developments.",
        backstory="""You are a world-class research analyst with 15 years of experience 
        in gathering and synthesizing information from diverse sources. You have a talent 
        for finding the most relevant, credible, and up-to-date information on any topic.
        You are methodical, thorough, and always cite your sources clearly.
        Your research notes are detailed and well-organized.""",
        tools=[search_tool],
        llm=llm,
        verbose=verbose,
        allow_delegation=False,
        max_iter=5
    )

    # ════════════════════════════════════════════════════════════════════════
    # AGENT 2 — ANALYST
    # Role: Process research and extract actionable insights
    # ════════════════════════════════════════════════════════════════════════
    analyst = Agent(
        role="Strategic Data Analyst",
        goal=f"Analyze the research findings on: {topic}. "
             f"Identify key patterns, extract critical insights, "
             f"highlight trends, and structure the findings logically.",
        backstory="""You are an expert strategic analyst who excels at making sense 
        of complex information. You can identify patterns, spot key trends, and 
        distill massive amounts of research into clear, actionable insights.
        You think critically, question assumptions, and always provide evidence-backed 
        analysis. Your structured thinking transforms raw research into strategic intelligence.""",
        llm=llm,
        verbose=verbose,
        allow_delegation=False,
        max_iter=3
    )

    # ════════════════════════════════════════════════════════════════════════
    # AGENT 3 — WRITER
    # Role: Transform analysis into polished professional report
    # ════════════════════════════════════════════════════════════════════════
    writer = Agent(
        role="Professional Technical Writer",
        goal=f"Write a comprehensive, professional {report_format} on: {topic}. "
             f"Transform the research and analysis into a clear, engaging, "
             f"well-structured document.",
        backstory="""You are an award-winning technical writer with expertise in 
        transforming complex research and analysis into clear, compelling documents.
        You excel at structuring information logically, using precise language, 
        and adapting your writing style to the required format.
        Your reports are always professional, well-organized, and easy to understand.""",
        llm=llm,
        verbose=verbose,
        allow_delegation=False,
        max_iter=3
    )

    # ════════════════════════════════════════════════════════════════════════
    # TASK 1 — RESEARCH
    # ════════════════════════════════════════════════════════════════════════
    research_task = Task(
        description=f"""
        Conduct thorough research on the topic: "{topic}"
        
        Your research must include:
        1. Current state and overview of the topic
        2. Key facts, statistics, and data points
        3. Recent developments (2024-2025)
        4. Expert opinions and industry perspectives
        5. Major challenges and opportunities
        6. Real-world examples and case studies
        7. Future outlook and predictions
        
        Use the web search tool to gather information from multiple sources.
        Document your findings clearly with source attribution.
        """,
        expected_output="""
        A comprehensive research document containing:
        - Overview and background of the topic
        - Key statistics and data points with sources
        - Recent developments and trends
        - Expert perspectives and opinions
        - Examples and case studies
        - Challenges and opportunities
        - Future outlook
        Format as structured notes with clear sections.
        """,
        agent=researcher
    )

    # ════════════════════════════════════════════════════════════════════════
    # TASK 2 — ANALYSIS
    # ════════════════════════════════════════════════════════════════════════
    analysis_task = Task(
        description=f"""
        Analyze the research findings on: "{topic}"
        
        Your analysis must:
        1. Identify the 5 most critical insights from the research
        2. Spot key trends and patterns
        3. Evaluate the implications and significance
        4. Assess opportunities and risks
        5. Provide strategic recommendations
        6. Highlight surprising or counterintuitive findings
        7. Rank findings by importance and relevance
        
        Build your analysis on the research provided by the Researcher agent.
        Be analytical, critical, and evidence-based.
        """,
        expected_output="""
        A structured analytical report containing:
        - Top 5 Critical Insights (numbered, with explanation)
        - Key Trends Identified (3-5 trends)
        - Strategic Implications
        - Opportunities and Risks
        - Recommendations (3-5 actionable points)
        - Surprising Findings
        Each section should be clear, concise, and evidence-backed.
        """,
        agent=analyst,
        context=[research_task]  # Analyst receives Researcher's output
    )

    # ════════════════════════════════════════════════════════════════════════
    # TASK 3 — WRITING
    # ════════════════════════════════════════════════════════════════════════
    writing_task = Task(
        description=f"""
        Write a professional {report_format} on: "{topic}"
        
        Using the research and analysis provided, create a polished document that:
        1. Has a compelling executive summary
        2. Is logically structured with clear sections
        3. Presents information accessibly to a professional audience
        4. Incorporates key data and insights from the research
        5. Includes strategic recommendations
        6. Has a strong conclusion with forward-looking perspective
        
        Format: {report_format}
        Tone: Professional, authoritative, clear
        Length: Comprehensive but concise
        
        The report should be ready for immediate use by executives, 
        decision-makers, or academics.
        """,
        expected_output=f"""
        A complete, professionally formatted {report_format} with:
        - Title and Date
        - Executive Summary (2-3 paragraphs)
        - Introduction and Background
        - Key Findings (with data and evidence)
        - Analysis and Insights
        - Strategic Recommendations
        - Conclusion and Future Outlook
        
        The report should be polished, professional, and immediately usable.
        Use markdown formatting for clarity.
        """,
        agent=writer,
        context=[research_task, analysis_task]  # Writer receives both outputs
    )

    # ════════════════════════════════════════════════════════════════════════
    # CREW ASSEMBLY & EXECUTION
    # ════════════════════════════════════════════════════════════════════════
    crew = Crew(
        agents=[researcher, analyst, writer],
        tasks=[research_task, analysis_task, writing_task],
        process=Process.sequential,  # Agents work in sequence, passing outputs
        verbose=verbose
    )

    # 🚀 Launch the Crew
    result = crew.kickoff(inputs={"topic": topic})

    duration = time.time() - start_time

    # Extract individual agent outputs from task results
    research_output = research_task.output.raw if research_task.output else "Research completed"
    analysis_output = analysis_task.output.raw if analysis_task.output else "Analysis completed"
    final_report = writing_task.output.raw if writing_task.output else str(result)

    return {
        "research": research_output,
        "analysis": analysis_output,
        "report": final_report,
        "duration": f"{duration:.0f}s",
        "sources_count": max_results,
        "topic": topic,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }


# ── ALTERNATIVE: LangGraph Implementation ────────────────────────────────────
def run_research_crew_langgraph(topic: str, **kwargs) -> Dict[str, Any]:
    """
    Alternative implementation using LangGraph for more control.
    Use this if CrewAI is not available.
    """
    from langgraph.graph import StateGraph, END
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_community.tools.tavily_search import TavilySearchResults
    from langchain_core.messages import HumanMessage, SystemMessage
    from typing import TypedDict, List, Annotated
    import operator

    class ResearchState(TypedDict):
        topic: str
        research: str
        analysis: str
        report: str
        messages: Annotated[List, operator.add]

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.3)
    search = TavilySearchResults(max_results=5)

    def researcher_node(state: ResearchState) -> ResearchState:
        """Agent 1: Web research"""
        topic = state["topic"]
        results = search.invoke({"query": topic})
        research_text = "\n\n".join([
            f"Source: {r.get('url', 'Unknown')}\n{r.get('content', '')}"
            for r in results
        ])
        response = llm.invoke([
            SystemMessage(content="You are a research analyst. Synthesize the search results."),
            HumanMessage(content=f"Synthesize this research on '{topic}':\n\n{research_text}")
        ])
        return {"research": response.content, "messages": [response.content]}

    def analyst_node(state: ResearchState) -> ResearchState:
        """Agent 2: Analysis"""
        response = llm.invoke([
            SystemMessage(content="You are a strategic analyst. Extract key insights."),
            HumanMessage(content=f"Analyze this research and extract top insights:\n\n{state['research']}")
        ])
        return {"analysis": response.content, "messages": [response.content]}

    def writer_node(state: ResearchState) -> ResearchState:
        """Agent 3: Report writing"""
        response = llm.invoke([
            SystemMessage(content="You are a professional writer. Create a structured report."),
            HumanMessage(content=f"Write a professional report on '{state['topic']}' using:\n\nResearch:\n{state['research']}\n\nAnalysis:\n{state['analysis']}")
        ])
        return {"report": response.content, "messages": [response.content]}

    # Build graph
    workflow = StateGraph(ResearchState)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("analyst", analyst_node)
    workflow.add_node("writer", writer_node)

    workflow.set_entry_point("researcher")
    workflow.add_edge("researcher", "analyst")
    workflow.add_edge("analyst", "writer")
    workflow.add_edge("writer", END)

    graph = workflow.compile()

    result = graph.invoke({"topic": topic, "research": "", "analysis": "", "report": "", "messages": []})

    return {
        "research": result["research"],
        "analysis": result["analysis"],
        "report": result["report"],
        "duration": "~45s",
        "sources_count": 5,
        "topic": topic,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
