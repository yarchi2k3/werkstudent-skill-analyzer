import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import streamlit as st
from src.database import Job, engine
from src.extraction import extract_skills
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
session = Session()

jobs = session.query(Job).all()

job_list = []

for job in jobs:
    job_list.append({
        "title" : job.title,
        "company" : job.company,
        "location" : job.location,
        "skills" : extract_skills(job.description)
    })

df = pd.DataFrame(job_list)

st.title("Job List")
st.write(df)