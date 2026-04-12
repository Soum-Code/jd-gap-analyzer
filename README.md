# JD Gap Analyzer (Local AI Edition) 🎯

A smart AI-powered tool that identifies the gap between your resume and a job description using a local LLM via **Ollama**. No API keys required, 100% private.

![Screenshot here]

### Why I built this
As an early-career AI developer, I wanted to create a tool that respects data privacy while providing highly accurate semantic matching. By using local models, your resume and personal data never leave your machine.

### Features
- **100% Local Inference:** Uses Ollama and Sentence-Transformers on your hardware.
- **Semantic skill matching:** Uses sentence-transformers (`all-MiniLM-L6-v2`) to find conceptual matches.
- **Privacy First:** No cloud API calls; no data shared with third parties.
- **Automated learning path:** Generates free learning resource links for missing skills.
- **PDF Support:** Directly parses resume PDFs using `pdfplumber`.

### Tech Stack
- **AI Engine:** Ollama (Llama 3).
- **Embeddings:** Sentence-Transformers (all-MiniLM-L6-v2).
- **Backend:** Python 3.10, LangChain-Ollama.
- **Frontend:** Streamlit.

### Setup Instructions
1. **Install Ollama**: Download from [ollama.com](https://ollama.com).
2. **Pull the Model**:
   ```bash
   ollama pull llama3
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the app**:
   ```bash
   streamlit run app.py
   ```

### Project Structure
- `app.py`: Streamlit frontend with local setup instructions.
- `gap_analyzer.py`: Skill extraction and matching logic using Ollama.
- `recommender.py`: Fetching learning resources via local LLM.
- `resume_parser.py`: PDF text extraction logic.
- `jd_parser.py`: Job description cleaning logic.
- `prompts.py`: LLM prompt templates.

### How to Use
1. **Start Ollama**: Ensure the Ollama service is running.
2. **Paste JD**: Copy the job description text.
3. **Upload Resume**: Upload your resume PDF.
4. **Analyze**: Click "Analyze Match Locally" and watch the local model work.

---
Built by [Somnath Reddy](https://github.com/Soum-Code) | AI & ML Engineer
