"""
career.ai_engine
~~~~~~~~~~~~~~~~
TF-IDF + cosine-similarity career matching powered by ESCO data.

Call  ``get_engine()``  to lazily load the trained model artefacts.
The engine is a module-level singleton so it's loaded once per process.
"""

from __future__ import annotations

import os
import re
import threading
from dataclasses import dataclass, field

import numpy as np
from django.conf import settings
from joblib import load
from sklearn.metrics.pairwise import cosine_similarity


_lock = threading.Lock()
_engine: "CareerEngine | None" = None

MODEL_DIR = os.path.join(settings.BASE_DIR, "esco_data", "models")


@dataclass
class CareerEngine:
    vectorizer: object = None
    tfidf_matrix: object = None
    occ_pks: list[int] = field(default_factory=list)
    # Maps lower-cased name (preferred + alt) → canonical preferred_label
    skill_name_map: dict[str, str] = field(default_factory=dict)
    # Pre-compiled regex patterns for fast skill extraction
    _skill_patterns: list[tuple[re.Pattern, str]] = field(default_factory=list)

    def _build_patterns(self):
        """Pre-compile word-boundary regexes for skill names (longest first)."""
        # Sort longest-first so "machine learning" matches before "machine"
        entries = sorted(self.skill_name_map.items(), key=lambda x: -len(x[0]))
        patterns = []
        for name_lower, canonical in entries:
            if len(name_lower) < 2:
                continue
            try:
                pat = re.compile(r"(?<!\w)" + re.escape(name_lower) + r"(?!\w)")
                patterns.append((pat, canonical))
            except re.error:
                continue
        self._skill_patterns = patterns


def get_engine() -> CareerEngine:
    """Return the singleton engine, lazily loading model files."""
    global _engine
    if _engine is not None:
        return _engine
    with _lock:
        if _engine is not None:
            return _engine
        engine = CareerEngine()
        engine.vectorizer = load(os.path.join(MODEL_DIR, "tfidf_vectorizer.joblib"))
        engine.tfidf_matrix = load(os.path.join(MODEL_DIR, "tfidf_matrix.joblib"))
        engine.occ_pks = load(os.path.join(MODEL_DIR, "occ_pks.joblib"))
        engine.skill_name_map = load(os.path.join(MODEL_DIR, "skill_names.joblib"))
        engine._build_patterns()
        _engine = engine
        return engine


def is_model_ready() -> bool:
    """Check whether trained model files exist."""
    return all(
        os.path.isfile(os.path.join(MODEL_DIR, f))
        for f in ("tfidf_vectorizer.joblib", "tfidf_matrix.joblib",
                   "occ_pks.joblib", "skill_names.joblib")
    )


# ── Skill extraction ─────────────────────────────────────────────────────

def extract_skills_esco(text: str) -> list[str]:
    """
    Extract ESCO skill names found in *text* using word-boundary regex
    matching against the full skill-name index (~13 k skills).

    Returns a de-duplicated, alphabetically sorted list.
    """
    engine = get_engine()
    normalised = text.lower()
    found: set[str] = set()
    for pat, label in engine._skill_patterns:
        if pat.search(normalised):
            found.add(label)
    return sorted(found, key=str.lower)


# ── Career ranking ────────────────────────────────────────────────────────

def _rank_by_query(
    query_doc: str,
    user_skills: set[str],
    experience_years: int,
    prediction_type: str = "CV-Based",
    top_n: int = 5,
) -> list[dict]:
    """Core TF-IDF + ESCO skill-gap ranker for either CV-Based or Goal-Based queries."""
    from career.models import EscoOccupation, OccupationSkillRelation

    engine = get_engine()
    if not query_doc.strip():
        return []

    user_vec = engine.vectorizer.transform([query_doc])
    scores = cosine_similarity(user_vec, engine.tfidf_matrix).flatten()

    if experience_years >= 5:
        scores *= 1.05
    elif experience_years >= 2:
        scores *= 1.02

    top_indices = np.argsort(scores)[::-1][:top_n * 3]
    pk_to_idx = {engine.occ_pks[i]: i for i in top_indices}
    occ_qs = EscoOccupation.objects.filter(pk__in=pk_to_idx.keys(), is_active=True)
    occ_map = {o.pk: o for o in occ_qs}

    essential_rels = (
        OccupationSkillRelation.objects
        .filter(occupation_id__in=pk_to_idx.keys(), relation_type="essential")
        .values_list("occupation_id", "skill__preferred_label")
    )
    occ_essential: dict[int, list[str]] = {}
    for occ_pk, sk_label in essential_rels:
        occ_essential.setdefault(occ_pk, []).append(sk_label)

    user_skills_lower = {s.lower() for s in user_skills}
    max_score = max(float(scores.max()), 0.01)

    results = []
    for idx in top_indices:
        occ_pk = engine.occ_pks[idx]
        occ = occ_map.get(occ_pk)
        if occ is None:
            continue
        sim = float(scores[idx])
        essential = occ_essential.get(occ_pk, [])
        matched = [s for s in essential if s.lower() in user_skills_lower]
        missing = [s for s in essential if s.lower() not in user_skills_lower]
        coverage = round(100 * len(matched) / max(1, len(essential)))
        sim_pct = round(100 * sim / max_score)
        final = round(min(100, 0.60 * sim_pct + 0.40 * coverage))

        results.append({
            "occupation_pk": occ_pk,
            "occupation": occ,
            "prediction_type": prediction_type,
            "match_score": max(1, final),
            "matched_skills": matched[:20],
            "missing_skills": missing[:20],
            "skill_coverage": coverage,
            "gap_pct": max(0, 100 - coverage),
        })
        if len(results) >= top_n:
            break

    return results


def rank_occupations(
    user_skills: set[str],
    interests: str,
    field_of_study: str,
    career_goal: str,
    experience_years: int,
    top_n: int = 5,
) -> list[dict]:
    """Combined ranking (used by Career Assistant / general queries)."""
    user_doc = " ".join([
        " ".join(user_skills),
        " ".join(user_skills),
        interests or "",
        field_of_study or "",
        career_goal or "",
    ])
    return _rank_by_query(user_doc, user_skills, experience_years, "Combined", top_n=top_n)


def rank_cv_occupations(
    user_skills: set[str],
    field_of_study: str,
    education: str,
    experience_years: int,
    top_n: int = 4,
) -> list[dict]:
    """CV & Current Skills based career predictions."""
    cv_doc = " ".join([
        " ".join(user_skills),
        " ".join(user_skills),
        field_of_study or "",
        education or "",
    ])
    return _rank_by_query(cv_doc, user_skills, experience_years, "CV-Based", top_n=top_n)


def rank_goal_occupations(
    career_goal: str,
    interests: str,
    user_skills: set[str],
    experience_years: int,
    top_n: int = 4,
) -> list[dict]:
    """Goal & Interests based career predictions with CV skill-gap analysis."""
    goal_doc = " ".join([
        career_goal or "",
        career_goal or "",
        interests or "",
    ])
    return _rank_by_query(goal_doc, user_skills, experience_years, "Goal-Based", top_n=top_n)


# ── Readiness score ───────────────────────────────────────────────────────

def compute_readiness(user_skills: set[str], recommendations: list[dict]) -> int:
    """
    Compute an overall career-readiness score (0–100).
    70 % from top-match skill coverage + 30 % from breadth of skills.
    """
    if not recommendations:
        return 0
    top = recommendations[0]
    breadth = min(100, len(user_skills) * 5)  # max at 20 skills
    return min(100, round(0.70 * top["skill_coverage"] + 0.30 * breadth))
