import streamlit as st
import sys
import os


from resume_engine import match_candidates

st.title("AI Resume Screening System")

job_description = st.text_area("Enter Job Description")

skills_input = st.text_input("Enter Required Skills (comma separated)")
domain = st.text_input("Enter Domain (Cloud, Software, Data)")
experience = st.number_input("Minimum Experience", 0, 20)

if st.button("Find Candidates"):

    if not job_description:
        st.warning("Please enter a job description")
    
    else:
        job_skills = [s.strip().lower() for s in skills_input.split(",") if s.strip()]

    results = match_candidates(
        job_description,
        job_skills,
        domain,
        experience,
    )

    st.dataframe(results[[
        "candidate_name",
        "primary_role",
        "years_experience",
        "matched_skills",
        "final_score",
    ]])