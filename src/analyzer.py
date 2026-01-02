import csv
import re
from typing import List, Dict

# Simple cleaning: lowercase, remove symbols (keep letters, numbers, spaces), normalize whitespace
def clean_text(text: str) -> str:
    if text is None:
        return ""
    text = text.lower()
    # replace non-alphanumeric characters with space
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    # collapse multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Keyword-based categories. Each category maps to a list of keywords/phrases.
CATEGORY_KEYWORDS: Dict[str, List[str]] = {
    "Position Filled": ["filled the position", "position has been filled", "cohort is already full", "slots", "limited slots", "cohort is already full"],
    "Lack of Experience": ["more relevant experience", "prior research experience", "minimum qualifications", "relevant experience"],
    "Skills Mismatch": ["stronger programming skills", "skillset aligns", "tech stack", "programming skills"],
    "Work Authorization": ["sponsor work authorization", "work authorization", "visa"],
    "Late Application": ["late", "application was late", "missed deadline"],
    "Budget/Capacity": ["budget constraints", "limited slots", "cannot add more interns", "limited slots"],
    "Internal Hire": ["internal candidates", "move forward with internal"],
    "Better Fit": ["better fit", "more closely match", "better matches"],
    "General Rejection": ["not selected", "will not be moving forward", "won't be offering you", "cannot proceed with your application"]
}

# Flatten keywords for faster matching; keep phrase ordering for phrase match
COMPILED_KEYWORDS: Dict[str, List[str]] = {k: v for k, v in CATEGORY_KEYWORDS.items()}

# Classify text by checking for presence of keywords. Return first matching category based on priority order.
CATEGORY_PRIORITY = [
    "Work Authorization",
    "Position Filled",
    "Late Application",
    "Budget/Capacity",
    "Lack of Experience",
    "Skills Mismatch",
    "Internal Hire",
    "Better Fit",
    "General Rejection"
]


def classify_text(text: str) -> str:
    """Return a category string for the given email text."""
    cleaned = clean_text(text)
    # check by phrase/keyword
    for category in CATEGORY_PRIORITY:
        keywords = COMPILED_KEYWORDS.get(category, [])
        for kw in keywords:
            kw_clean = clean_text(kw)
            if kw_clean and kw_clean in cleaned:
                return category
    return "Other"


# Mapping from category -> short improvement tip
CATEGORY_TIPS: Dict[str, str] = {
    "Position Filled": "Apply earlier and to multiple openings; set alerts for postings.",
    "Lack of Experience": "Apply for unpaid short internships or work on small projects to gain relevant experience and add concrete examples to your resume.",
    "Skills Mismatch": "Work on Python & SQL projects and practice the technologies listed in job descriptions.",
    "Work Authorization": "Clarify visa/authorization status or apply to employers that sponsor interns.",
    "Late Application": "Track deadlines and submit applications earlier; prepare a template to speed up submissions.",
    "Budget/Capacity": "Apply to more companies and alternative programs (unpaid short internships, volunteer projects).",
    "Internal Hire": "Build relationships (network) inside target organizations and apply to public postings too.",
    "Better Fit": "Tailor your resume and cover letter to match the team's required skills and projects.",
    "General Rejection": "Request feedback, improve resume and interview prep, and apply broadly to increase chances.",
    "Other": "Polish your resume, practice interviews, and keep building relevant projects."
}


def get_tip_for_category(category: str) -> str:
    """Return a short improvement tip for a given category."""
    return CATEGORY_TIPS.get(category, CATEGORY_TIPS['Other'])


def classify_csv(input_csv: str, output_csv: str, text_column: str = 'email_text') -> None:
    """Read input_csv, classify each email, and write output_csv with columns: email_text, category"""
    rows = []
    with open(input_csv, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            text = r.get(text_column, '')
            cat = classify_text(text)
            tip = get_tip_for_category(cat)
            rows.append({text_column: text, 'category': cat, 'tip': tip})

    # write out
    with open(output_csv, 'w', newline='', encoding='utf-8') as f:
        fieldnames = [text_column, 'category', 'tip']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


if __name__ == '__main__':
    import os
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    input_csv = os.path.join(base, 'data', 'rejections.csv')
    output_csv = os.path.join(base, 'output', 'classified.csv')
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    classify_csv(input_csv, output_csv)
    print(f"Wrote classifications to: {output_csv}")
