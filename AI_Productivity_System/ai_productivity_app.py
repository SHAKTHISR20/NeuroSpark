import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt

DATA_FILE = "study_progress.csv"

st.set_page_config(page_title="Personal AI Productivity", layout="centered")

st.title("🌸 Personal AI Productivity System")

# --------------------------
# SUBJECT INPUT
# --------------------------
st.header("📚 Enter Subjects")

num_subjects = st.number_input("Number of Subjects", min_value=1, step=1)

subjects = []

for i in range(int(num_subjects)):
    st.subheader(f"Subject {i+1}")
    name = st.text_input(f"Name {i}", key=f"name{i}")
    exam_date = st.date_input(f"Exam Date {i}", key=f"date{i}")
    difficulty = st.slider(f"Difficulty (1-5) {i}", 1, 5, key=f"diff{i}")
    
    if name:
        subjects.append({
            "Subject": name,
            "Exam_Date": exam_date,
            "Difficulty": difficulty
        })

study_hours = st.number_input("Available Study Hours Today", min_value=0.0)

energy = st.selectbox("Energy Level", ["low", "medium", "high"])

if st.button("Generate Plan"):

    if len(subjects) == 0:
        st.warning("Please enter at least one subject.")
    else:
        df = pd.DataFrame(subjects)

        # Priority Calculation
        today = datetime.today()
        priorities = []

        for _, row in df.iterrows():
            days_left = (row["Exam_Date"] - today.date()).days
            if days_left <= 0:
                priority = 0
            else:
                priority = (1 / days_left) * row["Difficulty"]
            priorities.append(priority)

        df["Priority"] = priorities

        # Energy Adjustment
        if energy == "low":
            df["Priority"] *= 0.8
        elif energy == "high":
            df["Priority"] *= 1.2

        df = df.sort_values(by="Priority", ascending=False)
        total_priority = df["Priority"].sum()

        st.header("📅 Today's Study Plan")

        for _, row in df.iterrows():
            if total_priority == 0:
                hours = 0
            else:
                hours = (row["Priority"] / total_priority) * study_hours
            st.write(f"**{row['Subject']}** : {round(hours,2)} hours")

        # Save Progress
        today_str = datetime.today().strftime("%Y-%m-%d")

        if os.path.exists(DATA_FILE):
            progress_df = pd.read_csv(DATA_FILE)
        else:
            progress_df = pd.DataFrame(columns=["Date", "Hours"])

        progress_df = pd.concat([progress_df, pd.DataFrame([{
            "Date": today_str,
            "Hours": study_hours
        }])], ignore_index=True)

        progress_df.to_csv(DATA_FILE, index=False)

        # Streak Calculation
        progress_df = progress_df.sort_values("Date")
        streak = 0
        for hours in reversed(progress_df["Hours"]):
            if hours > 0:
                streak += 1
            else:
                break

        st.success(f"🔥 Current Study Streak: {streak} days")

        if streak < 3:
            st.info("Good start! Keep going 💪")
        elif streak < 7:
            st.info("You're building discipline 🚀")
        else:
            st.info("Discipline level unlocked 🏆")

        # Chart
        st.header("📈 Study Progress Chart")
        fig, ax = plt.subplots()
        ax.plot(progress_df["Date"], progress_df["Hours"])
        plt.xticks(rotation=45)
        st.pyplot(fig)