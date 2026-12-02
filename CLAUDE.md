# Bremen Werkstudent Skill Analyzer

Portfolio project: analyze which skills employers request in Informatik Werkstudent job ads around Bremen, and (next) match them against the user's own skills.

## Who the user is and how to work with them

- Student (GitHub: yarchi2k3) building this to **learn** Python, SQL/SQLAlchemy, pandas, Streamlit, Git, testing. It is also a portfolio piece for job applications.
- Has a Java/Spring university project; Python is newer to them. Knows basic SQL queries, little theory.
- **Teaching mode, not just code-writing.** Earlier sessions (with another assistant) used: explain a concept briefly, give a small "Your task", let the user write the code, then review and fix together. Keep that pattern: explain briefly, let them type the code, ask them to run it and report what they see. Don't dump large finished modules unless asked.
- Commit after each small working milestone, with a short message like "Add skill frequency bar chart to dashboard". Always ask before committing/pushing.
- Works across several machines (uni Macs and a home Windows desktop). Commands must work on **Windows PowerShell** here (`venv\Scripts\activate`, `py -0`), and mention the macOS variant only if relevant.
- Short, honest progress estimates are appreciated. Don't inflate.

## Scope (keep it narrow)

MVP: CSV import -> SQLite -> dictionary-based skill extraction -> Streamlit dashboard -> personal skill matching with a **transparent** score:
`match = matched_required_skills / all_required_skills`, plus missing skills and "which missing skill unlocks the most jobs".

Avoid for now: scraping job portals (ToS risk), LLM integration, CV parsing, auth, React/FastAPI, Docker/cloud, classifying every possible skill. TF-IDF, co-occurrence, Bremen-vs-Hamburg are optional extensions after the MVP.

Data: sample/synthetic or manually collected ads (~50-100). Do not republish full copyrighted ads in the public repo; derived stats and short samples only.

## Stack

Python, pandas, SQLite via SQLAlchemy 2.x (`declarative_base`), Streamlit, Plotly, pytest, Ruff. venv in `venv/` (gitignored). Python 3.13 / 3.15 are installed on the Windows machine.

## Layout and current state

```
src/database.py    Job model (id, title, company, location, description, employment_type,
                   source_url, publication_date, collected_at) + engine sqlite:///data/jobs.db
src/importer.py    Reads data/sample_jobs.csv, skips rows whose source_url already exists, commits
src/extraction.py  normalize() lowercases and strips non [a-z0-9\s]; extract_skills() uses a SKILLS
                   alias dict with \b word-boundary regex, returns set of skill keys
src/analysis.py    empty
src/matching.py    empty
app/streamlit_app.py  loads jobs, extracts skills per job, shows table + skill frequency bar chart
tests/test_extraction.py  3 tests (python, javascript, git)
pyproject.toml     pytest pythonpath = ["."]
```

Run (from repo root, venv active):
- Import: `python -m src.importer`
- Tests: `pytest`
- Dashboard: `streamlit run app/streamlit_app.py`

Done so far (commits): CSV importer, duplicate detection by source_url, basic dashboard, skill extraction in dashboard, skill frequency bar chart.

## Known gotchas / lessons from earlier sessions

- Streamlit run from `app/` can't import `src`; `streamlit_app.py` fixes it with a `sys.path.append` of the repo root. Run modules with `python -m src.importer` for the same reason.
- Pasted Excel/CSV data with multi-line descriptions broke the importer before (quoting). Prefer proper CSV quoting; check rows after import.
- Short aliases must use word boundaries (the `\b` pattern) so e.g. "r" or "ts" don't match inside ordinary words. `normalize()` strips non-ASCII, so German umlauts and symbols like `C++`/`C#`/`.NET` need handling before adding those skills.
- `data/jobs.db` is gitignored; each machine builds its own by running the importer.
- `collected_at` uses `datetime.utcnow` (deprecated in newer Python); switch to timezone-aware when touching it.
- `chat-ai-2026-12-02-220517.json` is the exported prior chat, untracked; it is the source of this context. Don't commit it (add to .gitignore or delete).

## Roadmap (next steps, in order)

1. Grow the SKILLS dictionary (SQL variants, Spring, Docker, TypeScript, PostgreSQL, German/English terms, skill categories: language/framework/database/tool) and add tests, incl. false-positive cases.
2. Dashboard: skills by company, ads over time, filters (company/location), job explorer with source link.
3. Personal matching: user picks skills -> match % per job, missing skills, "learn X to unlock N more jobs" (`src/matching.py` + `tests/test_matching.py`).
4. Collect real ads manually (50-100) into the CSV.
5. Quality: type hints, error handling, Ruff, importer tests, GitHub Actions (`.github/workflows/tests.yml`), README with screenshots and limitations.
6. Buffer week: demo video, cleanup, CV update.

Rough progress: weeks 1-8 of the 12-week plan are mostly done (setup, model, import, extraction, basic dashboard); matching and quality work remain.
