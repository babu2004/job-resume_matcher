from preprocess import preprocess_text
from similarity import compute_similarity
from skill_extractor import compare_skills
from embedder import generate_job_embedding,generate_resume_embedding

def main():
    resume_text = """
    Data Scientist with 3+ years of experience.
    Skilled in Python, SQL, NLP, and machine learning.
    Experience with AWS and Docker.
    """

    job_text = """
    Looking for a Machine Learning Engineer with strong Python skills.
    Experience in AWS, Docker, and NLP is required.
    """

    #text preprocessing 

    clean_resume = preprocess_text(resume_text,remove_stopwords=True)
    clean_job    = preprocess_text(job_text,remove_stopwords=True)

    #converting text into vectors

    resume_vec = generate_resume_embedding("resume_test",clean_resume)
    job_vec    = generate_job_embedding("job_test",clean_job)

    #matching score

    match_score = compute_similarity(resume_vec,job_vec)

    #skill comparision

    skills_result = compare_skills(resume_text,job_text)

    print("===== Resume ↔ Job Matching Result =====")
    print(f"Match Score: {match_score:.2f}")
    print(f"Matching Skills: {skills_result['matching_skills']}")
    print(f"Missing Skills: {skills_result['missing_skills']}")

if __name__ == "__main__":
    main()