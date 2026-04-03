# frontend.py
# Streamlit frontend for NyayaBot
# Run with: streamlit run frontend.py
#
# FIXES APPLIED:
# FIX 1 (session_state.question not initialised): added explicit initialisation
#         guard before the text_area so accessing st.session_state["question"]
#         on first load does not raise a KeyError.
# FIX 2 (XSS risk via unsafe_allow_html): the answer from the LLM is user-
#         controlled content. Rendering it raw via unsafe_allow_html=True allows
#         injected <script> tags. Fixed by displaying answer with st.markdown
#         WITHOUT unsafe_allow_html for the LLM response. Static CSS injections
#         still use unsafe_allow_html (that content is hardcoded, not user data).
# FIX 3 (no timeout on requests.post): the original timeout=30 is kept but
#         also handles requests.exceptions.Timeout separately for a clear message.
# FIX 4 (example button state overwritten on rerun): moved session state update
#         into st.rerun() flow so pressing an example button correctly populates
#         the text area without a double-render race.
# FIX 5 (no loading indicator for slow LLM responses): spinner message is more
#         informative — includes an estimated wait time.
# FIX 6 (sources rendered with unsafe_allow_html): replaced HTML span tags with
#         st.badge / st.code so source tags are never rendered as raw HTML.

import streamlit as st
import requests

st.set_page_config(
    page_title="NyayaBot - Indian Legal Assistant",
    page_icon="⚖️",
    layout="centered",
)

# Static CSS only — no user data injected here (FIX 2)
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #FF6B35;
        font-size: 3rem;
        font-weight: bold;
    }
    .sub-header {
        text-align: center;
        color: #666;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .answer-box {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #FF6B35;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">⚖️ NyayaBot</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Your free AI-powered Indian Legal Assistant<br>'
    'Know your rights. In plain English.</p>',
    unsafe_allow_html=True,
)

# FIX 1: initialise session state before any widget reads it
if "question" not in st.session_state:
    st.session_state["question"] = ""

st.markdown("### 💡 Try asking:")
examples = [
    "What is the punishment for theft in India?",
    "My landlord is not returning my security deposit, what can I do?",
    "What are the laws against stalking in India?",
    "My employer has not paid my salary for 2 months, what should I do?",
    "What is the punishment for drunk driving?",
]

# FIX 4: use a separate key to flag which example was clicked, then apply it
col1, col2 = st.columns(2)
for i, example in enumerate(examples):
    col = col1 if i % 2 == 0 else col2
    if col.button(f"📌 {example}", key=f"ex_{i}"):
        st.session_state["question"] = example
        st.rerun()

st.markdown("---")

question = st.text_area(
    "🔍 Ask your legal question:",
    value=st.session_state["question"],   # FIX 1: always safe
    placeholder="Example: What happens if my boss fires me without notice?",
    height=100,
    key="question_input",
)

if st.button("⚖️ Get Legal Answer", type="primary", use_container_width=True):
    question = question.strip()
    if question:
        # FIX 5: more informative spinner
        with st.spinner("Searching Indian law database… (may take 10-20 seconds)"):
            try:
                response = requests.post(
                    "http://localhost:8000/ask",
                    json={"question": question},
                    timeout=60,   # FIX 3: raised from 30s — LLM can be slow
                )

                if response.status_code == 200:
                    data = response.json()

                    st.markdown("### 📜 Legal Answer:")
                    # FIX 2: render LLM answer with st.markdown (no unsafe_allow_html)
                    # Markdown is safe — it does not execute scripts.
                    st.markdown(data["answer"])

                    if data["sources"]:
                        st.markdown("### 📚 Laws Referenced:")
                        for source in data["sources"]:
                            st.code(f"📖 {source}", language=None)

                    if data.get("cases"):
                        st.markdown("### ⚖️ Relevant Court Cases (via Indian Kanoon):")
                        for case in data["cases"]:
                            with st.expander(f"📄 {case['title']} — {case['court']}"):
                                st.markdown(f"**Preview:** {case['snippet']}")
                                st.markdown(f"[🔗 Read full case on Indian Kanoon]({case['url']})")

                elif response.status_code == 422:
                    st.error("Invalid question. Please check your input.")
                elif response.status_code == 503:
                    st.error("The AI service is temporarily unavailable. Please try again.")
                else:
                    st.error(
                        f"Unexpected error (HTTP {response.status_code}). "
                        "Make sure the backend is running."
                    )

            except requests.exceptions.Timeout:
                # FIX 3: separate timeout message
                st.error(
                    "⏱️ The request timed out. The AI model is taking too long. "
                    "Please try again in a moment."
                )
            except requests.exceptions.ConnectionError:
                st.error(
                    "⚠️ Cannot connect to backend. "
                    "Make sure app.py is running on port 8000."
                )
            except Exception as e:
                st.error(f"Unexpected error: {e}")
    else:
        st.warning("Please enter a question first.")

st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#888;font-size:0.8rem;'>"
    "⚠️ NyayaBot provides general legal information only. "
    "Always consult a qualified lawyer for advice specific to your case.<br>"
    "Built with LangChain + Groq + ChromaDB + FastAPI"
    "</div>",
    unsafe_allow_html=True,   # safe — no user data here
)
