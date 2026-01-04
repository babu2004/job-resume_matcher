import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resume_vec:np.ndarray,job_vec:np.ndarray) -> float:

    if resume_vec is None or job_vec is None:
        raise ValueError("Embadding vectors cann't be none")
    
    #converting embadded vectors(np.ndarray) into 2d array for sklearn
    resume_vec = resume_vec.reshape(1,-1)
    job_vec    = job_vec.reshape(1,-1)
    
    similarity = cosine_similarity(resume_vec,job_vec)[0][0]
    match_score = similarity * 100

    return round(match_score,2)