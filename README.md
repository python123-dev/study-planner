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

## Docker

Install and start Docker Desktop, then run these in the project folder:

```bash
# Build the image
docker build -t study-planner .

# Run it
docker run --rm -p 8501:8501 study-planner
```

Open http://localhost:8501. Press `Ctrl+C` to stop.

To use a different port inside the container, set `PORT` and map the same port:

```bash
docker run --rm -e PORT=9000 -p 9000:9000 study-planner
```

## Deploy to Render

1. Push this project to GitHub.
2. Go to https://render.com, then click **New** > **Web Service** and pick
   your repository.
3. Choose **Docker** as the runtime (language).
4. Click **Deploy**. When the build finishes, Render shows your public link.

## Deploy (Streamlit Community Cloud, free)

1. Push this project to a public GitHub repository.
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, pick your repository and branch, and set the main
   file to `app.py`.
4. Click **Deploy**. After a minute you get a public link to share.

Any new `git push` to the repository updates the live app automatically.
