"""Prototype interface."""
import streamlit as st

st.title("MatchLens")
question = st.text_input("Ask a question about a match")
if question:
    st.write("Agent response will appear here.")
