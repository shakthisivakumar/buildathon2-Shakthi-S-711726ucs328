"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""

import streamlit as st

st.title("Student Marks Calculator")

name = st.text_input("Enter Student Name")

st.subheader("Enter Subject Marks")

m1 = st.number_input("Python", min_value=0, max_value=100)
m2 = st.number_input("English", min_value=0, max_value=100)
m3 = st.number_input("Maths", min_value=0, max_value=100)
m4 = st.number_input("Physics", min_value=0, max_value=100)
m5 = st.number_input("Chemistry", min_value=0, max_value=100)

if st.button("Calculate"):
    total = m1 + m2 + m3 + m4 + m5
    average = total / 5

    st.write("Student Name:", name)
    st.write("Total Marks:", total)
    st.write("Average:", average)

    if min(m1, m2, m3, m4, m5) < 40:
        st.error("Result: Fail")
    else:
        st.success("Result: Pass")

    if min(m1, m2, m3, m4, m5) < 40:
        st.write("Grade: F")
    elif average >= 90:
        st.write("Grade: A")
    elif average >= 75:
        st.write("Grade: B")
    elif average >= 60:
        st.write("Grade: C")
    else:
        st.write("Grade: D")
