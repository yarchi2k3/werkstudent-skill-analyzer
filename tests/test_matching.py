import pytest
from src.matching import calculate_match

def test_partial_match():
    job_skills = {"java", "sql", "git"}
    user_skills = {"java", "git"}

    result = calculate_match(job_skills, user_skills)

    assert result["matched_skills"] == {"java", "git"}
    assert result["missing_skills"] == {"sql"}
    assert result["match_percentage"] == pytest.approx(66.67, abs=0.01)

def test_job_without_skills():
    job_skills = set()
    user_skills = {"java", "git"}

    result = calculate_match(job_skills, user_skills)

    assert result["matched_skills"] == set()
    assert result["missing_skills"] == set()
    assert result["match_percentage"] == 0

def test_user_without_skills():
    job_skills = {"java", "sql", "git"}
    user_skills = set()
    result = calculate_match(job_skills, user_skills)

    assert result["matched_skills"] == set()
    assert result["missing_skills"] == {"java", "sql", "git"}
    assert result["match_percentage"] == 0

def test_perfect_match():
    job_skills = {"java", "sql", "git", "python"}
    user_skills = {"java", "sql", "git", "python"}

    result = calculate_match(job_skills, user_skills)

    assert result["matched_skills"] == {"java", "sql", "git", "python"}
    assert result["missing_skills"] == set()
    assert result["match_percentage"] == 100
