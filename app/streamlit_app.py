import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import streamlit as st
from src.database import Job, engine
from src.extraction import extract_skills
from sqlalchemy.orm import sessionmaker

st.set_page_config(layout="wide")

Session = sessionmaker(bind=engine)
session = Session()

jobs = session.query(Job).all()

user_input = st.text_input("Enter your skills, separated by commas")

user_input = user_input.split(",")
user_skills = set()
for skill in user_input:
    skill = skill.strip()
    skill = skill.lower()
    if skill:
        user_skills.add(skill)
st.write(user_skills)

job_list = []

for job in jobs:
    job_skills = extract_skills(job.description)
    matched_skills = job_skills & user_skills
    missing_skills = job_skills - user_skills
    if len(job_skills) > 0:
        match_percentage = len(matched_skills) / len(job_skills) * 100
    else:
        match_percentage = 0
    job_list.append({
        "title" : job.title,
        "company" : job.company,
        "location" : job.location,
        "skills" : job_skills,
        "matched_skills" : matched_skills,
        "match_percentage" : match_percentage,
        "missing_skills" : missing_skills
    })

skill_counts = {}

for job in job_list:
    for skill in job["skills"]:
        if skill in skill_counts:
            skill_counts[skill] += 1
        else:
            skill_counts[skill] = 1

missing_skills_counts = {}

for job in job_list:
    for skill in job["missing_skills"]:
        if skill in missing_skills_counts:
            missing_skills_counts[skill] += 1
        else:
            missing_skills_counts[skill] = 1

if missing_skills_counts:
    most_needed_skill = max(missing_skills_counts, key=missing_skills_counts.get)
    st.write(f"Learning {most_needed_skill} would help the most")

df = pd.DataFrame(job_list)
skill_df = pd.DataFrame(list(skill_counts.items()), columns=["skill", "count"])

st.title("Job List")
st.write(df)

st.bar_chart(skill_df.set_index("skill"))