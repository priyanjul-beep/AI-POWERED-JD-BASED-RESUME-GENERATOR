from typing import List, Optional, Dict, Any, Union
from pydantic import BaseModel, Field, field_validator, model_validator


def _coerce_string_list(v: Any, field_name: str = "list") -> List[str]:
    """Safely coerces any input (list of dicts, comma-separated string, dict, or list of strings) into List[str]."""
    if v is None:
        return []
    if isinstance(v, str):
        cleaned = v.strip()
        if not cleaned:
            return []
        if '\n' in cleaned:
            return [line.strip().lstrip('•-* ').strip() for line in cleaned.split('\n') if line.strip()]
        if ',' in cleaned and not cleaned.startswith('{'):
            return [item.strip() for item in cleaned.split(',') if item.strip()]
        return [cleaned]
    if isinstance(v, list):
        result = []
        for item in v:
            if item is None:
                continue
            if isinstance(item, str):
                if item.strip():
                    result.append(item.strip())
            elif isinstance(item, dict):
                # Handles production issue: {'name': 'LeetCode', 'description': 'Solved 900+...'}
                name = item.get('name') or item.get('title') or item.get('heading') or item.get('skill') or ''
                desc = item.get('description') or item.get('detail') or item.get('content') or item.get('value') or ''
                if name and desc:
                    result.append(f"{name}: {desc}")
                elif name or desc:
                    result.append(str(name or desc))
                else:
                    joined = " ".join(str(val) for val in item.values() if val is not None)
                    if joined.strip():
                        result.append(joined.strip())
            else:
                result.append(str(item).strip())
        return result
    if isinstance(v, dict):
        result = []
        for k, val in v.items():
            if isinstance(val, (list, tuple)):
                for sub in val:
                    result.append(f"{k}: {sub}")
            elif isinstance(val, dict):
                sub_str = " ".join(str(x) for x in val.values() if x is not None)
                result.append(f"{k}: {sub_str}")
            elif val is not None:
                result.append(f"{k}: {val}")
        return result
    return [str(v)]


class ChangeDetail(BaseModel):
    section: Optional[str] = Field(default="General", description="Section changed: Technical Skills, Work Experience, Projects, Professional Summary")
    change_type: Optional[str] = Field(default="MODIFIED", description="ADDED, MODIFIED, or REMOVED")
    original_content: Optional[str] = Field(default="", description="Original text or bullet point before optimization")
    updated_content: Optional[str] = Field(default="", description="Updated text or bullet point after optimization")
    reason: Optional[str] = Field(default="", description="Why this change was made to match the JD")
    supporting_evidence: Optional[str] = Field(default="", description="Evidence from profile or reference resume supporting this change")

    @field_validator('original_content', 'updated_content', 'reason', 'supporting_evidence', 'section', 'change_type', mode='before')
    @classmethod
    def coerce_to_string(cls, v: Any) -> str:
        if v is None:
            return ""
        if isinstance(v, list):
            return "\n".join(str(item) for item in v if item is not None)
        if isinstance(v, dict):
            return " ".join(str(val) for val in v.values() if val is not None)
        return str(v)


class ResumeHeader(BaseModel):
    full_name: str = ""
    headline: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin_url: Optional[str] = ""
    github_url: Optional[str] = ""
    portfolio_url: Optional[str] = ""

    @field_validator('full_name', 'headline', 'email', 'phone', 'location', 'linkedin_url', 'github_url', 'portfolio_url', mode='before')
    @classmethod
    def coerce_str_fields(cls, v: Any) -> str:
        return "" if v is None else str(v).strip()


class ResumeSkills(BaseModel):
    languages: List[str] = Field(default_factory=list)
    frameworks: List[str] = Field(default_factory=list)
    databases: List[str] = Field(default_factory=list)
    cloud_and_devops: List[str] = Field(default_factory=list)
    developer_tools: List[str] = Field(default_factory=list)
    other: Optional[List[str]] = Field(default_factory=list)

    @field_validator('languages', 'frameworks', 'databases', 'cloud_and_devops', 'developer_tools', 'other', mode='before')
    @classmethod
    def coerce_skill_lists(cls, v: Any) -> List[str]:
        return _coerce_string_list(v)


class WorkExperienceItem(BaseModel):
    title: str = ""
    company: str = ""
    location: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    is_current: bool = False
    technologies: List[str] = Field(default_factory=list)
    bullet_points: List[str] = Field(default_factory=list)

    @field_validator('title', 'company', 'location', 'start_date', 'end_date', mode='before')
    @classmethod
    def coerce_strings(cls, v: Any) -> str:
        return "" if v is None else str(v).strip()

    @field_validator('technologies', 'bullet_points', mode='before')
    @classmethod
    def coerce_string_lists(cls, v: Any) -> List[str]:
        return _coerce_string_list(v)


class ProjectItem(BaseModel):
    title: str = ""
    role: Optional[str] = ""
    url: Optional[str] = ""
    github_url: Optional[str] = ""
    demo_url: Optional[str] = ""
    technologies: List[str] = Field(default_factory=list)
    description: Optional[str] = ""
    highlights: List[str] = Field(default_factory=list)

    @field_validator('title', 'role', 'url', 'github_url', 'demo_url', 'description', mode='before')
    @classmethod
    def coerce_strings(cls, v: Any) -> str:
        return "" if v is None else str(v).strip()

    @field_validator('technologies', 'highlights', mode='before')
    @classmethod
    def coerce_string_lists(cls, v: Any) -> List[str]:
        return _coerce_string_list(v)


class EducationItem(BaseModel):
    institution: str = ""
    degree: str = ""
    field_of_study: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    grade: Optional[str] = ""
    honors: Optional[str] = ""

    @field_validator('institution', 'degree', 'field_of_study', 'start_date', 'end_date', 'grade', 'honors', mode='before')
    @classmethod
    def coerce_strings(cls, v: Any) -> str:
        return "" if v is None else str(v).strip()


class CertificationItem(BaseModel):
    name: str = ""
    issuing_organization: Optional[str] = ""
    issue_date: Optional[str] = ""
    credential_id: Optional[str] = ""

    @field_validator('name', 'issuing_organization', 'issue_date', 'credential_id', mode='before')
    @classmethod
    def coerce_strings(cls, v: Any) -> str:
        return "" if v is None else str(v).strip()


class RequirementMappingItem(BaseModel):
    requirement_name: str = ""
    category: str = "General"
    classification: str = "MANDATORY"
    candidate_evidence: str = ""
    evidence_source: str = ""
    status: str = "VERIFIED"  # VERIFIED, TRANSFERABLE, USER_CONFIRMATION_REQUIRED, UNSUPPORTED, PROPOSED
    recommended_action: str = ""


class ProposedContentItem(BaseModel):
    target_section: str = "Work Experience"
    proposed_text: str = ""
    targeted_jd_requirement: str = ""
    reason: str = ""
    requires_user_confirmation: bool = True


class EvidenceGapDetail(BaseModel):
    requirement: str = ""
    reason_missing: str = "Evidence not found in candidate profile or reference resume."
    transferable_evidence: Optional[str] = ""
    suggested_user_input: Optional[str] = ""
    industry_pattern: Optional[str] = ""
    requires_confirmation: bool = True


class SchemaErrorItem(BaseModel):
    id: Optional[str] = ""
    field: Optional[str] = ""
    section: Optional[str] = "General"
    message: str = ""
    severity: Optional[str] = "warning"  # warning, info, error
    suggested_feedback: Optional[str] = ""


class StructuredResumeSchema(BaseModel):
    header: ResumeHeader = Field(default_factory=ResumeHeader)
    summary: str = ""
    skills: ResumeSkills = Field(default_factory=ResumeSkills)
    work_experience: List[WorkExperienceItem] = Field(default_factory=list)
    projects: List[ProjectItem] = Field(default_factory=list)
    education: List[EducationItem] = Field(default_factory=list)
    certifications: List[CertificationItem] = Field(default_factory=list)
    achievements_and_coding: List[str] = Field(
        default_factory=list, 
        description="Combined Achievements, Hackathons, and Competitive Coding Profiles"
    )
    changes_applied: List[ChangeDetail] = Field(default_factory=list)
    evidence_gaps: List[Union[EvidenceGapDetail, str]] = Field(
        default_factory=list, 
        description="JD requirements without verified supporting evidence"
    )
    requirement_mappings: Optional[List[RequirementMappingItem]] = Field(default_factory=list)
    proposed_content: Optional[List[ProposedContentItem]] = Field(default_factory=list)
    schema_errors: Optional[List[SchemaErrorItem]] = Field(
        default_factory=list,
        description="Recorded schema type coercions or pipeline integrity notices"
    )

    @field_validator('summary', mode='before')
    @classmethod
    def coerce_summary(cls, v: Any) -> str:
        if v is None:
            return ""
        if isinstance(v, (list, tuple)):
            return " ".join(str(x) for x in v if x)
        return str(v).strip()

    @field_validator('achievements_and_coding', mode='before')
    @classmethod
    def coerce_achievements(cls, v: Any) -> List[str]:
        return _coerce_string_list(v, field_name="achievements_and_coding")

    @field_validator('schema_errors', mode='before')
    @classmethod
    def coerce_schema_errors(cls, v: Any) -> List[Any]:
        if not v:
            return []
        if isinstance(v, list):
            return v
        return [v]


class JDAnalysisSchema(BaseModel):
    target_role: str = "Software Engineer"
    mandatory_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)
    programming_languages: List[str] = Field(default_factory=list)
    frameworks: List[str] = Field(default_factory=list)
    databases: List[str] = Field(default_factory=list)
    cloud_and_tools: List[str] = Field(default_factory=list)
    key_responsibilities: List[str] = Field(default_factory=list)
    important_ats_keywords: List[str] = Field(default_factory=list)

    @field_validator(
        'mandatory_skills', 
        'preferred_skills', 
        'programming_languages', 
        'frameworks', 
        'databases', 
        'cloud_and_tools', 
        'key_responsibilities', 
        'important_ats_keywords', 
        mode='before'
    )
    @classmethod
    def coerce_jd_lists(cls, v: Any) -> List[str]:
        return _coerce_string_list(v)

