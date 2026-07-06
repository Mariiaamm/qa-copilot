import streamlit as st
import requests

st.title("QA Copilot")

# Input
title = st.text_input("Title")
description = st.text_area("Description")

if st.button("Generate Test Cases"):

    if not title or not description:
        st.error("Please fill in both Title and Description")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/generate-test-cases",
                json={
                    "title": title,
                    "description": description
                }
            )

            data = response.json()

            # DEBUG (optional but useful)
            # st.write(data)

            # CASE 1: SUCCESS (your backend returns a list)
            if isinstance(data, list):
                st.success("Test cases generated successfully!")

                for tc in data:
                    st.write(f"### {tc['title']}")
                    st.write(tc["expected_result"])
                    st.write("---")

            # CASE 2: ERROR (dict response)
            else:
                st.error(
                    data.get("error")
                    or data.get("detail")
                    or "Unknown error occurred"
                )

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Please start FastAPI server.")
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")