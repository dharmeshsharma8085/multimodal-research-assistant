import streamlit as st
import time

from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)


# Page configuration
st.set_page_config(
    page_title="ResearchMind",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #080b10;
    color: #f1f1f1;
}

/* Main container */
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Hide Streamlit UI */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}


/* Headings */
h1 {
    text-align: center;
    font-size: 3.2rem !important;
    font-weight: 800 !important;
    margin-bottom: 0 !important;
}

h2 {
    font-size: 1.3rem !important;
    margin-top: 0.5rem !important;
}


/* Input */
.stTextInput input {
    background-color: #11151c !important;
    border: 1px solid #303641 !important;
    border-radius: 10px !important;
    color: white !important;
}

.stTextInput input:focus {
    border-color: #ff8a2a !important;
    box-shadow: 0 0 0 1px #ff8a2a !important;
}


/* Button */
.stButton > button {
    width: 100%;
    background: linear-gradient(
        90deg,
        #ff9a32,
        #ff681f
    ) !important;

    color: #080b10 !important;

    border: none !important;
    border-radius: 9px !important;

    font-weight: 700 !important;

    min-height: 45px;

    transition: 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-1px);
}


/* Pipeline status */
[data-testid="stStatusWidget"] {
    background-color: #10141b;
}


/* Expander */
[data-testid="stExpander"] {
    background-color: #10141b;
    border: 1px solid #252b35;
    border-radius: 10px;
}


/* Download button */
.stDownloadButton > button {
    background-color: #11151c !important;
    color: #dddddd !important;
    border: 1px solid #303641 !important;
}


/* Horizontal line */
hr {
    border-color: #202630 !important;
}


/* Caption */
[data-testid="stCaptionContainer"] {
    color: #747b85;
}

</style>
""", unsafe_allow_html=True)


# Session state
if "results" not in st.session_state:
    st.session_state.results = {}

if "running" not in st.session_state:
    st.session_state.running = False

if "done" not in st.session_state:
    st.session_state.done = False

if "research_topic" not in st.session_state:
    st.session_state.research_topic = ""


# Header
st.title("🔬 ResearchMind")

st.markdown(
    "<p style='text-align:center;color:#ff8a2a;"
    "font-size:13px;letter-spacing:2px;'>"
    "MULTI-AGENT AI RESEARCH SYSTEM"
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#858b95;'>"
    "Search · Read · Write · Critique"
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# Main layout
left, right = st.columns(
    [1.15, 0.85],
    gap="large"
)


# LEFT SIDE
with left:

    st.subheader("Research")

    topic = st.text_input(
        "RESEARCH TOPIC",
        placeholder="e.g. Quantum computing breakthroughs in 2026"
    )

    run_button = st.button(
        "⚡ Run Research Pipeline",
        use_container_width=True
    )

    st.caption("TRY →")

    st.markdown(
        "`LLM agents 2026`  "
        "`CRISPR gene editing`  "
        "`Fusion energy progress`"
    )


# RIGHT SIDE
with right:

    st.subheader("Pipeline")

    results = st.session_state.results


    # Search Agent
    if "search" in results:
        st.success(
            "✓  01  Search Agent — DONE\n\n"
            "Gathers recent web information"
        )

    elif st.session_state.running:
        st.info(
            "●  01  Search Agent — RUNNING\n\n"
            "Gathers recent web information"
        )

    else:
        st.container(border=True).markdown(
            "**01  Search Agent**  \n"
            "Gathers recent web information  \n"
            "`WAITING`"
        )


    # Reader Agent
    if "reader" in results:
        st.success(
            "✓  02  Reader Agent — DONE\n\n"
            "Scrapes & extracts deep content"
        )

    elif (
        st.session_state.running
        and "search" in results
    ):
        st.info(
            "●  02  Reader Agent — RUNNING\n\n"
            "Scrapes & extracts deep content"
        )

    else:
        st.container(border=True).markdown(
            "**02  Reader Agent**  \n"
            "Scrapes & extracts deep content  \n"
            "`WAITING`"
        )


    # Writer
    if "writer" in results:
        st.success(
            "✓  03  Writer Chain — DONE\n\n"
            "Drafts the full research report"
        )

    elif (
        st.session_state.running
        and "reader" in results
    ):
        st.info(
            "●  03  Writer Chain — RUNNING\n\n"
            "Drafts the full research report"
        )

    else:
        st.container(border=True).markdown(
            "**03  Writer Chain**  \n"
            "Drafts the full research report  \n"
            "`WAITING`"
        )


    # Critic
    if "critic" in results:
        st.success(
            "✓  04  Critic Chain — DONE\n\n"
            "Reviews & scores the report"
        )

    elif (
        st.session_state.running
        and "writer" in results
    ):
        st.info(
            "●  04  Critic Chain — RUNNING\n\n"
            "Reviews & scores the report"
        )

    else:
        st.container(border=True).markdown(
            "**04  Critic Chain**  \n"
            "Reviews & scores the report  \n"
            "`WAITING`"
        )


# Start pipeline
if run_button:

    if not topic.strip():

        st.warning(
            "Please enter a research topic."
        )

    else:

        st.session_state.research_topic = topic.strip()

        st.session_state.results = {}

        st.session_state.running = True

        st.session_state.done = False

        st.rerun()


# Run research pipeline
if (
    st.session_state.running
    and not st.session_state.done
):

    topic_value = st.session_state.research_topic

    results = {}


    # Step 1 - Search Agent
    with st.spinner(
        "Search Agent is gathering information..."
    ):

        search_agent = build_search_agent()

        search_result = search_agent.invoke({
            "messages": [
                (
                    "user",
                    f"""
Find recent, reliable and detailed information about:

{topic_value}

Return:
- Important findings
- Source titles
- Relevant URLs
- Useful details
"""
                )
            ]
        })

        results["search"] = (
            search_result["messages"][-1].content
        )

        st.session_state.results = results.copy()


    # Step 2 - Reader Agent
    with st.spinner(
        "Reader Agent is reading the best source..."
    ):

        reader_agent = build_reader_agent()

        reader_result = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    f"""
Research topic:

{topic_value}

Search Results:

{results["search"]}

Select the most relevant and reliable URL
and scrape it for deeper information.
"""
                )
            ]
        })

        results["reader"] = (
            reader_result["messages"][-1].content
        )

        st.session_state.results = results.copy()


    # Step 3 - Writer
    with st.spinner(
        "Writer is creating the report..."
    ):

        combined_research = (
            "SEARCH RESULTS:\n\n"
            + results["search"]
            + "\n\n"
            + "DETAILED SCRAPED CONTENT:\n\n"
            + results["reader"]
        )

        results["writer"] = writer_chain.invoke({
            "topic": topic_value,
            "research": combined_research
        })

        st.session_state.results = results.copy()


    # Step 4 - Critic
    with st.spinner(
        "Critic is reviewing the report..."
    ):

        results["critic"] = critic_chain.invoke({
            "report": results["writer"]
        })

        st.session_state.results = results.copy()


    st.session_state.running = False
    st.session_state.done = True

    st.rerun()


# Results
results = st.session_state.results


if results:

    st.divider()

    st.header("Research Output")


    # Search output
    if "search" in results:

        with st.expander(
            "🔎 Search Agent Results"
        ):

            st.markdown(
                results["search"]
            )


    # Reader output
    if "reader" in results:

        with st.expander(
            "📄 Reader Agent Results"
        ):

            st.markdown(
                results["reader"]
            )


    # Final report
    if "writer" in results:

        st.subheader(
            "📝 Final Research Report"
        )

        with st.container(border=True):

            st.markdown(
                results["writer"]
            )


        st.download_button(
            label="⬇ Download Report",
            data=results["writer"],
            file_name=(
                f"research_report_"
                f"{int(time.time())}.md"
            ),
            mime="text/markdown"
        )


    # Critic feedback
    if "critic" in results:

        st.subheader(
            "🧐 Critic Feedback"
        )

        with st.container(border=True):

            st.markdown(
                results["critic"]
            )


# Footer
st.divider()

st.markdown(
    "<p style='text-align:center;color:#777;"
    "font-size:13px;'>"
    "ResearchMind · Multi-Agent AI Research System"
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#777;"
    "font-size:12px;'>"
    "Developed by "
    "<span style='color:#ff8a2a;'>"
    "Dharmesh Sharma"
    "</span>"
    "</p>",
    unsafe_allow_html=True
)