import streamlit as st
import pandas as pd

# Page title
st.title("📚 My Study Planner")

# Ask for the student's name and greet them
name = st.text_input("What is your name?")
if name:
    st.write(f"Hello, {name}! Let's plan your study time. 👋")

# Slider: study hours per day (1 to 8)
hours = st.slider("Study hours per day", min_value=1, max_value=10, value=2)

# Multiselect: choose the subjects
subjects = st.multiselect(
    "Choose your subjects", ["Python", "AI", "Maths", "English"]
)

# Run this block only when the button is clicked
if st.button("Make my plan"):
    if not subjects:
        # Friendly warning when nothing is chosen
        st.warning("Please pick at least one subject first 🙂")
    else:
        # Split the hours equally
        per_subject = hours / len(subjects)

        # Put the plan in a table (DataFrame)
        plan = pd.DataFrame({
            "Subject": subjects,
            "Hours per day": [per_subject] * len(subjects),
        })

        st.subheader("Your plan")
        # Show hours with 1 decimal, e.g. 1.0
        st.table(plan.set_index("Subject").style.format("{:.1f}"))

        # Bar chart of the same data
        st.bar_chart(plan.set_index("Subject"))
