import streamlit as st
import re

from research_agent import generate_research_report


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# CUSTOM DESIGN
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #080e1c,
        #101a30,
        #17243b
    );
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #0b1220;
    border-right: 1px solid #26344d;
}

.hero {
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(
        120deg,
        #172554,
        #312e81,
        #0f766e
    );
    border: 1px solid #475569;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    color: white;
    margin: 0;
}

.hero p {
    font-size: 17px;
    color: #dbeafe;
    margin-top: 12px;
}

.feature {
    background: #172238;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    min-height: 95px;
}

.stButton > button {
    width: 100%;
    border-radius: 12px;
    font-weight: 600;
    min-height: 48px;
}

.stDownloadButton > button {
    width: 100%;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# API KEY
# =====================================

def get_api_key():

    try:
        return st.secrets["GROQ_API_KEY"]

    except Exception:
        return None


api_key = get_api_key()


# =====================================
# SESSION STATE
# =====================================

if "report" not in st.session_state:
    st.session_state.report = ""

if "sources" not in st.session_state:
    st.session_state.sources = []

if "research_topic" not in st.session_state:
    st.session_state.research_topic = ""


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.title("🔬 Research Studio")

    st.caption("AI-powered research workspace")

    st.divider()

    st.subheader("⚙️ Research Settings")

    depth = st.selectbox(
        "Research Depth",
        ["Standard", "Deep"]
    )

    language = st.selectbox(
        "Report Language",
        [
            "English",
            "Urdu",
            "Roman Urdu"
        ]
    )

    st.divider()

    st.subheader("🤖 AI Model")

    st.success("Groq Connected") if api_key else st.warning(
        "API key required"
    )

    st.write("**Model:** GPT-OSS 120B")

    st.write("**Framework:** CrewAI")

    st.write("**Search:** DDGS")

    st.write("**Agents:** 1")

    st.divider()

    if st.button("🗑️ Clear Research"):

        st.session_state.report = ""
        st.session_state.sources = []
        st.session_state.research_topic = ""

        st.rerun()


# =====================================
# MAIN HEADER
# =====================================

st.markdown("""
<div class="hero">

<h1>🔬 AI Research Agent</h1>

<p>
Search the web, analyze information and
generate professional research reports
with CrewAI and GPT-OSS 120B.
</p>

</div>
""", unsafe_allow_html=True)


# =====================================
# FEATURE CARDS
# =====================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="feature">
    <h3>🌐 Web Search</h3>
    <small>Live search results</small>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="feature">
    <h3>🧠 AI Analysis</h3>
    <small>GPT-OSS 120B</small>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="feature">
    <h3>📄 Reports</h3>
    <small>Structured research</small>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# =====================================
# RESEARCH INPUT
# =====================================

st.subheader("📝 Research Topic")

topic = st.text_area(
    "Enter your research topic",
    placeholder=(
        "Example: Impact of Artificial "
        "Intelligence on Education"
    ),
    height=120,
    max_chars=1000
)

generate = st.button(
    "🚀 Start Research",
    type="primary"
)


# =====================================
# RESEARCH EXECUTION
# =====================================

if generate:

    if not api_key:

        st.error(
            "Groq API key is missing. "
            "Add it in Streamlit Secrets."
        )

    elif not topic.strip():

        st.warning(
            "Please enter a research topic."
        )

    else:

        st.session_state.report = ""
        st.session_state.sources = []

        try:

            with st.spinner(
                "Searching the web and "
                "generating your research report..."
            ):

                report, sources = (
                    generate_research_report(
                        topic=topic.strip(),
                        depth=depth,
                        language=language,
                        api_key=api_key
                    )
                )

            st.session_state.report = report

            st.session_state.sources = sources

            st.session_state.research_topic = (
                topic.strip()
            )

            st.success(
                "Research completed successfully!"
            )

        except Exception as e:

            error_text = str(e).lower()

            if "429" in error_text:

                st.error(
                    "Groq rate limit reached. "
                    "Please wait and try again."
                )

            elif "401" in error_text:

                st.error(
                    "Invalid Groq API key. "
                    "Check Streamlit Secrets."
                )

            elif "search failed" in error_text:

                st.error(
                    "Web search is unavailable. "
                    "Please try again later."
                )

            else:

                st.error(
                    "Research could not be completed. "
                    "Please retry or check the app logs."
                )


# =====================================
# DISPLAY REPORT
# =====================================

if st.session_state.report:

    st.divider()

    st.header("📚 Research Report")

    st.caption(
        "Topic: " + st.session_state.research_topic
    )

    st.markdown(st.session_state.report)

    st.divider()

    # Download filename

    safe_name = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        st.session_state.research_topic
    )[:60]

    st.download_button(

        label="⬇️ Download Research Report",

        data=st.session_state.report,

        file_name=f"{safe_name}.md",

        mime="text/markdown"
    )


    # =================================
    # SOURCE VIEWER
    # =================================

    with st.expander("🌐 View Research Sources"):

        for source in st.session_state.sources:

            st.write(
                f'**[{source["id"]}] '
                f'{source["title"]}**'
            )

            st.link_button(
                "Open Source",
                source["url"]
            )

            st.caption(
                source["content"][:250]
            )

            st.divider()


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI Research Agent | CrewAI • Groq • Streamlit"
)
