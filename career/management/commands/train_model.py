"""
Management command: train_model
Builds a TF-IDF career-matching model from the ESCO data already in the
database and saves it to  esco_data/models/ .
"""

import os
import time

import numpy as np
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from joblib import dump
from sklearn.feature_extraction.text import TfidfVectorizer

from career.models import CareerSurveyRecord, EscoOccupation, OccupationSkillRelation


class Command(BaseCommand):
    help = "Train a TF-IDF career-matching model from ESCO data in the database."

    def handle(self, *args, **options):
        t0 = time.time()
        occupations = list(
            EscoOccupation.objects.filter(is_active=True)
            .values_list("pk", "preferred_label", "alt_labels", "description")
        )
        if not occupations:
            raise CommandError("No ESCO occupations in the database. Run load_esco_data first.")

        self.stdout.write(f"Building corpus for {len(occupations):,} occupations …")

        # Build a mapping  occupation_pk  →  set of skill labels
        occ_skill_labels: dict[int, list[str]] = {}
        for occ_pk, skill_label in (
            OccupationSkillRelation.objects
            .filter(relation_type="essential")
            .values_list("occupation_id", "skill__preferred_label")
        ):
            occ_skill_labels.setdefault(occ_pk, []).append(skill_label)

        # Also add optional skills (lower weight — appended once vs essential twice)
        for occ_pk, skill_label in (
            OccupationSkillRelation.objects
            .filter(relation_type="optional")
            .values_list("occupation_id", "skill__preferred_label")
        ):
            occ_skill_labels.setdefault(occ_pk, []).append(skill_label)

        # Enrich ESCO occupation documents with real-world survey data (CareerSurveyRecord)
        survey_by_title: dict[str, list[str]] = {}
        for title, spec, interests, skills, cat in CareerSurveyRecord.objects.values_list(
            "job_title_normalized", "ug_specialization", "interests", "skills", "career_category"
        ):
            key = (title or "").strip().lower()
            if not key:
                continue
            survey_by_title.setdefault(key, []).append(
                f"{cat or ''} {spec or ''} {interests or ''} {skills or ''}"
            )

        # Build document per occupation:
        #   preferred_label (×2) + alt_labels + description + essential_skills (×2) + survey_context
        occ_pks: list[int] = []
        documents: list[str] = []
        enriched_count = 0
        for pk, label, alt, desc in occupations:
            essential = [s for s in occ_skill_labels.get(pk, []) if s]
            extra_survey = " ".join(survey_by_title.get(label.lower(), []))
            if extra_survey:
                enriched_count += 1
            parts = [
                label, label,  # boost title
                (alt or "").replace("\n", " "),
                desc or "",
                " ".join(essential),
                " ".join(essential),  # double-weight essential skills
                extra_survey,
            ]
            documents.append(" ".join(parts))
            occ_pks.append(pk)
        if enriched_count:
            self.stdout.write(f"  Enriched {enriched_count} occupations with CareerMind survey context.")

        self.stdout.write("Fitting TF-IDF vectorizer …")
        vectorizer = TfidfVectorizer(
            max_features=25_000,
            ngram_range=(1, 2),
            sublinear_tf=True,
            stop_words="english",
            min_df=2,
            max_df=0.85,
            dtype=np.float32,
        )
        tfidf_matrix = vectorizer.fit_transform(documents)

        # Save artefacts
        model_dir = os.path.join(settings.BASE_DIR, "esco_data", "models")
        os.makedirs(model_dir, exist_ok=True)

        dump(vectorizer, os.path.join(model_dir, "tfidf_vectorizer.joblib"))
        dump(tfidf_matrix, os.path.join(model_dir, "tfidf_matrix.joblib"))
        dump(occ_pks, os.path.join(model_dir, "occ_pks.joblib"))

        # Build a comprehensive skill-name index for skill extraction.
        # Maps every name (preferred + alt) → canonical preferred_label.
        from career.models import EscoSkill as _Sk
        name_to_canonical: dict[str, str] = {}
        for pref, alts in _Sk.objects.values_list("preferred_label", "alt_labels"):
            pref = pref.strip()
            if pref:
                name_to_canonical[pref.lower()] = pref
            for alt in (alts or "").split("\n"):
                alt = alt.strip()
                if alt and len(alt) > 1:
                    name_to_canonical[alt.lower()] = pref
        dump(name_to_canonical, os.path.join(model_dir, "skill_names.joblib"))

        elapsed = time.time() - t0
        self.stdout.write(self.style.SUCCESS(
            f"\nModel saved to {model_dir}\n"
            f"  Vectorizer vocabulary : {len(vectorizer.vocabulary_):,} terms\n"
            f"  TF-IDF matrix         : {tfidf_matrix.shape[0]:,} × {tfidf_matrix.shape[1]:,}\n"
            f"  Occupation PKs        : {len(occ_pks):,}\n"
            f"  Skill name index      : {len(name_to_canonical):,} names → canonical labels\n"
            f"  Elapsed               : {elapsed:.1f}s"
        ))
