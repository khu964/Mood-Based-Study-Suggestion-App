import streamlit as st

st.title(" Mood Based Study Suggestion App")

# Mood Section
st.header(" Mood Checker")

mood = st.selectbox(
    "Choose Your Mood",
    [" Happy", " Tired", " Stressed", " Motivated"]
)

if mood == " Happy":
    st.success("Great! This is the best time to learn something new.")
    st.write(" Suggestion: Practice Machine Learning projects.")

elif mood == " Tired":
    st.warning("Take a short break and drink some water.")
    st.write(" Suggestion: Watch a learning video instead of coding.")

elif mood == " Stressed":
    st.error("Relax for a few minutes.")
    st.write(" Suggestion: Revise old topics.")

elif mood == " Motivated":
    st.success("Awesome! Time to build something amazing.")
    st.write(" Suggestion: Complete a full project.")

# Daily Study Planner
st.header(" Daily Study Planner")

task1 = st.checkbox("Complete Python Practice")
task2 = st.checkbox("Learn Machine Learning")
task3 = st.checkbox("Work on Project")
task4 = st.checkbox("Revise Previous Topics")

completed = sum([task1, task2, task3, task4])

progress = completed / 4

st.subheader(" Today's Progress")
st.progress(progress)

st.write(f"Completed Tasks: {completed}/4")

if completed == 4:
    st.balloons()
    st.success(" Excellent! All Tasks Completed.")

# Notes Section
st.header(" Quick Notes")

notes = st.text_area("Write your study notes here")

if st.button("Save Notes"):
    st.success(" Notes Saved Successfully!")