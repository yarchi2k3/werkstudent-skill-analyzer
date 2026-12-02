# Bremen Werkstudent Skill Analyzer

A Python application that analyzes skills requested in Informatik Werkstudent job advertisements around Bremen, and compares them against a student's current skill profile.

## Features

- Import job advertisements from CSV
- Store job data in a SQLite database
- Extract requested skills automatically using a dictionary-based matching system
- Visualize the most commonly requested skills
- Enter your own skills and see a match percentage for each job
- See which skills are missing for each job
- Get a suggestion for which skill to learn next, based on which missing skill appears most often

## Tech Stack

- Python 3.9+
- pandas – data handling and CSV import
- SQLAlchemy – database ORM
- SQLite – local database storage
- Streamlit – web dashboard and user interface
- pytest – automated testing

## Running Locally

1. Clone the repository
   ```bash
   git clone https://github.com/yarchi2k3/werkstudent-skill-analyzer.git
   cd werkstudent-skill-analyzer
   ```

2. Create and activate a virtual environment
    ```bash
    python -m venv venv
    source venv/bin/activate   # Mac/Linux
    venv\Scripts\Activate.ps1  # Windows PowerShell
    ```

3. Install dependencies
    ```bash
    pip install -r requirements.txt
    ```


4. Set up the database and import sample data
    ```bash
    python -m src.database
    python -m src.importer
    ```

5. Run the dashboard
    ```bash
    streamlit run app/streamlit_app.py
    ```

## Screenshot

![Dashboard screenshot](docs/dashboard_screenshot.png)

## Limitations

- The skill dictionary is currently small and manually maintained. It will miss skills not explicitly listed, and may need expansion as more job postings are analyzed.
- Skill extraction is purely dictionary/regex-based (no machine learning or AI), so it cannot understand context, intent, or skills phrased in unusual ways.
- Sample data is limited (a handful of manually entered job postings) rather than a large automated dataset, since this project intentionally avoids web scraping due to terms-of-service concerns.
- Job descriptions were entered manually; real-world copy-pasted job postings often contain inconsistent formatting (line breaks, quotes, commas) that can break naive CSV parsing — this was a real issue encountered during development.
- The matching algorithm treats all skills as equally weighted and does not distinguish between "required" and "nice-to-have" skills.
- Dates, locations, and company names are not yet validated or standardized (e.g., "Bremen" vs "Bremen, Germany" would be treated as different values).

## What I Learned

- **Environment setup is harder than it looks.** Getting this project working consistently across three different machines (two university Macs and my home Windows desktop) taught me more about Python environments, PATH issues, and dependency management than any single tutorial could have. Debugging a Python 3.15/numpy incompatibility on Windows — including watching packages fail to compile from source — was frustrating in the moment, but gave me a much better understanding of what a virtual environment and `requirements.txt` actually protect you from.

- **Real-world data is messy, and that's the real challenge.** I expected skill extraction to be the hard part of this project. In practice, the hardest bugs came from things like character encoding mismatches (Excel saving German text in Windows-1252 instead of UTF-8) and malformed CSV files caused by copy-pasting raw job postings from job boards. Fixing these taught me to simplify rather than fight messy data — I rewrote the sample data by hand instead of trying to parse broken input.

- **Regex word boundaries matter more than I expected.** Early on, I assumed simple substring matching would be enough to detect skills like "Java" in job descriptions. Realizing that this would incorrectly match "Java" inside "JavaScript" — and fixing it with `\b` word boundaries — was a small but genuinely satisfying debugging moment that made me think more carefully about edge cases in text processing.

- **ORMs make more sense once you see the SQL they generate.** Defining a database table as a Python class felt abstract at first, but actually inspecting the SQLite file directly (via the `.schema` command) and seeing the exact `CREATE TABLE` statement SQLAlchemy generated helped the concept click.

- **Small mistakes compound if you don't fix them immediately.** Forgetting to update `requirements.txt` after fixing a bug meant I hit the exact same numpy error again in a later session. It was a good lesson in why "it works on my machine right now" isn't the same as "it's actually fixed."