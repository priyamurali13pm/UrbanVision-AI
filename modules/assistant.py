import streamlit as st

from services.rag_service import ask_assistant


def show():

    st.title("🤖 UrbanVision AI Assistant")

    st.write(
        "Ask anything about the Smart City platform."
    )

    question = st.text_area(
        "Enter your question"
    )

    if st.button("Ask AI"):

        if question.strip() == "":

            st.warning("Please enter a question.")

            return

        with st.spinner("Thinking..."):

            answer = ask_assistant(question)

        st.success("Answer")

        st.write(answer)