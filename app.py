"""
app.py
-------
Streamlit web UI for the FAQ Chatbot.
Run with:   streamlit run app.py
"""

import streamlit as st
from chatbot import FAQChatbot


# ---------- Page config ----------
st.set_page_config(
    page_title="FAQ Chatbot | CodeAlpha",
    page_icon="🤖",
    layout="centered",
)


# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    .main-title {
        text-align: center;
        color: #4A90E2;
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #666;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    .user-bubble {
        background-color: #DCF8C6;
        padding: 10px 14px;
        border-radius: 14px;
        margin: 6px 0;
        max-width: 80%;
        margin-left: auto;
        text-align: right;
        color: #000;
    }
    .bot-bubble {
        background-color: #F1F0F0;
        padding: 10px 14px;
        border-radius: 14px;
        margin: 6px 0;
        max-width: 80%;
        color: #000;
    }
    .meta-info {
        font-size: 0.78rem;
        color: #888;
        margin-top: 2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Header ----------
st.markdown('<div class="main-title">🤖 FAQ Chatbot</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Ask me anything about admissions, courses, fees, hostel & more</div>',
    unsafe_allow_html=True,
)


# ---------- Load chatbot once and cache ----------
@st.cache_resource
def load_bot():
    return FAQChatbot("faqs.json")


bot = load_bot()


# ---------- Sidebar ----------
with st.sidebar:
    st.header("ℹ️ About")
    st.write(
        "This is an **FAQ Chatbot** built using:\n"
        "- **NLTK** for text preprocessing\n"
        "- **TF-IDF Vectorization**\n"
        "- **Cosine Similarity** for matching\n"
        "- **Streamlit** for the UI"
    )
    st.markdown("---")
    st.subheader("📋 Sample Questions")
    samples = [
        "What are the admission requirements?",
        "Do you provide hostel facilities?",
        "Are scholarships available?",
        "What are the library timings?",
        "Which companies visit for placements?",
    ]
    for s in samples:
        if st.button(s, use_container_width=True):
            st.session_state["pending_input"] = s

    st.markdown("---")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state["messages"] = []
        st.rerun()

    st.markdown("---")
    st.caption("CodeAlpha AI Internship — Task 2")


# ---------- Session state ----------
if "messages" not in st.session_state:
    st.session_state["messages"] = []


# ---------- Render existing chat ----------
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="bot-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True,
        )
        if msg.get("meta"):
            st.markdown(
                f'<div class="meta-info">{msg["meta"]}</div>',
                unsafe_allow_html=True,
            )


# ---------- Handle pending input from sidebar buttons ----------
pending = st.session_state.pop("pending_input", None)


# ---------- User input ----------
user_input = st.chat_input("Type your question here...")
if pending and not user_input:
    user_input = pending


if user_input:
    # Save user message
    st.session_state["messages"].append({"role": "user", "content": user_input})

    # Get bot response
    result = bot.get_response(user_input)
    meta = ""
    if result["matched_question"]:
        meta = (
            f"Matched FAQ: <i>{result['matched_question']}</i> &nbsp;|&nbsp; "
            f"Confidence: <b>{result['confidence']:.2f}</b>"
        )

    st.session_state["messages"].append(
        {"role": "bot", "content": result["answer"], "meta": meta}
    )

    st.rerun()
