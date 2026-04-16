import streamlit as st

st.title("Job Seeker Dashboard")
st.write("Enter Candidate Details")


name = st.text_input("Enter Name")
email = st.text_input("Enter Email")
skills = st.text_input("Enter Skills")
experience = st.number_input("Experience (years)", 0, 20)



import sqlite3

conn = sqlite3.connect("job_seekers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS seekers (
    name TEXT,
    email TEXT,
    skills TEXT,
    experience INTEGER
)
""")

if st.button("Submit"):
    cursor.execute("INSERT INTO seekers VALUES (?, ?, ?, ?)",
                   (name, email, skills, experience))
    conn.commit()
    st.success("Saved Successfully!")


import pandas as pd

data = pd.read_sql("SELECT * FROM seekers", conn)
st.write(data)


search = st.text_input("Search by skill")

query = f"SELECT * FROM seekers WHERE skills LIKE '%{search}%'"
filtered_data = pd.read_sql(query, conn)

st.write(filtered_data)