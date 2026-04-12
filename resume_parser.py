import pdfplumber

def parse_resume(pdf_file) -> str:
    """Extracts text from an uploaded resume PDF and cleans whitespace."""
    text = ""
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        
        # Clean extra whitespace and newlines
        cleaned_text = " ".join(text.split())
        return cleaned_text
    except Exception as e:
        print(f"Error parsing resume: {e}")
        return ""
