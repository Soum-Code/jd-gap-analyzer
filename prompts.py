SKILLS_FROM_JD_PROMPT = """
Given a raw job description text, extract all required technical skills, tools, frameworks, and technologies.
Return them as a comma-separated list only. No explanation. No bullet points. Just the list.

Job Description:
{jd_text}
"""

SKILLS_FROM_RESUME_PROMPT = """
Given a resume text, extract all technical skills, tools, frameworks, and technologies the candidate has.
Return as a comma-separated list only.

Resume Text:
{resume_text}
"""

RESOURCE_PROMPT = """
Given a skill name, return exactly one free online learning resource for it. 
Format: "Resource Name - URL"
Only return that one line. Nothing else.

Skill: {skill}
"""
