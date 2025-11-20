# Social Media Engagement Dashboard

This repository contains a simple Streamlit dashboard to visualize the `synthetic_social_media_engagement.csv` dataset.

Files added:

- `app_streamlit.py` — Streamlit app that reads the CSV, provides filters and interactive plots.
- `requirements.txt` — Python packages required to run the app.

How to run locally (Windows `cmd.exe`):

1. Install dependencies into the Python environment used by Streamlit:

```bash
python -m pip install -r "D:\DATA SCIENCE\Modeling online behaviour\requirements.txt"
```

2. Run the app:

```bash
streamlit run "D:\DATA SCIENCE\Modeling online behaviour\app_streamlit.py"
```

Notes:
- The app attempts to load the default CSV at `D:\DATA SCIENCE\synthetic_social_media_engagement.csv`. You can upload another CSV via the sidebar.
- If you use a different Python or virtual environment, make sure Streamlit is installed there and use that Python executable to run the commands.

Deployment:
- You can deploy this app to Streamlit Community Cloud, Heroku, or other hosting providers that support Python web apps.
