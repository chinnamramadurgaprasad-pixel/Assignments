import streamlit as st
import requests

st.title("Multi-Agent Research Assistant")

question = st.text_input("Ask a question:")

if st.button("Submit"):
    response = requests.post(
        "http://localhost:8000/ask/",
        json={"question": question}
    ).json()

    st.write("## Plan")
    st.write(response["plan"])

    st.write("## Research")
    st.write(response["research"])

    st.write("## Final Answer")
    st.write(response["answer"])