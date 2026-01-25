# 🎯 Internship Rejection Reason Analyzer

A sophisticated Python tool that analyzes rejection emails, identifies patterns, provides sentiment/tone analysis, and delivers personalized actionable feedback to help you improve future applications.

## ✨ Features

### 📊 Intelligent Analysis
- **Rejection Reason Classification** — Identifies why you were rejected (Skills Mismatch, Lack of Experience, Position Filled, Work Authorization, Late Application, Budget/Capacity, Internal Hire, Better Fit, General Rejection)
- **Sentiment Analysis** — Detects if the tone is Positive, Neutral, or Negative
- **Tone Analysis** — Classifies email tone as Professional, Formal, Casual, or Harsh
- **Interactive Visualizations** — Beautiful charts for:
  - Rejection reason distribution (pie chart)
  - Tone analysis breakdown (bar chart)
  - Sentiment distribution (bar chart)

### 🎨 Beautiful UI with CSS
- Custom gradient backgrounds and interactive color scheme
- Responsive metric cards showing key insights
- Color-coded feedback boxes (green for positives, orange for improvements, blue for insights)
- Emoji-enhanced interface for better visual communication
- Smooth hover effects and animations on buttons

### 💡 Actionable Feedback
- **Personalized Improvement Plan** — For each rejection reason, get specific actions to take
- **Category-Specific Tips** — Expert suggestions tailored to your rejection type
- **Ranking** — Rejections ranked by frequency with percentages
- **Detailed Insights** — Understand what went wrong and how to fix it next time

## 📁 Project Structure

```
internship_rejection_analyzer/
├── README.md                 # This file
├── requirements.txt         # Python dependencies
├── streamlit_app.py         # Interactive web UI
├── run_analysis.py          # CLI runner
├── Procfile                 # Deployment config
├── data/
│   └── rejections.csv       # Sample rejection emails
├── output/
│   └── classified.csv       # Analysis output
└── src/
    └── analyzer.py          # Core analysis logic
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Setup

1. Navigate to project directory:
```powershell
cd "c:\Users\ADMIN\OneDrive\Desktop\internship improver\internship_rejection_analyzer"
```

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

3. Run the interactive Streamlit app:
```powershell
streamlit run streamlit_app.py
```

4. Open your browser to `http://localhost:8501` and start analyzing!

## 💻 Usage

### Interactive Web App
1. Copy rejection emails from your inbox
2. Paste them into the text area (one per line)
3. Click "🔍 Analyze Emails"
4. View:
   - Summary metrics and statistics
   - Interactive charts for rejection reasons, tone, and sentiment
   - Personalized improvement plan with actionable steps
   - Detailed classification table
5. Download results as CSV for further analysis

### Command Line
```powershell
python run_analysis.py
```

Processes `data/rejections.csv` and writes results to `output/classified.csv`

## 📊 Analysis Outputs

### Rejection Categories
- **Skills Mismatch** — Your technical skills don't match job requirements
- **Lack of Experience** — You lack relevant work or project experience
- **Position Filled** — Position was filled by another candidate
- **Work Authorization** — Visa/work authorization issues
- **Late Application** — Applied after deadline or position closed
- **Budget/Capacity** — Company budget constraints
- **Internal Hire** — Position filled by internal candidate
- **Better Fit** — Another candidate was a better match
- **General Rejection** — Generic rejection (requires more investigation)

### Sentiment Values
- **Positive** — Email contains encouraging or hopeful language
- **Neutral** — Balanced, professional tone with no strong sentiment
- **Negative** — Contains discouraging or harsh language

### Tone Types
- **Professional** — Standard business tone
- **Formal** — Structured, official language
- **Casual** — Informal, friendly approach
- **Harsh** — Negative or critical language

## 🛠️ Improvement Suggestions

Each rejection category includes specific actions:

**Skills Mismatch:**
- 🎓 Improve Python projects on GitHub
- 📜 Add relevant certifications (SQL, Cloud, AWS)
- 💻 Practice coding challenges on LeetCode/HackerRank

**Lack of Experience:**
- 🚀 Apply for unpaid short internships or volunteer projects
- 📁 Build small projects and publish on GitHub
- 🎯 Highlight coursework and projects on resume

**Position Filled:**
- ⏰ Apply earlier and set job alerts
- 📊 Apply to multiple companies
- 📅 Create an internship deadline tracker

**And more for each category!**

## 📈 Key Insights from Data

The analyzer provides:
1. **Distribution Analysis** — Which rejection reasons are most common
2. **Pattern Recognition** — Identify trends across multiple rejections
3. **Sentiment Trends** — Understand if companies are giving encouraging feedback
4. **Tone Analysis** — Gauge how formal vs. casual companies are
5. **Actionable Roadmap** — Priority-ordered list of improvements

## 🎯 For Different Rejection Types

### If Position Filled (Most Common)
→ Apply earlier in recruitment cycles
→ Apply to many more positions
→ Set up job alerts

### If Skills Mismatch (Most Common)
→ Focus on technical skill development
→ Build portfolio projects
→ Learn the tech stack mentioned in job descriptions

### If Lack of Experience (Most Common)
→ Seek unpaid/volunteer opportunities
→ Contribute to open source
→ Build small independent projects

## 📥 Download Results

Export your analysis as CSV containing:
- Email text
- Rejection reason category
- Improvement tip
- Sentiment analysis
- Tone classification

Perfect for tracking progress over time!

## 🔧 Technical Details

### Classification Algorithm
- Keyword-based pattern matching
- Priority-ordered category checking
- Customizable keyword dictionaries

### Sentiment Analysis
- Positive/negative word lists
- Word count comparison
- Three-tier classification (Positive/Neutral/Negative)

### Tone Detection
- Formal word indicators
- Casual language detection
- Harsh language identification

## 🤝 Contributing

To improve the analyzer:
1. Add more keywords to `CATEGORY_KEYWORDS` in `analyzer.py`
2. Expand sentiment/tone word lists
3. Add new rejection categories
4. Improve suggestion text in `SUGGESTIONS` dict

## 📝 License

This project is open source and available for personal and educational use.

---

**Remember:** Every rejection is feedback. Use this tool to identify patterns and take targeted action. Most successful people face many rejections before landing their opportunity! 🚀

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
