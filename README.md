# My Study Planner

A small Streamlit app for beginners. The student enters their name, picks
study hours per day (1–8) and some subjects (Python, AI, Maths, English).
Clicking **Make my plan** splits the hours equally and shows a table and a
bar chart. If no subject is chosen, a friendly warning appears.

No API keys, database or external services are needed.

## Run locally

```bash
# 1. Create a virtual environment
python -m venv .venv

# 2. Activate it
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac / Linux

# 3. Install the requirements
pip install -r requirements.txt

# 4. Start the app
streamlit run app.py
```

The app opens at http://localhost:8501. Press `Ctrl+C` in the terminal to stop.

## Deploy (Streamlit Community Cloud, free)

1. Push this project to a public GitHub repository.
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, pick your repository and branch, and set the main
   file to `app.py`.
4. Click **Deploy**. After a minute you get a public link to share.

Any new `git push` to the repository updates the live app automatically.
