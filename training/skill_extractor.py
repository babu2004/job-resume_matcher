from typing import List, Dict,Set

SKILLS = {
    "python",
    "sql",
    "aws",
    "docker",
    "nlp",
    "machine learning"
}

def extract_skills(text:str) ->Set[str]:

    if not text:
        return set()
    
    text = text.lower()
    found_skills = set()

    for skill in SKILLS:
        if skill in text:
            found_skills.add(skill)

    return found_skills

def compare_skills(resume_text:str,job_text:str) -> dict[str,Set[str]]:

    resume_skills = extract_skills(resume_text)
    job_skills    = extract_skills(job_text)

    matching_skills = resume_skills.intersection(job_skills)
    missing_skills  = job_skills.difference(resume_skills)

    return {
        "matching_skills":matching_skills,
        "missing_skills" :missing_skills 
    }
    