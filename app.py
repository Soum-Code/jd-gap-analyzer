import streamlit as st
import pandas as pd
from resume_parser import parse_resume
from jd_parser import parse_jd
from gap_analyzer import extract_skills_from_jd, extract_skills_from_resume, match_skills
from recommender import get_all_resources

# Page Setup
st.set_page_config(page_title="JD Gap Analyzer (Local LLM)", page_icon="🎯", layout="wide")

# Custom CSS for beauty
st.markdown("""
<style>
    .skill-badge {
        padding: 5px 10px;
        border-radius: 15px;
        margin: 5px;
        display: inline-block;
        font-weight: bold;
    }
    .badge-matched { background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
    .badge-missing { background-color: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
    .main { background-color: #f9fbfd; }
    .stMetric { background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
</style>
""", unsafe_allow_html=True)

# Sidebar for Setup Instruction
with st.sidebar:
    st.header("⚙️ Local AI Setup")
    st.info("""
    This app uses **Ollama** for 100% private, local analysis.
    
    **To run this:**
    1. Install [Ollama](https://ollama.com).
    2. Run: `ollama run llama3.2`
    3. Keep Ollama running in the background.
    """)
    st.success("No API Key Required!")

# Header
st.title("🎯 JD Gap Analyzer")
st.subheader("Local AI edition: Private & Secure matching using Ollama.")

# Input Section
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Job Description")
    jd_input = st.text_area("Paste the job description text here...", height=300)

with col2:
    st.markdown("### 📄 Resume PDF")
    resume_input = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

analyze_button = st.button("🚀 Analyze Match Locally", use_container_width=True)

if analyze_button:
    if not jd_input or not resume_input:
        st.error("Please provide both a job description and a resume.")
    else:
        try:
            with st.status("🔍 Analyzing your profile with Local LLM...", expanded=True) as status:
                # 1. Parse Inputs
                st.write("Reading your resume...")
                resume_text = parse_resume(resume_input)
                jd_text = parse_jd(jd_input)
                
                # 2. Extract Skills
                st.write("Ollama is extracting skills from JD...")
                jd_skills = extract_skills_from_jd(jd_text)
                
                st.write("Ollama is identifying your skills from resume...")
                resume_skills = extract_skills_from_resume(resume_text)
                
                # 3. Compare Skills
                st.write("Comparing skills (Semantic Matcher)...")
                analysis = match_skills(jd_skills, resume_skills)
                
                # 4. Get Resources
                st.write("Ollama is finding learning resources...")
                resources = get_all_resources(analysis["missing"])
                
                status.update(label="✅ Analysis Complete!", state="complete", expanded=False)

            # Result Section
            st.markdown("---")
            
            # Match Score Metric
            score = analysis["score"]
            score_color = "normal" if score > 70 else "off" if score < 50 else "inverse"
            
            _, center_col, _ = st.columns([1,1,1])
            with center_col:
                st.metric(label="Match Score", value=f"{score}%", delta_color=score_color)

            # Skills Breakdown
            res_col1, res_col2 = st.columns(2)
            
            with res_col1:
                st.markdown("### ✅ Skills You Have")
                if analysis["matched"]:
                    for skill in analysis["matched"]:
                        st.markdown(f'<span class="skill-badge badge-matched">{skill}</span>', unsafe_allow_html=True)
                else:
                    st.write("No direct matches found.")
            
            with res_col2:
                st.markdown("### ❌ Skills You Are Missing")
                if analysis["missing"]:
                    for skill in analysis["missing"]:
                        st.markdown(f'<span class="skill-badge badge-missing">{skill}</span>', unsafe_allow_html=True)
                else:
                    st.success("You match all technical skills in the JD!")

            # Resource Table
            st.markdown("### 🎓 Recommended Learning Resources")
            if resources:
                df_data = []
                for skill, resource in resources.items():
                    try:
                        name, url = resource.split(" - ", 1)
                        link_html = f'<a href="{url}" target="_blank">{name}</a>'
                    except:
                        link_html = resource
                    
                    df_data.append({
                        "Missing Skill": skill,
                        "Free Learning Resource": link_html
                    })
                
                df = pd.DataFrame(df_data)
                st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)
                
                # Download Button
                st.markdown("---")
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Gap Analysis as CSV",
                    data=csv,
                    file_name="gap_analysis.csv",
                    mime="text/csv",
                )
        except Exception as e:
            st.error(f"Error during analysis: {e}. Make sure Ollama is running.")

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center;">Built by Somnath Reddy | AI & ML Engineer | '
    '<a href="https://github.com/Soum-Code" target="_blank">github.com/Soum-Code</a></p>',
    unsafe_allow_html=True
)
