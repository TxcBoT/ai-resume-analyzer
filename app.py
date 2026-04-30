import streamlit as st
import pdfplumber


def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

skills = [
    "python", "java", "c++", "machine learning",
    "data analysis", "sql", "html", "css",
    "javascript", "react"
]

def match_skills(resume_text):
    return [skill for skill in skills if skill in resume_text.lower()]

def extract_job_skills(job_text):
    return [skill for skill in skills if skill in job_text.lower()]

def calculate_score(matched_skills):
    return round((len(matched_skills) / len(skills)) * 100, 2)

def get_missing_skills(matched_skills):
    return [skill for skill in skills if skill not in matched_skills]


def show_skill_tags(skills_list, color_type="success"):
    cols = st.columns(4)  # 4 tags per row
    for i, skill in enumerate(skills_list):
        with cols[i % 4]:
            if color_type == "success":
                st.success(skill.upper())
            elif color_type == "error":
                st.error(skill.upper())
            else:
                st.info(skill.upper())


st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.markdown("<h1 style='text-align: center;'>AI Resume Analyzer</h1>", unsafe_allow_html=True)
st.markdown("### 🚀 Improve your resume with AI")


col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("📄 Upload Resume (PDF)", type=["pdf"])

with col2:
    job_desc = st.text_area("💼 Paste Job Description")


if uploaded_file:
    st.success("✅ File uploaded successfully!")

    text = extract_text(uploaded_file)

    matched_skills = match_skills(text)
    job_skills = extract_job_skills(job_desc)

  
    if job_desc and job_skills:
        st.subheader("📌 Job Required Skills")
        show_skill_tags(job_skills, "info")

        match_count = len([s for s in job_skills if s in matched_skills])
        match_score = (match_count / len(job_skills)) * 100

        st.subheader("🎯 Job Match Score")
        st.progress(int(match_score))
        st.write(f"{round(match_score,2)}% match")

    
    st.subheader("✅ Matched Skills")
    if matched_skills:
        show_skill_tags(matched_skills, "success")
    else:
        st.warning("No matching skills found")

    
    score = calculate_score(matched_skills)

    st.subheader("📊 Resume Score")
    st.progress(int(score))
    st.write(f"{score}%")

   
    missing_skills = get_missing_skills(matched_skills)

    st.subheader("❌ Skills You Should Add")
    show_skill_tags(missing_skills, "error")


st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")