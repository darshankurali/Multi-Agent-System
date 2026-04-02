


import streamlit as st
import os
import time
from datetime import datetime

# ── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent AI Crew",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Outfit:wght@300;400;500;600;700&display=swap');

:root {
    --bg: #050810;
    --surface: #0c1220;
    --card: #111827;
    --border: rgba(99,102,241,0.2);
    --indigo: #6366f1;
    --violet: #8b5cf6;
    --emerald: #10b981;
    --amber: #f59e0b;
    --rose: #f43f5e;
    --sky: #38bdf8;
    --text: #e2e8f0;
    --muted: #64748b;
}

.stApp { background: var(--bg); font-family: 'Outfit', sans-serif; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}

/* Hero */
.hero {
    background: linear-gradient(135deg, #0c1220 0%, #130a1f 50%, #0a1520 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 20% 50%, rgba(99,102,241,0.08) 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, rgba(139,92,246,0.06) 0%, transparent 40%);
    pointer-events: none;
}
.hero-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6366f1, #8b5cf6, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 0.5rem 0;
}
.hero-sub { color: var(--muted); font-size: 1rem; margin: 0; }

/* Agent Cards */
.agent-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.5rem 0;
}
.agent-card {
    background: var(--card);
    border-radius: 14px;
    padding: 1.2rem;
    position: relative;
    overflow: hidden;
    transition: transform 0.3s ease;
}
.agent-card:hover { transform: translateY(-3px); }
.agent-card-researcher { border: 1px solid rgba(99,102,241,0.4); }
.agent-card-analyst { border: 1px solid rgba(245,158,11,0.4); }
.agent-card-writer { border: 1px solid rgba(16,185,129,0.4); }
.agent-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
}
.agent-card-researcher::before { background: linear-gradient(90deg, #6366f1, #8b5cf6); }
.agent-card-analyst::before { background: linear-gradient(90deg, #f59e0b, #ef4444); }
.agent-card-writer::before { background: linear-gradient(90deg, #10b981, #06b6d4); }
.agent-icon {
    font-size: 1.8rem;
    margin-bottom: 0.6rem;
    display: block;
}
.agent-name {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 0.3rem;
}
.agent-researcher .agent-name { color: #6366f1; }
.agent-analyst .agent-name { color: #f59e0b; }
.agent-writer .agent-name { color: #10b981; }
.agent-desc { color: var(--muted); font-size: 0.8rem; line-height: 1.5; }
.agent-tools {
    margin-top: 0.6rem;
    display: flex;
    flex-wrap: wrap;
    gap: 4px;
}
.tool-tag {
    font-size: 0.65rem;
    padding: 2px 8px;
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
}

/* Status / Progress */
.phase-indicator {
    display: flex;
    gap: 0;
    margin: 1.5rem 0;
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid var(--border);
}
.phase-step {
    flex: 1;
    padding: 0.6rem 0.5rem;
    text-align: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    transition: all 0.3s;
}
.phase-idle { background: var(--card); color: var(--muted); }
.phase-active {
    background: linear-gradient(135deg, rgba(99,102,241,0.3), rgba(139,92,246,0.2));
    color: #a5b4fc;
    border-left: 1px solid rgba(99,102,241,0.4);
}
.phase-done {
    background: rgba(16,185,129,0.1);
    color: #34d399;
    border-left: 1px solid rgba(16,185,129,0.3);
}

/* Output Cards */
.output-section {
    background: var(--card);
    border-radius: 14px;
    border: 1px solid var(--border);
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.output-header {
    padding: 0.8rem 1.2rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    border-bottom: 1px solid var(--border);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 2px;
}
.output-researcher { border-left: 3px solid #6366f1; }
.output-analyst { border-left: 3px solid #f59e0b; }
.output-writer { border-left: 3px solid #10b981; }
.header-researcher { color: #818cf8; }
.header-analyst { color: #fbbf24; }
.header-writer { color: #34d399; }
.output-body {
    padding: 1.2rem;
    color: var(--text);
    font-size: 0.88rem;
    line-height: 1.8;
    white-space: pre-wrap;
}

/* Topic Input */
.topic-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #6366f1;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 0.5rem;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    padding: 0.7rem 2rem !important;
    letter-spacing: 1px !important;
    transition: all 0.3s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 30px rgba(99,102,241,0.4) !important;
}

/* Example Topics */
.example-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
    margin: 0.5rem 0;
}
.example-topic {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.5rem 0.8rem;
    font-size: 0.78rem;
    color: var(--muted);
    cursor: pointer;
    transition: all 0.2s;
}
.example-topic:hover {
    border-color: var(--indigo);
    color: var(--text);
}

/* Stats bar */
.stats-bar {
    display: flex;
    gap: 1rem;
    margin: 1rem 0;
}
.stat-pill {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 0.3rem 1rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: var(--muted);
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.stat-value { color: var(--indigo); font-weight: 600; }

/* Input */
.stTextArea > div > div > textarea {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 10px !important;
    font-family: 'Outfit', sans-serif !important;
}
.stTextArea > div > div > textarea:focus {
    border-color: var(--indigo) !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.15) !important;
}

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-thumb { background: var(--indigo); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)


# ── Session State ─────────────────────────────────────────────────────────────
if "results" not in st.session_state:
    st.session_state.results = None
if "is_running" not in st.session_state:
    st.session_state.is_running = False
if "history" not in st.session_state:
    st.session_state.history = []
if "phase" not in st.session_state:
    st.session_state.phase = "idle"  # idle | researching | analyzing | writing | done


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1 class="hero-title">🤖 Multi-Agent AI Research Crew</h1>
    <p class="hero-sub">
        3 autonomous AI agents collaborate — Research → Analyze → Write Professional Report
    </p>
</div>
""", unsafe_allow_html=True)


# ── Agent Cards ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="agent-grid">
    <div class="agent-card agent-card-researcher">
        <span class="agent-icon">🔍</span>
        <div class="agent-name agent-researcher">Agent 1 — Researcher</div>
        <p class="agent-desc">
            Autonomously searches the web for comprehensive information on the given topic.
            Gathers data from multiple sources and compiles detailed research notes.
        </p>
        <div class="agent-tools">
            <span class="tool-tag" style="background:rgba(99,102,241,0.15);color:#818cf8;">Tavily Search</span>
            <span class="tool-tag" style="background:rgba(99,102,241,0.15);color:#818cf8;">Web Scraping</span>
        </div>
    </div>
    <div class="agent-card agent-card-analyst">
        <span class="agent-icon">📊</span>
        <div class="agent-name agent-analyst">Agent 2 — Analyst</div>
        <p class="agent-desc">
            Processes and analyzes the research findings. Extracts key insights,
            identifies patterns, and structures information for clarity.
        </p>
        <div class="agent-tools">
            <span class="tool-tag" style="background:rgba(245,158,11,0.15);color:#fbbf24;">Data Analysis</span>
            <span class="tool-tag" style="background:rgba(245,158,11,0.15);color:#fbbf24;">Reasoning</span>
        </div>
    </div>
    <div class="agent-card agent-card-writer">
        <span class="agent-icon">✍️</span>
        <div class="agent-name agent-writer">Agent 3 — Writer</div>
        <p class="agent-desc">
            Transforms the analysis into a professional, well-structured report
            ready for presentation or submission.
        </p>
        <div class="agent-tools">
            <span class="tool-tag" style="background:rgba(16,185,129,0.15);color:#34d399;">Report Writing</span>
            <span class="tool-tag" style="background:rgba(16,185,129,0.15);color:#34d399;">Formatting</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace; font-size:0.7rem;
         color:#6366f1; text-transform:uppercase; letter-spacing:3px;
         margin-bottom:1rem; padding-bottom:0.5rem;
         border-bottom:1px solid rgba(99,102,241,0.2);">
        ⚙ CONFIGURATION
    </div>
    """, unsafe_allow_html=True)

    gemini_key = st.text_input("🔑 Gemini API Key", type="password",
                                placeholder="AIzaSy...",
                                help="aistudio.google.com — Free")
    tavily_key = st.text_input("🔑 Tavily API Key", type="password",
                                placeholder="tvly-...",
                                help="tavily.com — Free 1000 req/month")

    if gemini_key:
        os.environ["GOOGLE_API_KEY"] = gemini_key
    if tavily_key:
        os.environ["TAVILY_API_KEY"] = tavily_key

    st.markdown("---")

    # Agent Settings
    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace; font-size:0.7rem;
         color:#6366f1; text-transform:uppercase; letter-spacing:3px;
         margin-bottom:1rem;">
        🤖 AGENT SETTINGS
    </div>
    """, unsafe_allow_html=True)

    report_format = st.selectbox(
        "Report Format",
        ["Detailed Report", "Executive Summary", "Bullet Points",
         "Academic Style", "Business Brief"],
        help="How the Writer agent formats the output"
    )

    search_depth = st.selectbox(
        "Research Depth",
        ["basic", "advanced"],
        index=1,
        help="Advanced = more thorough web search"
    )

    max_search_results = st.slider("Max Search Results", 3, 10, 5)
    verbose_output = st.checkbox("Show Agent Thoughts", value=False,
                                  help="Show intermediate reasoning steps")

    st.markdown("---")

    # History
    if st.session_state.history:
        st.markdown("""
        <div style="font-family:'JetBrains Mono',monospace; font-size:0.7rem;
             color:#6366f1; text-transform:uppercase; letter-spacing:3px;
             margin-bottom:0.8rem;">
            📋 HISTORY
        </div>
        """, unsafe_allow_html=True)
        for i, h in enumerate(reversed(st.session_state.history[-5:])):
            st.markdown(f"""
            <div style="background:#111827; border:1px solid rgba(99,102,241,0.15);
                 border-radius:8px; padding:0.6rem; margin-bottom:0.4rem;
                 font-size:0.75rem; color:#94a3b8;">
                 🕐 {h['time']}<br>
                 <span style="color:#e2e8f0;">{h['topic'][:40]}...</span>
            </div>
            """, unsafe_allow_html=True)

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.session_state.results = None
        st.rerun()


# ── Main Interface ────────────────────────────────────────────────────────────
col_input, col_output = st.columns([1, 1.5], gap="large")

with col_input:
    st.markdown("""
    <div class="topic-label">🎯 RESEARCH TOPIC</div>
    """, unsafe_allow_html=True)

    topic = st.text_area(
        "Enter any topic for the AI crew to research",
        placeholder="Example: Impact of Artificial Intelligence on Healthcare in 2025",
        height=120,
        label_visibility="collapsed"
    )

    # Example Topics
    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace; font-size:0.65rem;
         color:#6366f1; text-transform:uppercase; letter-spacing:2px;
         margin: 0.8rem 0 0.4rem 0;">
        ⚡ EXAMPLE TOPICS
    </div>
    """, unsafe_allow_html=True)

    examples = [
        "AI in Healthcare 2025",
        "Electric Vehicles Market Trends",
        "Quantum Computing Applications",
        "Future of Remote Work",
        "Blockchain in Finance",
        "Climate Change Solutions"
    ]

    eg_cols = st.columns(2)
    for i, ex in enumerate(examples):
        with eg_cols[i % 2]:
            if st.button(f"📌 {ex}", key=f"ex_{i}", use_container_width=True):
                st.session_state.selected_topic = ex

    if hasattr(st.session_state, 'selected_topic'):
        topic = st.session_state.selected_topic

    st.markdown("---")

    # Launch Button
    api_ready = bool(gemini_key and tavily_key)
    if not api_ready:
        st.warning("⚠️ Enter both API keys in the sidebar to launch the crew")

    launch_clicked = st.button(
        "🚀 LAUNCH AGENT CREW",
        use_container_width=True,
        disabled=not api_ready or st.session_state.is_running
    )

    # Phase Indicator
    phases = ["🔍 RESEARCH", "📊 ANALYSIS", "✍️ WRITING", "✅ DONE"]
    phase_states = {
        "idle":        ["idle", "idle", "idle", "idle"],
        "researching": ["active", "idle", "idle", "idle"],
        "analyzing":   ["done", "active", "idle", "idle"],
        "writing":     ["done", "done", "active", "idle"],
        "done":        ["done", "done", "done", "done"]
    }

    current_phases = phase_states.get(st.session_state.phase, phase_states["idle"])
    phase_html = '<div class="phase-indicator">'
    for p, state in zip(phases, current_phases):
        phase_html += f'<div class="phase-step phase-{state}">{p}</div>'
    phase_html += '</div>'
    st.markdown(phase_html, unsafe_allow_html=True)

    # Architecture box
    st.markdown("""
    <div style="background:#111827; border:1px solid rgba(99,102,241,0.2);
         border-radius:12px; padding:1.2rem;
         font-family:'JetBrains Mono',monospace; font-size:0.7rem;
         color:#64748b; line-height:2.2;">
        🎯 Topic Input<br>
        &nbsp;&nbsp;&nbsp;↓<br>
        🔍 Researcher Agent<br>
        &nbsp;&nbsp;&nbsp;→ Tavily Web Search (5 sources)<br>
        &nbsp;&nbsp;&nbsp;→ Compile Research Notes<br>
        &nbsp;&nbsp;&nbsp;↓<br>
        📊 Analyst Agent<br>
        &nbsp;&nbsp;&nbsp;→ Extract Key Insights<br>
        &nbsp;&nbsp;&nbsp;→ Structure Findings<br>
        &nbsp;&nbsp;&nbsp;↓<br>
        ✍️ Writer Agent<br>
        &nbsp;&nbsp;&nbsp;→ Generate Professional Report<br>
        &nbsp;&nbsp;&nbsp;→ Format & Polish<br>
        &nbsp;&nbsp;&nbsp;↓<br>
        📄 Final Report (Downloadable)
    </div>
    """, unsafe_allow_html=True)


# ── RIGHT COLUMN — Output ────────────────────────────────────────────────────
with col_output:
    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace; font-size:0.7rem;
         color:#6366f1; text-transform:uppercase; letter-spacing:2px;
         margin-bottom:1rem;">
        📋 AGENT OUTPUTS
    </div>
    """, unsafe_allow_html=True)

    # Run the crew when launched
    if launch_clicked and topic and api_ready:
        st.session_state.is_running = True
        st.session_state.results = None

        try:
            from crew_engine import run_research_crew

            # Researcher phase
            st.session_state.phase = "researching"

            with st.spinner("🔍 Agent 1 (Researcher) searching the web..."):
                research_placeholder = st.empty()
                research_placeholder.markdown("""
                <div class="output-section output-researcher">
                    <div class="output-header header-researcher">
                        🔍 RESEARCHER AGENT — Working...
                    </div>
                    <div class="output-body" style="color:#64748b; font-style:italic;">
                        Searching web for information on your topic...
                    </div>
                </div>
                """, unsafe_allow_html=True)
                time.sleep(1)

            st.session_state.phase = "analyzing"
            with st.spinner("📊 Agent 2 (Analyst) processing findings..."):
                time.sleep(0.5)

            st.session_state.phase = "writing"
            with st.spinner("✍️ Agent 3 (Writer) drafting report..."):
                # Actually run the crew
                results = run_research_crew(
                    topic=topic,
                    report_format=report_format,
                    search_depth=search_depth,
                    max_results=max_search_results,
                    verbose=verbose_output
                )
                st.session_state.results = results

            st.session_state.phase = "done"
            st.session_state.is_running = False

            # Save to history
            st.session_state.history.append({
                "topic": topic,
                "time": datetime.now().strftime("%H:%M"),
                "results": results
            })

            # Clear selected topic
            if hasattr(st.session_state, 'selected_topic'):
                del st.session_state.selected_topic

            st.rerun()

        except Exception as e:
            st.error(f"❌ Error running crew: {str(e)}")
            st.info("""
            Make sure you have installed requirements:
            ```
            pip install -r requirements.txt
            ```
            And your API keys are valid.
            """)
            st.session_state.is_running = False
            st.session_state.phase = "idle"

    # Display Results
    if st.session_state.results:
        res = st.session_state.results

        # Stats
        st.markdown(f"""
        <div class="stats-bar">
            <div class="stat-pill">⏱️ Time: <span class="stat-value">{res.get('duration', '~30s')}</span></div>
            <div class="stat-pill">📚 Sources: <span class="stat-value">{res.get('sources_count', 5)}</span></div>
            <div class="stat-pill">🤖 Agents: <span class="stat-value">3</span></div>
        </div>
        """, unsafe_allow_html=True)

        # Research Output
        st.markdown(f"""
        <div class="output-section output-researcher">
            <div class="output-header header-researcher">
                🔍 AGENT 1 — RESEARCH FINDINGS
            </div>
            <div class="output-body">{res.get('research', 'No research output')}</div>
        </div>
        """, unsafe_allow_html=True)

        # Analysis Output
        st.markdown(f"""
        <div class="output-section output-analyst">
            <div class="output-header header-analyst">
                📊 AGENT 2 — ANALYSIS & KEY INSIGHTS
            </div>
            <div class="output-body">{res.get('analysis', 'No analysis output')}</div>
        </div>
        """, unsafe_allow_html=True)

        # Final Report
        st.markdown(f"""
        <div class="output-section output-writer">
            <div class="output-header header-writer">
                ✍️ AGENT 3 — FINAL REPORT
            </div>
            <div class="output-body">{res.get('report', 'No report output')}</div>
        </div>
        """, unsafe_allow_html=True)

        # Download
        report_text = f"""
MULTI-AGENT AI RESEARCH REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}
Topic: {st.session_state.history[-1]['topic'] if st.session_state.history else 'Unknown'}

{'='*60}
RESEARCH FINDINGS
{'='*60}
{res.get('research', '')}

{'='*60}
ANALYSIS & KEY INSIGHTS
{'='*60}
{res.get('analysis', '')}

{'='*60}
FINAL REPORT
{'='*60}
{res.get('report', '')}
        """

        st.download_button(
            "⬇️ Download Complete Report",
            data=report_text,
            file_name=f"research_report_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain",
            use_container_width=True
        )

    elif not st.session_state.is_running:
        st.markdown("""
        <div style="text-align:center; padding:4rem 1rem;
             color:#334155; font-family:'JetBrains Mono',monospace;">
            <div style="font-size:3rem; margin-bottom:1rem;">🤖</div>
            <div style="font-size:0.9rem; color:#64748b; margin-bottom:0.5rem;">
                Crew standing by
            </div>
            <div style="font-size:0.75rem; color:#475569;">
                Enter a topic and launch the agent crew
            </div>
        </div>
        """, unsafe_allow_html=True)
