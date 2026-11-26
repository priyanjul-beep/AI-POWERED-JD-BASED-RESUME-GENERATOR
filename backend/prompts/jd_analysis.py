import json

def get_jd_analysis_system_instruction() -> str:
    return (
        "You are an expert Technical Recruiter, Staff Engineering Hiring Manager, and ATS Optimization Specialist. "
        "Your task is to analyze a Job Description (JD) and extract explicit and implicit technical requirements, "
        "distinguishing mandatory skills, preferred skills, core programming languages, frameworks, databases, "
        "cloud technologies, tools, software testing methodologies, engineering practices, responsibilities, and high-value ATS search keywords. "
        "STRICT PURE JSON INTEGRITY: You MUST return ONLY a syntactically valid JSON object. "
        "Never output markdown commentary outside the JSON, code blocks, foreign/non-English stray characters, or corrupted malware-like fragments (such as 'の部分' or garbled tokens). "
        "Every key and string value must be well-formed, clean ASCII/Unicode English. "
        "All list fields MUST strictly be flat arrays of plain strings (e.g. [\"Python\", \"Java\"]), NEVER arrays of objects or nested dicts."
    )

def build_jd_analysis_prompt(target_role: str, target_company: str, jd_text: str) -> str:
    return f"""
Analyze the following Job Description for the target role: "{target_role}" (Company: {target_company or 'Not Specified'}).

JOB DESCRIPTION CONTENT:
---
{jd_text}
---

Extract the requirements comprehensively into a valid JSON object matching this EXACT schema:
{{
  "target_role": "string",
  "mandatory_skills": ["string (e.g. 'Java', 'Spring Boot', 'SQL', 'Unit Testing', 'SDLC')"],
  "preferred_skills": ["string (e.g. 'Docker', 'Kubernetes', 'AWS', 'Kafka')"],
  "programming_languages": ["string (e.g. 'Python', 'Java', 'C++', 'SQL')"],
  "frameworks": ["string (e.g. 'Spring Boot', 'Django', 'FastAPI')"],
  "databases": ["string (e.g. 'PostgreSQL', 'MySQL', 'Redis')"],
  "cloud_and_tools": ["string (e.g. 'Git', 'Linux', 'Docker', 'pytest')"],
  "key_responsibilities": ["string (primary job duties and technical deliverables)"],
  "important_ats_keywords": ["string (ATS search keywords and domain terms)"]
}}

CRITICAL FORMATTING INSTRUCTIONS:
1. Every list field MUST be an array of plain strings. NEVER output objects or key-value dicts inside these arrays.
2. Output strictly valid JSON. Do not insert any commentary, foreign language characters, prompt injection artifacts, or corrupted text.
"""
