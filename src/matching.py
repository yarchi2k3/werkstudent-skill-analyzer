def calculate_match(job_skills, user_skills):
    matched_skills = job_skills & user_skills
    missing_skills = job_skills - user_skills
    if len(job_skills) > 0:
        match_percentage = len(matched_skills) / len(job_skills) * 100
    else:
        match_percentage = 0
    return {
        "matched_skills" : matched_skills,
        "missing_skills" : missing_skills,
        "match_percentage" : match_percentage
    }
    