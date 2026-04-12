import time
from langchain_ollama import OllamaLLM
from prompts import RESOURCE_PROMPT

# Initialize Local LLM via Ollama
llm = OllamaLLM(model="llama3.2")

def get_resource(skill: str) -> str:
    """Fetches identifying resource link for a given skill using local Ollama."""
    try:
        prompt = RESOURCE_PROMPT.format(skill=skill)
        response = llm.invoke(prompt)
        return response.strip()
    except Exception as e:
        print(f"Error fetching resource for {skill}: {e}")
        return "Search on Coursera or YouTube"

def get_all_resources(missing_skills: list[str]) -> dict:
    """Loops through missing skills and gets a resource for each."""
    resources = {}
    for skill in missing_skills:
        # No strict rate limit for local models, but small sleep for UI breathing room
        time.sleep(0.2)
        resource_line = get_resource(skill)
        resources[skill] = resource_line
    return resources
