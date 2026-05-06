import streamlit as st

def show():
    st.components.v1.iframe(
     "https://app.powerbi.com/view?r=eyJrIjoiM2MxNmNlZjEtM2I0OS00YWI3LTg3MjEtNzhmNmE4YWZjODg1IiwidCI6IjI3NDdlNGYwLTM2MTgtNDVhMi04NzA0LWNkOWIzNTRkYzJmOSJ9",
    height=800
        )