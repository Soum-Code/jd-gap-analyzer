def parse_jd(jd_text: str) -> str:
    """Cleans the raw job description text by removing extra whitespace."""
    if not jd_text:
        return ""
    
    # Strip extra spaces and newlines
    cleaned_text = " ".join(jd_text.strip().split())
    return cleaned_text
