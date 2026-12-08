import streamlit as st
from google import genai

st.set_page_config(page_title="ATS Resume & JD Analyzer", layout="centered")
st.title("ATS Resume Keyword & JD Analyzer")
st.caption("Compare your resume against any Job Description to find missing keywords and boost shortlisting.")

api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

col1, col2 = st.columns(2)
with col1:
    resume_text = st.text_area("Paste Your Resume Text", height=240)
with col2:
    jd_text = st.text_area("Paste Target Job Description (JD)", height=240)

if st.button("Analyze ATS Match"):
    if not api_key:
        st.warning("Please enter your Gemini API Key in the left sidebar.")
    elif not resume_text.strip() or not jd_text.strip():
        st.warning("Please paste both your Resume and the Job Description.")
    else:
        with st.spinner("Analyzing keyword alignment..."):
            client = genai.Client(api_key=api_key)
            prompt = f"""Act as an ATS (Applicant Tracking System) evaluator. Compare the Candidate Resume against the Target Job Description and provide:
1. Estimated ATS Match Score (0-100%) with a 1-line reason
2. Top 8 Missing Keywords / Skills from the JD
3. 3 Ready-to-Use Resume Bullet Points tailored to this JD

Candidate Resume:
{resume_text}

Target Job Description:
{jd_text}"""
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            st.markdown("### ATS Analysis Report")
            st.write(response.text)
