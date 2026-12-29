"""
Management command: load_esco_data
Reads the ESCO v1.2.1 CSVs and populates EscoOccupation, EscoSkill,
and OccupationSkillRelation.
"""

import csv
import os
import time

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from career.models import CareerSurveyRecord, EscoOccupation, EscoSkill, OccupationSkillRelation


class Command(BaseCommand):
    help = "Load ESCO v1.2.1 dataset into the database."

    def add_arguments(self, parser):
        parser.add_argument(
            "--esco-dir",
            default=os.path.join(settings.BASE_DIR, "ESCO dataset"),
            help="Path to the ESCO dataset folder.",
        )
        parser.add_argument(
            "--batch-size",
            type=int,
            default=2000,
            help="Bulk-create batch size.",
        )

    def handle(self, *args, **options):
        esco_dir = options["esco_dir"]
        batch = options["batch_size"]
        t0 = time.time()

        # ── 1. Occupations ────────────────────────────────────────────────
        self.stdout.write("Loading occupations …")
        occ_path = os.path.join(esco_dir, "occupations_en.csv")
        occ_objs = []
        seen_occ = set()
        seen_slugs = set()
        with open(occ_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                uri = row["conceptUri"].strip()
                if uri in seen_occ:
                    continue
                seen_occ.add(uri)
                label = row["preferredLabel"].strip()
                base_slug = slugify(label)[:290] or "occupation"
                slug = base_slug
                idx = 2
                while slug in seen_slugs:
                    slug = f"{base_slug}-{idx}"
                    idx += 1
                seen_slugs.add(slug)
                occ_objs.append(EscoOccupation(
                    concept_uri=uri,
                    isco_group=row.get("iscoGroup", "").strip(),
                    code=row.get("code", "").strip(),
                    preferred_label=label,
                    slug=slug,
                    alt_labels=(row.get("altLabels") or "").strip(),
                    description=(row.get("description") or "").strip(),
                ))
        EscoOccupation.objects.all().delete()
        EscoOccupation.objects.bulk_create(occ_objs, batch_size=batch, ignore_conflicts=True)
        self.stdout.write(self.style.SUCCESS(f"  → {len(occ_objs):,} occupations loaded."))

        # Build URI → PK lookup
        occ_map = dict(EscoOccupation.objects.values_list("concept_uri", "pk"))

        # ── 2. Skills ─────────────────────────────────────────────────────
        self.stdout.write("Loading skills …")
        sk_path = os.path.join(esco_dir, "skills_en.csv")
        sk_objs = []
        seen_sk = set()
        with open(sk_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                uri = row["conceptUri"].strip()
                if uri in seen_sk:
                    continue
                seen_sk.add(uri)
                sk_objs.append(EscoSkill(
                    concept_uri=uri,
                    skill_type=(row.get("skillType") or "").strip(),
                    reuse_level=(row.get("reuseLevel") or "").strip(),
                    preferred_label=row["preferredLabel"].strip(),
                    alt_labels=(row.get("altLabels") or "").strip(),
                    description=(row.get("description") or "").strip(),
                ))
        EscoSkill.objects.all().delete()
        EscoSkill.objects.bulk_create(sk_objs, batch_size=batch, ignore_conflicts=True)
        self.stdout.write(self.style.SUCCESS(f"  → {len(sk_objs):,} skills loaded."))

        sk_map = dict(EscoSkill.objects.values_list("concept_uri", "pk"))

        # ── 3. Occupation-Skill Relations ─────────────────────────────────
        self.stdout.write("Loading occupation–skill relations …")
        rel_path = os.path.join(esco_dir, "occupationSkillRelations_en.csv")
        rel_objs = []
        skipped = 0
        with open(rel_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                occ_pk = occ_map.get(row["occupationUri"].strip())
                sk_pk = sk_map.get(row["skillUri"].strip())
                if occ_pk is None or sk_pk is None:
                    skipped += 1
                    continue
                rel_objs.append(OccupationSkillRelation(
                    occupation_id=occ_pk,
                    skill_id=sk_pk,
                    relation_type=row["relationType"].strip(),
                    skill_type=(row.get("skillType") or "").strip(),
                ))
        OccupationSkillRelation.objects.all().delete()
        OccupationSkillRelation.objects.bulk_create(rel_objs, batch_size=batch, ignore_conflicts=True)
        self.stdout.write(self.style.SUCCESS(
            f"  → {len(rel_objs):,} relations loaded ({skipped} skipped – missing FK)."
        ))

        # ── 4. CareerMind Cleaned Survey Records ─────────────────────────
        survey_path = os.path.join(esco_dir, "dataset", "career_mind_cleaned.csv")
        if os.path.isfile(survey_path):
            self.stdout.write("Loading CareerMind survey records …")
            survey_objs = []
            with open(survey_path, encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    status = (row.get("Mapping_Status") or "").strip()
                    title = (row.get("Job_Title_Normalized") or "").strip()
                    if not title or status.startswith("Excluded"):
                        continue
                    survey_objs.append(CareerSurveyRecord(
                        ug_course=(row.get("UG_Course") or "").strip()[:120],
                        ug_specialization=(row.get("UG_Specialization") or "").strip()[:180],
                        interests=(row.get("Interests") or "").strip(),
                        skills=(row.get("Skills") or "").strip(),
                        certificate_course=(row.get("Certificate_Course") or "").strip()[:250],
                        job_title_normalized=title[:180],
                        career_category=(row.get("Career_Category") or "").strip()[:120],
                        mapping_status=status[:80],
                    ))
            CareerSurveyRecord.objects.all().delete()
            CareerSurveyRecord.objects.bulk_create(survey_objs, batch_size=batch)
            self.stdout.write(self.style.SUCCESS(
                f"  → {len(survey_objs):,} CareerMind survey records loaded."
            ))

        elapsed = time.time() - t0
        self.stdout.write(self.style.SUCCESS(f"\nDone in {elapsed:.1f}s."))
