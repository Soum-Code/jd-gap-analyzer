# JD Gap Analyzer

A precision-driven analysis tool designed to bridge the gap between candidate resumes and job descriptions using local Large Language Models and semantic embeddings.

## Project Overview

The JD Gap Analyzer is built for early-career AI/ML professionals to perform deep semantic analysis on job requirements. Unlike traditional keyword-matching systems, this tool utilizes Sentence-BERT (SBERT) to identify conceptual matches between a candidate's experience and the technical demands of a role. The system runs entirely on local hardware via Ollama, ensuring data privacy and removing dependency on external API keys.

## Features

- **Semantic Skill Alignment**: Utilizes the 'all-MiniLM-L6-v2' transformer model to calculate cosine similarity between skills, ensuring synonyms and related technologies are correctly identified.
- **Local LLM Extraction**: Leverages Llama 3.2 via Ollama to intelligently extract technical entities from unstructured job descriptions and PDF resumes.
- **Privacy-Centric Architecture**: All processing is performed locally on the user's hardware. No personal resume data or job descriptions are transmitted to third-party cloud services.
- **Automated Resource Mapping**: Identifies missing technical competencies and maps them to high-quality free online learning resources.
- **Data Export**: Generates a comprehensive gap analysis report available for download in CSV format.

## Technology Stack

- **Core Engine**: Python 3.10
- **Natural Language Processing**: Ollama (Llama 3.2), Sentence-Transformers (SBERT)
- **Frameworks**: LangChain, Pandas
- **UI/UX**: Streamlit
- **PDF Parsing**: pdfplumber

## Installation and Setup

### Prerequisites

1. Install Ollama from [ollama.com](https://ollama.com).
2. Download the required model:
   ```bash
   ollama pull llama3.2
   ```

### Execution

1. Clone this repository to your local machine.
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure the Ollama service is running in the background.
4. Launch the application:
   ```bash
   streamlit run app.py
   ```

## Project Structure

- `app.py`: Main Streamlit application and user interface.
- `gap_analyzer.py`: Contains logic for skill extraction and semantic matching.
- `recommender.py`: Handles the mapping of missing skills to learning resources.
- `resume_parser.py`: Logic for extracting and cleaning text from PDF files.
- `jd_parser.py`: Utilities for cleaning raw job description text.
- `prompts.py`: Standardized templates for LLM interactions.

## How to Use

1. **Input Job Description**: Paste the target job description into the dedicated text area.
2. **Upload Resume**: Provide your resume in PDF format via the file uploader.
3. **Analyze**: Trigger the 'Analyze Match Locally' process.
4. **Review Results**: Examine the Match Score, successfully matched skills, and identified gaps with recommended resources.

---

### Author
Somnath Reddy | AI & ML Engineer
[GitHub Profile](https://github.com/Soum-Code)
