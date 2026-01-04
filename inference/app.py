from fastapi import FastAPI, HTTPException
from training.embedder import load_model, generate_resume_embedding, generate_job_embedding
from training.preprocess import preprocess_text
from training.similarity import compute_similarity
from training.skill_extractor import compare_skills
from inference.schema import MatchRequest, MatchResponse

app = FastAPI(
    title="Job-Resume Matching API",
    description="Inference service for NLP-based job–resume matching",
    version="1.0.0"
)


@app.on_event("startup")
def startup_event():
    """Load embedding model once at application startup."""
    load_model()


@app.get("/health")
def health_check():
    """Health check endpoint for monitoring and deployment."""
    return {"status": "ok"}


@app.post("/match", response_model=MatchResponse)
def match_resume_job(request: MatchRequest):
    
    if not request.resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text cannot be empty")

    if not request.job_text.strip():
        raise HTTPException(status_code=400, detail="Job description text cannot be empty")

    try:
        
        clean_resume = preprocess_text(request.resume_text, remove_stopwords=True)
        clean_job = preprocess_text(request.job_text, remove_stopwords=True)

 
        resume_vec = generate_resume_embedding("resume_infer", clean_resume)
        job_vec = generate_job_embedding("job_infer", clean_job)

 
        match_score = compute_similarity(resume_vec, job_vec)

    
        skills_result = compare_skills(request.resume_text, request.job_text)

     
        return MatchResponse(
            match_score=match_score,
            matching_skills=sorted(skills_result["matching_skills"]),
            missing_skills=sorted(skills_result["missing_skills"])
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
