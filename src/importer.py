from src.database import Job, engine
from sqlalchemy.orm import sessionmaker
import pandas as pd

Session = sessionmaker(bind=engine)
session = Session()

df = pd.read_csv("data/sample_jobs.csv")

for index, row in df.iterrows():
    existing_job = session.query(Job).filter_by(source_url=row["source_url"]).first()

    if existing_job:
        continue

    new_job = Job(
        title=row["title"],
        company=row["company"],
        location=row["location"],
        description=row["description"],
        employment_type=row["employment_type"],
        source_url=row["source_url"],
        publication_date=pd.to_datetime(row["publication_date"]).date()
    )
    session.add(new_job)

session.commit()