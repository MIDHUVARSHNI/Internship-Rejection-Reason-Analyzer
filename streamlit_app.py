import streamlit as st
import pandas as pd
from src.analyzer import classify_text, CATEGORY_TIPS

# Extra actionable suggestions per category (expanded list for UI suggestions)
SUGGESTIONS = {
    "Skills Mismatch": [
        "Improve Python projects",
        "Add relevant certifications (e.g., SQL, Cloud)",
        "Update resume keywords to match job descriptions"
    ],
    "Lack of Experience": [
        "Apply for unpaid short internships",
        "Build small projects and publish them on GitHub",
        "Highlight coursework and project outcomes on your resume"
    ],
    "Position Filled": [
        "Apply earlier and set job alerts",
        "Apply to multiple companies to increase chances"
    ],
    "Work Authorization": [
        "Clarify your visa/authorization status on applications",
        "Target employers who sponsor interns"
    ],
    "Late Application": ["Track deadlines and prepare application templates"],
    "Budget/Capacity": ["Apply broadly including unpaid/volunteer programs"],
    "Internal Hire": ["Network with employees and apply to public postings"],
    "Better Fit": ["Tailor your resume and cover letter to the role"],
    "General Rejection": ["Request feedback and improve interview prep"]
}


def analyze_emails(emails: list) -> pd.DataFrame:
    rows = []
    for e in emails:
        cat = classify_text(e)
        tip = CATEGORY_TIPS.get(cat, CATEGORY_TIPS.get('Other', ''))
        rows.append({'email_text': e, 'category': cat, 'tip': tip})
    return pd.DataFrame(rows)


def main():
    st.set_page_config(page_title='Internship Rejection Reason Analyzer', layout='wide')
    st.title('Internship Rejection Reason Analyzer')

    st.markdown('Paste rejection emails (one per line). The app will classify reasons, show counts, a bar chart, and suggestions.')

    input_text = st.text_area('Paste emails here (one per line)', height=220)
    analyze = st.button('Analyze')

    if analyze:
        lines = [l.strip() for l in input_text.splitlines() if l.strip()]
        if not lines:
            st.warning('Please paste one or more emails before clicking Analyze.')
            return

        df = analyze_emails(lines)

        # aggregated counts
        counts = df['category'].value_counts()
        most_common = counts.idxmax()
        percent = counts.max() / counts.sum() * 100

        # Top-level summary (what recruiters will see)
        st.subheader('SAMPLE OUTPUT (What Recruiters Will See)')
        st.markdown(f"**Most common reason:** {most_common} ({percent:.0f}%)")

        st.markdown('**Suggested actions:**')
        for action in SUGGESTIONS.get(most_common, [CATEGORY_TIPS.get(most_common, '')]):
            st.write('- ' + action)

        # Chart and counts
        st.subheader('Reason Counts')
        st.bar_chart(counts)

        # show full table and allow download
        st.subheader('Classifications')
        st.dataframe(df)

        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button('Download CSV', data=csv, file_name='classified_emails.csv', mime='text/csv')


if __name__ == '__main__':
    main()
