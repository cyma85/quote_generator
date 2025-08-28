import streamlit as st
import random

# List of quotes
quotes = [
    "The best way to predict the future is to invent it. – Alan Kay",
    "Do not wait to strike till the iron is hot; but make it hot by striking. – William Butler Yeats",
    "In the middle of every difficulty lies opportunity. – Albert Einstein",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. – Winston Churchill",
    "What we think, we become. – Buddha",
    "Act as if what you do makes a difference. It does. – William James",
]

# Streamlit app UI
st.set_page_config(page_title="Random Quote Generator", page_icon="✨", layout="centered")

st.title("✨ Random Quote Generator")
st.write("Click the button below to get inspired with a random quote.")

if st.button("Generate Quote"):
    st.success(random.choice(quotes))
