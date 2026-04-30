import streamlit as st, requests

st.title("BI Agent Ultimate")

q = st.text_input("Ask your business question")

if st.button("Run"):
    r = requests.post("http://localhost:8000/query", json={"question":q}).json()
    st.json(r)
