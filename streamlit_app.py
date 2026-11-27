import streamlit as st
from transformers import AutoTokenizer

from chat_bot import ChatBot


@st.cache_resource
def load_tokenizer():
    return AutoTokenizer.from_pretrained(
        "EleutherAI/gpt-neo-2.7B", use_fast=True)


st.set_page_config(
    page_title="Narges Bot",
    page_icon="💬",
    layout="centered",
)

with st.sidebar:
    st.markdown("## :material/forum: Narges Bot")
    st.caption("A helpful assistant, ready to chat.")

    if "bot" not in st.session_state:
        st.session_state.bot = ChatBot()

    bot = st.session_state.bot
    st.metric("Tokens used", f"{bot.total_tokens:,} / 10,000")
    st.metric("Input tokens", f"{bot.input_tokens:,}")
    st.metric("Output tokens", f"{bot.output_tokens:,}")
    estimated_cost = (
        bot.input_tokens * 0.05 + bot.output_tokens * 0.08
    ) / 1_000_000
    st.caption(f"Estimated cost: ${estimated_cost:.6f}")

    if st.button("Clear conversation", width="stretch"):
        st.session_state.bot = ChatBot()
        st.rerun()

st.title("Chat with Narges Bot", icon=":material/forum:")
st.caption("Ask a question to get started. Keep each prompt to 10 tokens or fewer.")

bot = st.session_state.bot
for message in bot.messages:
    if message["role"] in ("user", "assistant"):
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

prompt = st.chat_input("Write a message...")
if prompt:
    normalized_prompt = prompt.strip().lower()
    token_count = len(load_tokenizer().encode(normalized_prompt))

    if token_count > 10:
        st.error("Your prompt exceeded the 10-token limit. Please try a shorter one.")
    elif bot.total_tokens > 10_000:
        st.error("You have exceeded the total token limit for today.")
    else:
        bot.iteration += 1
        with st.spinner("Narges Bot is thinking..."):
            bot.bot(normalized_prompt)
        st.rerun()
