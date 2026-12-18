import streamlit as st
import sqlite3
import json
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).parent / "DATA" / "app.db"
from app_model.users import login_user_db
from app_model.db import connect_database
from app_model.records import create_record, read_record, update_record, delete_record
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
        st.subheader("Earthquake Magnitude Distribution")

        if "mag" in df.columns:
            magnitudes = pd.to_numeric(df["mag"], errors="coerce").dropna()

            if not magnitudes.empty:
                magnitude_bins = pd.cut(
                    magnitudes,
                    bins=[-1, 2, 3, 4, 5, 6, 7, 10],
                    labels=["<2", "2-3", "3-4", "4-5", "5-6", "6-7", "7+"]
                )

                magnitude_counts = (
                    magnitude_bins.value_counts()
                    .sort_index()
                )

                st.bar_chart(magnitude_counts)
            else:
                st.warning("No valid magnitude data available.")
    else:
        st.info("No records found.")
        st.subheader("Earthquake Depth Statistics")

        if "depth_km" in df.columns:
            depths = pd.to_numeric(
                df["depth_km"],
                errors="coerce"
            ).dropna()

            if not depths.empty:
                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Average Depth",
                        f"{depths.mean():.2f} km"
                    )

                with col2:
                    st.metric(
                        "Maximum Depth",
                        f"{depths.max():.2f} km"
                    )
            else:
                st.warning("No valid earthquake depth data available.")
finally:
    conn.close()
    st.subheader("Create New Record")

with st.form("create_record_form"):
    record_name = st.text_input("Record Name")
    record_value = st.number_input("Record Value", min_value=0)

    create_submitted = st.form_submit_button("Create Record")

if create_submitted:
    if not record_name.strip():
        st.error("Please enter a record name.")
    else:
        new_record = {
            "name": record_name.strip(),
            "value": record_value
        }

        conn = sqlite3.connect(DB_PATH)

        try:
            record_id = create_record(conn, new_record)
            st.success(f"Record created successfully! ID: {record_id}")
        finally:
            conn.close()

            st.subheader("Read Record")

with st.form("read_record_form"):
    read_id = st.number_input(
        "Enter Record ID",
        min_value=1,
        step=1,
        key="read_id"
    )

    read_submitted = st.form_submit_button("Read Record")

if read_submitted:
    conn = sqlite3.connect(DB_PATH)

    try:
        record = read_record(conn, int(read_id))

        if record is None:
            st.warning("Record not found.")
        else:
            st.success("Record found!")
            st.json(record)

    finally:
        conn.close()
        st.subheader("Update Earthquake Record")

with st.form("update_earthquake_form"):
    update_id = st.number_input(
        "Record ID to Update",
        min_value=1,
        step=1
    )

    new_place = st.text_input("New Earthquake Location")
    new_magnitude = st.number_input(
        "New Magnitude",
        min_value=0.0,
        max_value=10.0,
        step=0.1
    )

    update_submitted = st.form_submit_button("Update Record")

if update_submitted:
    conn = sqlite3.connect(DB_PATH)

    try:
        existing_record = read_record(conn, int(update_id))

        if existing_record is None:
            st.warning("Record not found.")

        elif not new_place.strip():
            st.error("Please enter an earthquake location.")

        elif "place" not in existing_record or "mag" not in existing_record:
            st.error("This is not a valid earthquake record.")

        else:
            existing_record["place"] = new_place.strip()
            existing_record["mag"] = str(new_magnitude)

            updated = update_record(
                conn,
                int(update_id),
                existing_record
            )

            if updated:
                st.success("Earthquake record updated successfully!")
            else:
                st.warning("Record could not be updated.")

    finally:
        conn.close()
        st.subheader("Delete Earthquake Record")

with st.form("delete_earthquake_form"):
    delete_id = st.number_input(
        "Record ID to Delete",
        min_value=1,
        step=1,
        key="delete_id"
    )

    confirm_delete = st.checkbox(
        "I understand this record will be permanently deleted."
    )

    delete_submitted = st.form_submit_button("Delete Record")

if delete_submitted:
    if not confirm_delete:
        st.warning("Please confirm deletion first.")
    else:
        conn = sqlite3.connect(DB_PATH)

        try:
            existing_record = read_record(conn, int(delete_id))

            if existing_record is None:
                st.warning("Record not found.")

            elif existing_record.get("place") != "Updated Test Earthquake":
                st.error("For safety, only the test earthquake can be deleted.")

            else:
                deleted = delete_record(conn, int(delete_id))

                if deleted:
                    st.success("Test earthquake deleted successfully!")
                else:
                    st.warning("Record could not be deleted.")

        finally:
            conn.close()