# Internship Rejection Reason Analyzer

This small project demonstrates how to take a set of internship rejection emails, clean the text, and classify each email using a simple keyword-based classifier.

What you'll find:
- `data/rejections.csv` — sample dataset (15 example rejection emails).
- `src/analyzer.py` — cleaning and classification logic.
- `run_analysis.py` — simple runner that writes `output/classified.csv` and prints counts.

How it works (contract):
- Input: CSV with a header `email_text` containing each rejection email as a row.
- Output: CSV `output/classified.csv` with columns `email_text` and `category`.
- Error modes: missing column -> blank text classified as `Other`.

Quick start (Windows PowerShell):

1. Create (or activate) a Python environment with Python 3.8+.
2. From project root (where this README lives) run:

```powershell
python run_analysis.py
```

This will generate `output/classified.csv` and print classification counts.

Next steps / improvements:
- Replace the keyword classifier with a trained classifier (Logistic Regression / BERT).
- Add more labeled examples and unit tests.
- Expand cleaning (stopword removal, stemming) and phrase/regex matching.
- Add confidence/score when using a statistical model.

Generating the bar chart
- If `matplotlib` is installed, running `python run_analysis.py` will also produce `output/bar_chart.png` (a bar chart of rejection reason counts).
- If matplotlib is not installed the script will still produce `output/classified.csv` and print counts; install matplotlib with `pip install matplotlib` to enable chart generation.

Tips mapping
- The output CSV now includes a `tip` column which maps each predicted reason to a short improvement suggestion (for example: `Skills Mismatch` -> "Work on Python & SQL projects").

Streamlit UI
- A Streamlit app is included at `streamlit_app.py`. To run the interactive UI locally, install dependencies and run:

```powershell
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The UI lets you paste multiple rejection emails (one per line), click Analyze, and see:
- Most common reason with percentage
- Suggested actions (top suggestions for the most common reason)
- Bar chart of reason counts
- Table of per-email classification and a CSV download button

Deploying this as a website (Streamlit Community Cloud)
---------------------------------------------------

The fastest way to make this a public website is Streamlit Community Cloud. Steps:

1. Create a GitHub repository and push your project (project root should contain `streamlit_app.py` and `requirements.txt`). Example commands:

```powershell
cd "c:\Users\ADMIN\OneDrive\Desktop\internship improver\internship_rejection_analyzer"
git init
git add .
git commit -m "Initial commit - Internship Rejection Reason Analyzer"
# replace <your-git-remote> with your GitHub repo URL
git remote add origin <your-git-remote>
git branch -M main
git push -u origin main
```

2. Go to https://streamlit.io/cloud and sign in with GitHub.
3. Click "New app", choose the repository and branch, and set the main file to `streamlit_app.py`.
4. Click "Deploy". Streamlit Cloud will install packages from `requirements.txt` and start your app.

Notes for Streamlit Cloud:
- Keep `streamlit_app.py` at repository root. The default entrypoint is required.
- `requirements.txt` should list all Python packages the app needs (we included `streamlit`, `pandas`, `matplotlib` already).

Alternative: Deploy to Render or Heroku
-------------------------------------

If you prefer full control or want to host elsewhere (Render/Heroku), use the included `Procfile` and these general steps:

1. Ensure `Procfile` exists at project root (it is included).
2. Push to GitHub (same as above) and connect the repo to Render or Heroku.
3. On Render/Heroku create a new web service and point it to your repo; set the build command to `pip install -r requirements.txt` and the start command will use the `Procfile`.

Docker option (optional)
------------------------
If you want a Docker image, add a simple Dockerfile (example below) and deploy to services that accept Docker images.

Example Dockerfile (optional):

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "streamlit_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
```

After deploying, open the app URL provided by the host. The Streamlit UI will let you paste emails and click Analyze to see the reason, chart, and suggested improvements.

If you'd like, I can prepare a GitHub-friendly commit message and show the exact GitHub steps with your repo name filled in—tell me the repo URL or whether you want me to create a ZIP you can upload to GitHub.
