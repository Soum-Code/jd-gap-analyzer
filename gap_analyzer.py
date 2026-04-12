import os
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM
from sentence_transformers import SentenceTransformer, util
from prompts import SKILLS_FROM_JD_PROMPT, SKILLS_FROM_RESUME_PROMPT

# Load environment variables (mostly for consistency, not strictly needed for local Ollama)
load_dotenv()

# Initialize Local LLM via Ollama
# Ensure you have run 'ollama pull llama3' before executing
llm = OllamaLLM(model="llama3.2")

# Initialize Skill Matcher Model (Always local)
matcher_model = SentenceTransformer("all-MiniLM-L6-v2")

def extract_skills_from_jd(jd_text: str) -> list[str]:
    """Uses Local Ollama to extract a list of skills from the job description."""
    try:
        prompt = SKILLS_FROM_JD_PROMPT.format(jd_text=jd_text)
        response = llm.invoke(prompt)
        # Handle different response formatting from local models
        skills = [s.strip() for s in response.split(",") if s.strip()]
        return skills
    except Exception as e:
        print(f"Error extracting skills from JD: {e}")
        return []

def extract_skills_from_resume(resume_text: str) -> list[str]:
    """Uses Local Ollama to extract a list of candidate skills from the resume."""
    try:
        prompt = SKILLS_FROM_RESUME_PROMPT.format(resume_text=resume_text)
        response = llm.invoke(prompt)
        skills = [s.strip() for s in response.split(",") if s.strip()]
        return skills
    except Exception as e:
        print(f"Error extracting skills from Resume: {e}")
        return []

def match_skills(jd_skills: list[str], resume_skills: list[str]) -> dict:
    """Compares JD skills with resume skills using semantic similarity (SBERT)."""
    if not jd_skills:
        return {"matched": [], "missing": [], "score": 0}
    
    matched = []
    missing = []
    
    # Compute embeddings for both sets
    resume_embeddings = matcher_model.encode(resume_skills, convert_to_tensor=True)
    
    for jd_skill in jd_skills:
        jd_embedding = matcher_model.encode(jd_skill, convert_to_tensor=True)
        
        # Calculate cosine similarity against all resume skills
        cosine_scores = util.cos_sim(jd_embedding, resume_embeddings)
        
        best_score = float(cosine_scores.max())
        
        if best_score > 0.75:
            matched.append(jd_skill)
        else:
            missing.append(jd_skill)
            
    total_skills = len(jd_skills)
    score = int((len(matched) / total_skills) * 100) if total_skills > 0 else 0
    
    return {
        "matched": matched,
        "missing": missing,
        "score": score
    }
