# JD Gap Analyzer

Paste a job description, upload your resume, and see which of the required skills you already have and which are missing. It runs on your own computer, so your resume is never uploaded and you don't need an API key.

## How it works

1. **Extract** the skills from the job description and the resume with Llama 3.2, running in Ollama.
2. **Match** them by meaning with `all-MiniLM-L6-v2`.
3. **Show** the score, the matched and missing skills, and a CSV to download.

Skills are matched by meaning rather than by exact words. A skill counts as matched when its cosine similarity to one of your skills is above 0.75. The score is the share of the job's skills that matched.

## Run it

1. Install [Ollama](https://ollama.com), then get the model:
   ```bash
   ollama pull llama3.2
   ```
2. Install and start the app:
   ```bash
   git clone https://github.com/Soum-Code/jd-gap-analyzer.git
   cd jd-gap-analyzer
   pip install -r requirements.txt
   streamlit run app.py
   ```

`sample_jd.txt` has a job description you can try.

## Known limits

- **Check the learning links.** Llama 3.2 suggests them from memory, so some may not exist.
- The 0.75 cut-off was chosen by hand and hasn't been tested on labelled data.
- The resume must be a PDF with real text, not a scan.

## Files

| File | What it does |
|---|---|
| `app.py` | Streamlit interface |
| `gap_analyzer.py` | Extracts and matches skills |
| `recommender.py` | Suggests a resource for each missing skill |
| `resume_parser.py`, `jd_parser.py` | Read and clean the text |
| `prompts.py` | Prompts for the LLM |

## License

[MIT](LICENSE)
