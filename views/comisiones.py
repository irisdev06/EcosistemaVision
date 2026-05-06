import streamlit as st

def show():
    st.components.v1.iframe(
    "https://app.powerbi.com/view?r=eyJrIjoiODc0ODc1ZGUtZTRmNy00YjU1LWI5YmQtZWRhYjYzYjE3ZGI2IiwidCI6IjYzOGE2MTc2LTI5ZTctNDYyZS1iNzQ1LTYxYjQ4YzE4ZTAzMiIsImMiOjR9",
    height=800
        )