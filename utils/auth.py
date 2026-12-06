import streamlit as st

VALID_USERS = {
    "farmer1": "password123",
    "farmer2": "crop2026"
}


def login(username: str, password: str):
    if VALID_USERS.get(username) and VALID_USERS[username] == password:
        st.session_state["user"] = username
        return True
    return False


def require_login():
    return st.session_state.get("user") is not None
