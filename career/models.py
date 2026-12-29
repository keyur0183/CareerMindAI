import uuid

from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify


# ---------------------------------------------------------------------------
# ESCO catalogue tables
# ---------------------------------------------------------------------------

class EscoOccupation(models.Model):
    """An occupation from the ESCO v1.2.1 taxonomy."""
    concept_uri = models.URLField(max_length=300, unique=True)
    isco_group = models.CharField(max_length=20, blank=True, db_index=True)
    code = models.CharField(max_length=30, blank=True, db_index=True)
    preferred_label = models.CharField(max_length=300)
    slug = models.SlugField(max_length=320, unique=True, null=True, blank=True, db_index=True)
    alt_labels = models.TextField(blank=True, help_text="Newline-separated alternative names.")
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["preferred_label"]
        verbose_name = "ESCO Occupation"

    def __str__(self):
        return self.preferred_label

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.preferred_label)[:290] or "occupation"
            candidate = base
            idx = 2
            while EscoOccupation.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base}-{idx}"
                idx += 1
            self.slug = candidate
        super().save(*args, **kwargs)


class EscoSkill(models.Model):
    """A skill or knowledge item from the ESCO v1.2.1 taxonomy."""

    class SkillType(models.TextChoices):
        SKILL = "skill/competence", "Skill / Competence"
        KNOWLEDGE = "knowledge", "Knowledge"

    class ReuseLevel(models.TextChoices):
        TRANSVERSAL = "transversal", "Transversal"
        CROSS_SECTOR = "cross-sector", "Cross-sector"
        SECTOR_SPECIFIC = "sector-specific", "Sector-specific"
        OCCUPATION_SPECIFIC = "occupation-specific", "Occupation-specific"

    concept_uri = models.URLField(max_length=300, unique=True)
    skill_type = models.CharField(max_length=30, choices=SkillType, blank=True)
    reuse_level = models.CharField(max_length=30, choices=ReuseLevel, blank=True)
    preferred_label = models.CharField(max_length=300)
    alt_labels = models.TextField(blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["preferred_label"]
        verbose_name = "ESCO Skill"

    def __str__(self):
        return self.preferred_label


class OccupationSkillRelation(models.Model):
    """Links an ESCO occupation to a required or optional skill."""

    class RelationType(models.TextChoices):
        ESSENTIAL = "essential", "Essential"
        OPTIONAL = "optional", "Optional"

    occupation = models.ForeignKey(
        EscoOccupation,
        on_delete=models.CASCADE,
        related_name="skill_relations",
    )
    skill = models.ForeignKey(
        EscoSkill,
        on_delete=models.CASCADE,
        related_name="occupation_relations",
    )
    relation_type = models.CharField(max_length=12, choices=RelationType)
    skill_type = models.CharField(max_length=30, blank=True)

    class Meta:
        unique_together = ("occupation", "skill", "relation_type")
        verbose_name = "Occupation ↔ Skill Relation"

    def __str__(self):
        return f"{self.occupation} — {self.relation_type} — {self.skill}"


# ---------------------------------------------------------------------------
# User-facing models (unchanged public API, kept backward-compatible)
# ---------------------------------------------------------------------------

class Career(models.Model):
    """A curated career card shown on the site (seed data or admin-created)."""
    title = models.CharField(max_length=140, unique=True)
    slug = models.SlugField(max_length=160, unique=True)
    domain = models.CharField(max_length=100)
    summary = models.TextField()
    required_skills = models.TextField(help_text="Comma-separated skill names.")
    interest_keywords = models.CharField(max_length=500, blank=True)
    education_keywords = models.CharField(max_length=300, blank=True)
    experience_level = models.CharField(max_length=100, default="Entry level")
    salary_range = models.CharField(max_length=100, blank=True)
    demand = models.CharField(max_length=100, default="Growing")
    roadmap = models.JSONField(default=list, blank=True)
    learning_links = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title

    @property
    def skills_list(self):
        return [skill.strip() for skill in self.required_skills.split(",") if skill.strip()]


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="career_profile"
    )
    education = models.CharField(max_length=180, blank=True)
    field_of_study = models.CharField(max_length=180, blank=True)
    interests = models.TextField(blank=True, help_text="Separate interests with commas.")
    skills = models.TextField(blank=True, help_text="Separate skills with commas.")
    experience_years = models.PositiveSmallIntegerField(default=0)
    bio = models.TextField(blank=True)
    career_goal = models.CharField(max_length=180, blank=True)
    resume = models.FileField(
        upload_to="private_resumes/",
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf", "docx", "txt"])],
    )

    def __str__(self):
        return f"Career profile for {self.user.get_username()}"


class Assessment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="career_assessments"
    )
    slug = models.SlugField(max_length=80, unique=True, null=True, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    education = models.CharField(max_length=180, blank=True)
    field_of_study = models.CharField(max_length=180, blank=True)
    interests = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    experience_years = models.PositiveSmallIntegerField(default=0)
    career_goal = models.CharField(max_length=180, blank=True)
    resume_name = models.CharField(max_length=255, blank=True)
    extracted_skills = models.JSONField(default=list, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    goal_recommendations = models.JSONField(default=list, blank=True)
    readiness_score = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.get_username()} assessment ({self.created_at:%Y-%m-%d})"

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.career_goal)[:40] if self.career_goal else "assessment"
            base = base or "assessment"
            self.slug = f"{base}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)


class CareerSurveyRecord(models.Model):
    """Mapped graduate career survey record from career_mind_cleaned.csv."""
    ug_course = models.CharField(max_length=120, blank=True)
    ug_specialization = models.CharField(max_length=180, blank=True)
    interests = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    certificate_course = models.CharField(max_length=250, blank=True)
    job_title_normalized = models.CharField(max_length=180, db_index=True)
    career_category = models.CharField(max_length=120, blank=True, db_index=True)
    mapping_status = models.CharField(max_length=80, blank=True)

    class Meta:
        ordering = ["career_category", "job_title_normalized"]
        verbose_name = "Career Survey Record"

    def __str__(self):
        return f"{self.job_title_normalized} ({self.career_category or 'General'})"
