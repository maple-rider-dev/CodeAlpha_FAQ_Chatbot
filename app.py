import streamlit as st

from chatbot import FAQChatbot

st.set_page_config(page_title="Store FAQ Chatbot", page_icon="🤖", layout="centered")

GREETING = "Hi! I'm the store's FAQ assistant. Ask me about orders, delivery, returns, refunds or payments."
SAMPLE_QUESTIONS = [
    "Where is my order?",
    "What is your return policy?",
    "When will I get my refund?",
    "Do you accept UPI?",
    "How can I cancel my order?",
    "How do I contact support?",
]


@st.cache_resource
def load_bot():
    return FAQChatbot()


bot = load_bot()

# ---------- session state ----------
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": GREETING}]
if "pending" not in st.session_state:
    st.session_state.pending = None

# ---------- sidebar ----------
with st.sidebar:
    st.header("About")
    st.write(
        "An FAQ chatbot for an online store, built for my CodeAlpha AI internship. "
        "It uses NLTK, TF-IDF and cosine similarity to find the closest FAQ."
    )

    st.subheader("Try asking")
    for sample in SAMPLE_QUESTIONS:
        if st.button(sample, use_container_width=True):
            st.session_state.pending = sample

    st.divider()
    show_score = st.checkbox("Show match score", value=False)
    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = [{"role": "assistant", "content": GREETING}]
        st.rerun()

# ---------- main page ----------
st.title("🤖 Online Store FAQ Chatbot")
st.caption("Ask about orders, shipping, returns, payments and more.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if show_score and "score" in msg:
            st.caption(f"match score: {msg['score']:.2f}")

user_input = st.chat_input("Type your question here...")
if st.session_state.pending:            # a sample question button was clicked
    user_input = st.session_state.pending
    st.session_state.pending = None

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, score = bot.get_response(user_input)
        st.write(answer)
        if show_score:
            st.caption(f"match score: {score:.2f}")

    st.session_state.messages.append({"role": "assistant", "content": answer, "score": score})
