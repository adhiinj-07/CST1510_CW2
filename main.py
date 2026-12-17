import streamlit as st
import sqlite3
import json
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).parent / "DATA" / "app.db"
from app_model.users import login_user_db
from app_model.db import connect_database

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("User Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if submitted:
        conn = connect_database()
        try:
            success, message = login_user_db(
                conn, username, password
            )
        finally:
            conn.close()

        if success:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error(message)

    st.stop()

if st.button("Log out"):
    st.session_state.logged_in = False
    st.rerun()
st.title("CST1510 CW2 Dashboard")
st.write("My SQLite Data Dashboard")

conn = sqlite3.connect(DB_PATH)

try:
    total = conn.execute(
        "SELECT COUNT(*) FROM records"
    ).fetchone()[0]

    st.metric("Total Records", total)

    rows = conn.execute(
        "SELECT data_json FROM records LIMIT 100"
    ).fetchall()

    data = [json.loads(row[0]) for row in rows]

    st.subheader("Data Preview")

    if data:
        df = pd.DataFrame(data)
        st.dataframe(df)
    else:
        st.info("No records found.")

finally:
    conn.close()