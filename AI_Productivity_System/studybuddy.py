import streamlit as st
import random
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="NeuroSpark AI Planner", page_icon="", layout="wide")

# ---------- Custom Styling ----------
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}
h1, h2, h3 {
    color: #4CAF50;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.title("NeuroSpark – AI Study Companion")
st.markdown("### Smart Weekly Planner with Exam Awareness & Motivation")
st.divider()

# ---------- Sidebar Inputs ----------
st.sidebar.header("Input Details")

num_subjects = st.sidebar.number_input("Number of Subjects", min_value=1, max_value=10)

subjects = []
for i in range(int(num_subjects)):
    subjects.append(st.sidebar.text_input(f"Subject {i+1} Name"))

daily_hours = st.sidebar.number_input("Hours Per Day", min_value=1.0)

internal_exam = st.sidebar.date_input("Internal Exam Date")
semester_exam = st.sidebar.date_input("Semester Exam Date")

# ---------- Difficulty Predictor ----------
def predict_difficulty(subject):
    subject_lower = subject.lower()
    if any(word in subject_lower for word in ["python", " design of algorithm", "software engineering", "math", "logical", "aptitude"]):
        return random.randint(4, 5)
    elif any(word in subject_lower for word in ["english", "history", "communication"]):
        return random.randint(2, 3)
    else:
        return random.randint(1, 5)

# ---------- Resource Recommendation (With Links) ----------
def recommend_resource(subject):
    subject_lower = subject.lower()

    if "python" in subject_lower:
        return "🐍 [Python Official Docs](https://docs.python.org/3/) | [Real Python](https://realpython.com/)"

    elif " design of algorithm" in subject_lower:
        return "📐 [GeeksforGeeks Algorithms](https://www.geeksforgeeks.org/fundamentals-of-algorithms/)"

    elif "software engineering" in subject_lower:
        return "💻 [TutorialsPoint Software Engineering](https://www.tutorialspoint.com/software_engineering/index.htm)"

    elif "aptitude" in subject_lower:
        return "🧠 [IndiaBix Aptitude](https://www.indiabix.com/aptitude/)"

    elif "logical" in subject_lower:
        return "🧩 [IndiaBix Logical Reasoning](https://www.indiabix.com/logical-reasoning/)"

    elif "english" in subject_lower:
        return "📖 [BBC Learning English](https://www.bbc.co.uk/learningenglish)"

    else:
        return "🌐 [ Academy](https://www.khanacademy.org/)"

# ---------- Generate Plan ----------
if st.button("Generate Smart Weekly Plan"):

    if "" in subjects:
        st.error("Please fill all subject names.")
    else:

        difficulties = [predict_difficulty(s) for s in subjects]
        total_difficulty = sum(difficulties)

        today = datetime.today().date()

        days_to_internal = max(0, (internal_exam - today).days)
        days_to_semester = max(0, (semester_exam - today).days)

        exam_factor = 1.2 if days_to_internal <= 14 or days_to_semester <= 30 else 1.0

        st.subheader("📅 Your Personalized Weekly Plan")

        allocations = []

        for i in range(len(subjects)):
            weight = difficulties[i] / total_difficulty
            allocated_time = round(weight * daily_hours * exam_factor, 2)

            st.markdown(f"### 📘 {subjects[i]}")
            st.progress(difficulties[i] / 5)

            hours = int(allocated_time)
            minutes = int((allocated_time - hours) * 60)

            st.write(f"⏰ Daily Study Time: {hours}h {minutes}m")
            st.write(f"📊 Difficulty Level: {difficulties[i]}/5")

            st.markdown("📚 **Recommended Resources:**")
            st.markdown(recommend_resource(subjects[i]), unsafe_allow_html=True)

            st.divider()

            allocations.append((subjects[i], difficulties[i], f"{hours}h {minutes}m"))

        df = pd.DataFrame(allocations, columns=["Subject", "Difficulty", "Daily Time"])

        st.subheader("📊 Weekly Summary Table")
        st.dataframe(df, use_container_width=True)

        weekly_total = daily_hours * 7 * exam_factor
        st.info(f"🗓 Total Study Time This Week: {int(weekly_total)}h {int((weekly_total - int(weekly_total)) * 60)}m")

        st.subheader("📆 Exam Countdown")
        st.warning(f"Internal Exam in {days_to_internal} days")
        st.warning(f"Semester Exam in {days_to_semester} days")

        motivation_lines = [
            "🚀 Small steps daily create massive success.",
            "🔥 Discipline today builds your future.",
            "🌟 You are ahead because you plan.",
            "📌 Stay consistent. Results will follow."
        ]

        st.subheader("🔥 NeuroSpark Motivation")
        st.success(random.choice(motivation_lines))