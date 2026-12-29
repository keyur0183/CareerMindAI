"""
career.services
~~~~~~~~~~~~~~~
Facade used by views.py.  When the trained TF-IDF model is available the
ESCO-powered AI engine is used; otherwise it falls back to the original
keyword-overlap heuristic so the site still works before ``train_model``
has been run.
"""

import re
from pathlib import Path
from zipfile import BadZipFile

from django.core.exceptions import ValidationError

from .models import Career

# ── Try to use the AI engine; fall back gracefully ────────────────────────

try:
    from .ai_engine import (
        compute_readiness,
        extract_skills_esco,
        is_model_ready,
        rank_cv_occupations,
        rank_goal_occupations,
        rank_occupations,
    )

    _AI_AVAILABLE = is_model_ready()
except Exception:
    _AI_AVAILABLE = False

# Legacy hardcoded skill set (kept as fallback)
_SKILL_TERMS = {
    "python", "java", "javascript", "typescript", "sql", "html", "css", "react",
    "django", "flask", "node.js", "machine learning", "deep learning", "data analysis",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "statistics",
    "excel", "power bi", "tableau", "aws", "azure", "gcp", "docker", "kubernetes",
    "linux", "cybersecurity", "networking", "penetration testing", "figma", "ui design",
    "ux research", "wireframing", "communication", "project management", "git",
    "api design", "rest api", "problem solving", "writing", "sales", "accounting",
}

_DISPLAY_NAMES = {
    "api design": "API design", "aws": "AWS", "css": "CSS", "gcp": "GCP",
    "html": "HTML", "javascript": "JavaScript", "node.js": "Node.js",
    "power bi": "Power BI", "python": "Python", "rest api": "REST API",
    "sql": "SQL", "ui design": "UI design", "ux research": "UX research",
}


# ── Resume parsing (unchanged) ───────────────────────────────────────────

def extract_resume_text(upload):
    extension = Path(upload.name).suffix.lower()
    upload.seek(0)
    try:
        if extension == ".txt":
            text = upload.read().decode("utf-8", errors="replace")
        elif extension == ".pdf":
            from pypdf import PdfReader
            from pypdf.errors import PdfReadError
            try:
                reader = PdfReader(upload)
                if reader.is_encrypted:
                    raise ValidationError("This PDF is password-protected. Upload an unlocked copy.")
                text = "\n".join(page.extract_text() or "" for page in reader.pages[:30])
            except (PdfReadError, OSError, ValueError) as error:
                raise ValidationError("We couldn't read this resume. Check that the file is valid and try again.") from error
        elif extension == ".docx":
            from docx import Document
            from docx.opc.exceptions import PackageNotFoundError
            try:
                document = Document(upload)
                text = "\n".join(paragraph.text for paragraph in document.paragraphs)
            except (BadZipFile, OSError, PackageNotFoundError, ValueError) as error:
                raise ValidationError("We couldn't read this resume. Check that the file is valid and try again.") from error
        else:
            raise ValidationError("Upload a PDF, DOCX, or TXT resume.")
    except (ImportError, OSError, ValueError, BadZipFile) as error:
        raise ValidationError("We couldn't read this resume. Check that the file is valid and try again.") from error
    finally:
        upload.seek(0)
    return text[:200_000]


# ── Skill extraction ─────────────────────────────────────────────────────

def extract_skills(text: str) -> list[str]:
    """
    Extract skills from *text*.  Uses the ESCO skill index (~13 k skills)
    when the model is ready, otherwise falls back to the 40-term legacy set.
    """
    if _AI_AVAILABLE:
        try:
            return extract_skills_esco(text)
        except Exception:
            pass

    # Fallback
    normalised = text.casefold()
    found = {
        _DISPLAY_NAMES.get(skill, skill.title())
        for skill in _SKILL_TERMS
        if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", normalised)
    }
    return sorted(found, key=str.casefold)


# ── Career ranking ────────────────────────────────────────────────────────

def _tokens(text):
    return {t for t in re.findall(r"[a-z0-9+#.]+", text.casefold()) if len(t) > 1}


def rank_careers(skills, interests, field_of_study, career_goal, experience_years):
    """
    Rank careers for the user.  When the AI model is ready, ranks against
    3 000+ ESCO occupations using TF-IDF cosine similarity.  Otherwise
    falls back to the original token-overlap scoring against the Career table.
    """
    if _AI_AVAILABLE:
        try:
            user_skills = {s.strip() for s in skills if s.strip()}
            results = rank_occupations(
                user_skills, interests, field_of_study, career_goal, experience_years,
                top_n=5,
            )
            # Map to the same dict shape the views expect
            return [
                {
                    "career": r["occupation"],           # EscoOccupation obj
                    "match_score": r["match_score"],
                    "matched_skills": r["matched_skills"],
                    "missing_skills": r["missing_skills"],
                    "skill_coverage": r["skill_coverage"],
                }
                for r in results
            ]
        except Exception:
            pass  # fall through to legacy

    # ── Legacy fallback (Career table, token overlap) ─────────────────────
    user_skills = {s.strip().casefold() for s in skills if s.strip()}
    interest_tokens = _tokens(f"{interests} {career_goal}")
    field_tokens = _tokens(field_of_study)
    scored = []
    for career in Career.objects.filter(is_active=True):
        required = career.skills_list
        matching = [s for s in required if s.casefold() in user_skills]
        skill_score = len(matching) / len(required) if required else 0
        keywords = _tokens(f"{career.domain} {career.interest_keywords}")
        interest_score = len(interest_tokens & keywords) / max(1, len(keywords))
        education_keywords = _tokens(career.education_keywords)
        education_score = (
            len(field_tokens & education_keywords) / max(1, len(education_keywords))
            if education_keywords and field_tokens else 0
        )
        experience_score = 1 if experience_years > 0 else 0.6
        match = round(100 * min(1, 0.55 * skill_score + 0.25 * interest_score + 0.1 * education_score + 0.1 * experience_score))
        missing = [s for s in required if s.casefold() not in user_skills]
        scored.append({
            "career": career,
            "match_score": match,
            "matched_skills": matching,
            "missing_skills": missing,
            "skill_coverage": round(100 * skill_score),
        })
    return sorted(scored, key=lambda i: (-i["match_score"], i["career"].title))[:5]


def rank_cv_careers(skills, field_of_study, education, experience_years):
    """CV & Current Skills based career recommendations."""
    if _AI_AVAILABLE:
        try:
            user_skills = {s.strip() for s in skills if s.strip()}
            results = rank_cv_occupations(user_skills, field_of_study, education, experience_years, top_n=4)
            return [
                {
                    "career": r["occupation"],
                    "prediction_type": "CV-Based",
                    "match_score": r["match_score"],
                    "matched_skills": r["matched_skills"],
                    "missing_skills": r["missing_skills"],
                    "skill_coverage": r["skill_coverage"],
                    "gap_pct": r["gap_pct"],
                }
                for r in results
            ]
        except Exception:
            pass
    recs = rank_careers(skills, "", field_of_study, "", experience_years)
    for r in recs:
        r["prediction_type"] = "CV-Based"
        r["gap_pct"] = max(0, 100 - r.get("skill_coverage", 0))
    return recs


def rank_goal_careers(career_goal, interests, skills, experience_years):
    """Goal & Interests based career recommendations with CV skill-gap analysis."""
    if _AI_AVAILABLE:
        try:
            user_skills = {s.strip() for s in skills if s.strip()}
            results = rank_goal_occupations(career_goal, interests, user_skills, experience_years, top_n=4)
            return [
                {
                    "career": r["occupation"],
                    "prediction_type": "Goal-Based",
                    "match_score": r["match_score"],
                    "matched_skills": r["matched_skills"],
                    "missing_skills": r["missing_skills"],
                    "skill_coverage": r["skill_coverage"],
                    "gap_pct": r["gap_pct"],
                }
                for r in results
            ]
        except Exception:
            pass
    recs = rank_careers(skills, interests, "", career_goal, experience_years)
    for r in recs:
        r["prediction_type"] = "Goal-Based"
        r["gap_pct"] = max(0, 100 - r.get("skill_coverage", 0))
    return recs


def build_three_tier_roadmap(title: str, matched_skills: list[str], missing_skills: list[str]) -> list[dict]:
    """Generate a 3-tier personalized learning roadmap (Beginner, Intermediate, Advanced)."""
    b_skills = ", ".join(matched_skills[:4] or missing_skills[:3]) or "core fundamentals"
    i_skills = ", ".join(missing_skills[:4]) or "applied role workflows"
    a_skills = ", ".join(missing_skills[4:8] or missing_skills[:3]) or "system design & deployment"
    return [
        {
            "tier": "01",
            "level": "Beginner Level (Foundations & Prerequisites)",
            "subtitle": "Core syntax, foundational concepts, and essential workflows.",
            "badge": "Completed / Foundation" if matched_skills else "Start Here (~3 Weeks)",
            "focus": f"Anchor your base for {title} using: {b_skills}.",
        },
        {
            "tier": "02",
            "level": "Intermediate Level (Core Role Competencies)",
            "subtitle": "Bridge primary skill gaps with hands-on projects.",
            "badge": "Target Focus (~5 Weeks)",
            "focus": f"Learn and build 1-2 portfolio projects with: {i_skills}.",
        },
        {
            "tier": "03",
            "level": "Advanced Level (Production & Specialization)",
            "subtitle": "Real-world architecture, testing, and interview mastery.",
            "badge": "Career Ready (~4 Weeks)",
            "focus": f"Master advanced competencies ({a_skills}) and complete mock STAR interviews.",
        },
    ]


# ── Readiness score ───────────────────────────────────────────────────────

def readiness_score(skills, recommendations):
    if _AI_AVAILABLE:
        try:
            return compute_readiness(set(skills), recommendations)
        except Exception:
            pass
    if not recommendations:
        return 0
    top = recommendations[0]
    return min(100, round(0.7 * top["skill_coverage"] + 0.3 * min(100, len(skills) * 10)))


# ── Recommendation serialization ─────────────────────────────────────────

def serialize_recommendations(recommendations):
    """
    Turn the list of career-match dicts into a JSON-safe list for storage.
    Works with both Career objects (legacy) and EscoOccupation objects (AI).
    """
    results = []
    for item in recommendations:
        career = item["career"]
        is_esco = hasattr(career, "concept_uri")
        title = getattr(career, "preferred_label", None) or getattr(career, "title", "")
        matched = item["matched_skills"]
        missing = item["missing_skills"]
        coverage = item.get("skill_coverage", 0)
        roadmap = getattr(career, "roadmap", []) or build_three_tier_roadmap(title, matched, missing)
        results.append({
            "career_id": career.pk,
            "slug": getattr(career, "slug", ""),
            "title": title,
            "domain": getattr(career, "domain", getattr(career, "isco_group", "")),
            "summary": getattr(career, "description", None) or getattr(career, "summary", ""),
            "prediction_type": item.get("prediction_type", "CV-Based"),
            "match_score": item["match_score"],
            "skill_coverage": coverage,
            "gap_pct": item.get("gap_pct", max(0, 100 - coverage)),
            "matched_skills": matched,
            "missing_skills": missing,
            "salary_range": getattr(career, "salary_range", ""),
            "demand": getattr(career, "demand", ""),
            "roadmap": roadmap,
            "tiered_roadmap": build_three_tier_roadmap(title, matched, missing),
            "learning_links": getattr(career, "learning_links", []),
            "is_esco": is_esco,
        })
    return results


# ── Chat assistant ────────────────────────────────────────────────────────

def _keyword_assistant_reply(message, profile):
    """Keyword + ESCO fallback Career Assistant when Gemini API is unavailable."""
    text = message.casefold().strip()
    latest = profile.user.career_assessments.first()
    top_recs = (latest.recommendations or []) if latest else []
    top_role = top_recs[0] if top_recs else None
    user_skills = [s.strip() for s in (profile.skills or "").split(",") if s.strip()]

    # 1. Best career / role / match / fit
    if any(w in text for w in ("career", "role", "job", "recommend", "fit", "match", "best", "suitable")):
        if top_recs:
            lines = [
                f"Based on your latest assessment (Readiness: {latest.readiness_score}%), your top ESCO career matches are:"
            ]
            for idx, rec in enumerate(top_recs[:3], 1):
                matched_preview = ", ".join(rec.get("matched_skills", [])[:4]) or "profile & interest alignment"
                lines.append(
                    f"{idx}. {rec['title']} ({rec['match_score']}% match) — Key match: {matched_preview}"
                )
            lines.append("Run a new assessment anytime with updated skills or a new resume to compare different roles.")
            return "\n".join(lines)
        if user_skills or profile.interests or profile.career_goal:
            live = rank_careers(
                set(user_skills),
                profile.interests,
                profile.field_of_study,
                profile.career_goal,
                profile.experience_years,
            )
            if live:
                names = ", ".join(
                    f"{getattr(r['career'], 'preferred_label', None) or getattr(r['career'], 'title', '')} ({r['match_score']}%)"
                    for r in live[:3]
                )
                return f"From your saved profile, your closest matches are: {names}. Click 'Analyze My Profile' on the left to save a full skill-gap report."
        return (
            "You haven't run an assessment yet. Fill in your skills, interests, or upload a resume on the left "
            "and click 'Analyze My Profile' — I'll match you against 3,000+ ESCO occupations!"
        )

    # 2. Resume / CV / ATS
    if any(w in text for w in ("resume", "cv", "ats", "upload")):
        target = top_role["title"] if top_role else (profile.career_goal or "your target role")
        if latest and latest.resume_name:
            detected = len(latest.extracted_skills or [])
            return (
                f"Your latest assessment used '{latest.resume_name}' and detected {detected} ESCO skills. "
                f"To optimize it for {target}, place your top matching skills near the summary, quantify project results, "
                "and upload a new PDF/DOCX/TXT anytime using 'Start Fresh' to re-scan."
            )
        return (
            f"For a stronger resume targeting {target}, tailor your summary and skills section to match ESCO role requirements "
            "and describe projects with measurable outcomes. Upload a PDF, DOCX, or TXT resume in the form on the left to auto-detect your skills."
        )

    # 3. Interview prep
    if any(w in text for w in ("interview", "question", "mock", "prepare")):
        target = top_role["title"] if top_role else (profile.career_goal or "your target role")
        focus_skills = ", ".join((top_role.get("matched_skills") or [])[:3]) if top_role else ", ".join(user_skills[:3])
        skill_note = f" focusing on {focus_skills}" if focus_skills else ""
        return (
            f"For {target} interviews, prepare 2-3 project stories using Situation, Task, Action, Result{skill_note}. "
            "Review the missing skills in your assessment so you can explain how you are actively upskilling."
        )

    # 4. Missing skills / skill gap / roadmap / learning
    if any(w in text for w in ("gap", "missing", "roadmap", "learn", "learning", "improve", "skill", "next")):
        if top_role:
            gaps = top_role.get("missing_skills", [])[:6]
            if gaps:
                return (
                    f"For your #1 match ({top_role['title']} — {top_role['match_score']}% match), "
                    f"focus on these priority ESCO skills next:\n• " + "\n• ".join(gaps) +
                    "\n\nPick 1-2 foundational skills, build a small project using them, and re-run your assessment to see your Readiness Score rise."
                )
            return f"You already cover the key listed skills for {top_role['title']}! Focus on portfolio projects and interview practice."
        return (
            "Run an assessment on the left first so I can compare your skills against 126,000+ ESCO occupation-skill relations "
            "and give you an exact skill-gap roadmap."
        )

    # 5. Readiness / score / stats
    if any(w in text for w in ("score", "readiness", "profile", "status", "summary")):
        total = profile.user.career_assessments.count()
        if latest:
            return (
                f"You have completed {total} assessment(s). Your latest Readiness Score is {latest.readiness_score}% "
                f"with {len(user_skills)} skills in your profile, and your top match is {top_role['title'] if top_role else 'N/A'}."
            )
        return f"You currently have {len(user_skills)} skills saved in your profile and {total} assessments. Run an assessment to get your Readiness Score."

    # 6. Smart ESCO query fallback — treat message as a career/skill query
    if _AI_AVAILABLE and len(text.split()) >= 2:
        try:
            matches = rank_occupations(
                set(user_skills),
                message,
                profile.field_of_study,
                message,
                profile.experience_years,
                top_n=2,
            )
            if matches:
                best = matches[0]
                occ = best["occupation"]
                missing = ", ".join(best["missing_skills"][:4]) or "None listed"
                return (
                    f"Closest ESCO role to your question: {occ.preferred_label} ({best['match_score']}% match).\n"
                    f"Key skills to strengthen for this role: {missing}.\n"
                    "You can also ask me about 'best role for me', 'my skill gaps', 'resume tips', or 'interview prep'."
                )
        except Exception:
            pass

    return (
        "I can help with your career matches, skill gaps, resume tips, and interview prep using your ESCO assessment data. "
        "Try asking: 'Which career role fits my skills best?' or 'What skills should I learn next?'"
    )


def _build_assistant_context(profile) -> str:
    """Build a concise user & ESCO assessment context string for Gemini."""
    user = profile.user
    name = (user.first_name or user.get_username()).strip()
    latest = user.career_assessments.first()
    user_skills = [s.strip() for s in (profile.skills or "").split(",") if s.strip()]

    lines = [
        f"Student/User Name: {name}",
        f"Education: {profile.education or 'Not specified'} | Field: {profile.field_of_study or 'Not specified'}",
        f"Career Goal: {profile.career_goal or 'Not specified'} | Interests: {profile.interests or 'Not specified'}",
        f"Experience Years: {profile.experience_years}",
        f"Current Skills ({len(user_skills)}): {', '.join(user_skills[:25]) or 'None listed'}",
    ]
    if latest:
        lines.append(f"Latest Assessment Readiness Score: {latest.readiness_score}%")
        if latest.resume_name:
            lines.append(f"Uploaded Resume: {latest.resume_name} ({len(latest.extracted_skills or [])} ESCO skills detected)")
        cv_recs = latest.recommendations or []
        if cv_recs:
            cv_summary = "; ".join(
                f"{r['title']} ({r['match_score']}% match, missing: {', '.join(r.get('missing_skills', [])[:4]) or 'none'})"
                for r in cv_recs[:3]
            )
            lines.append(f"Top CV-Based ESCO Matches: {cv_summary}")
        goal_recs = latest.goal_recommendations or []
        if goal_recs:
            goal_summary = "; ".join(
                f"{r['title']} ({r['match_score']}% match, missing: {', '.join(r.get('missing_skills', [])[:4]) or 'none'})"
                for r in goal_recs[:3]
            )
            lines.append(f"Top Goal-Based ESCO Matches: {goal_summary}")
    else:
        lines.append("Assessment Status: User has not run an assessment yet.")
    return "\n".join(lines)


def assistant_reply(message, profile, chat_history=None):
    """
    Friendly, versatile Career Assistant powered by Google Gemini API.
    Can answer ANY question the user asks with instant, intelligent AI responses.
    """
    from django.conf import settings

    api_key = getattr(settings, "GEMINI_API_KEY", "").strip()
    model_name = getattr(settings, "GEMINI_MODEL", "gemini-3.1-flash-lite").strip()

    if api_key:
        try:
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)
            user_ctx = _build_assistant_context(profile)

            history_lines = []
            for item in (chat_history or [])[-8:]:
                who = "User" if item.get("sender") == "you" else "Assistant"
                text = (item.get("text") or "").strip()
                if text:
                    history_lines.append(f"{who}: {text[:400]}")
            history_block = "\n".join(history_lines)

            system_instruction = (
                "You are CareerMind AI, an intelligent, warm, and highly capable AI career mentor and guidance counselor. "
                "You can answer ANY question the user asks: including career recommendations, skill gap analysis, "
                "10th/12th stream selection (Science, Commerce, Arts), engineering/college roadmaps, degree options, "
                "programming languages (Python, Java, Web, AI), resume tips, interview prep, or general guidance. "
                "Always be direct, helpful, friendly, and practical. "
                "Keep your answers well-structured (bullet points or short paragraphs, around 4 to 8 lines). "
                "If the user asks in Gujarati or Gujarati-English (Hinglish), reply in a natural, friendly matching Gujarati/Hinglish tone. "
                "If the user asks in English, reply in clear, professional English.\n\n"
                f"CANDIDATE PROFILE & ESCO ASSESSMENT CONTEXT:\n{user_ctx}"
            )
            prompt = (
                f"Conversation history:\n{history_block}\n\nUser: {message}"
                if history_block
                else message
            )
            # Try fast verified models in order
            candidate_models = list(dict.fromkeys([
                model_name,
                "gemini-3.1-flash-lite",
                "gemini-3.5-flash-lite",
                "gemini-3.5-flash",
                "gemini-3.7-flash",
            ]))
            for candidate in candidate_models:
                try:
                    response = client.models.generate_content(
                        model=candidate,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.7,
                            max_output_tokens=600,
                        ),
                    )
                    text = (getattr(response, "text", None) or "").strip()
                    if text:
                        return text
                except Exception:
                    continue
        except Exception:
            pass

    return _keyword_assistant_reply(message, profile)
