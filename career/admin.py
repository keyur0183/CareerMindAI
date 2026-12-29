from django.contrib import admin

from .models import Assessment, Career, CareerSurveyRecord, EscoOccupation, EscoSkill, OccupationSkillRelation, UserProfile


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ("title", "domain", "demand", "is_active")
    list_filter = ("domain", "is_active", "demand")
    search_fields = ("title", "domain", "required_skills")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "field_of_study", "experience_years")
    search_fields = ("user__username", "user__email", "field_of_study")
    list_select_related = ("user",)


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at", "readiness_score", "resume_name")
    list_filter = ("created_at", "readiness_score")
    search_fields = ("user__username", "user__email", "career_goal")
    readonly_fields = ("created_at", "recommendations", "extracted_skills")
    list_select_related = ("user",)


@admin.register(EscoOccupation)
class EscoOccupationAdmin(admin.ModelAdmin):
    list_display = ("preferred_label", "isco_group", "code", "is_active")
    list_filter = ("is_active",)
    search_fields = ("preferred_label", "alt_labels", "code")
    list_per_page = 50


@admin.register(EscoSkill)
class EscoSkillAdmin(admin.ModelAdmin):
    list_display = ("preferred_label", "skill_type", "reuse_level")
    list_filter = ("skill_type", "reuse_level")
    search_fields = ("preferred_label", "alt_labels")
    list_per_page = 50


@admin.register(OccupationSkillRelation)
class OccupationSkillRelationAdmin(admin.ModelAdmin):
    list_display = ("occupation", "skill", "relation_type", "skill_type")
    list_filter = ("relation_type", "skill_type")
    search_fields = ("occupation__preferred_label", "skill__preferred_label")
    list_select_related = ("occupation", "skill")
    list_per_page = 50


@admin.register(CareerSurveyRecord)
class CareerSurveyRecordAdmin(admin.ModelAdmin):
    list_display = ("job_title_normalized", "career_category", "ug_course", "ug_specialization", "mapping_status")
    list_filter = ("career_category", "mapping_status")
    search_fields = ("job_title_normalized", "skills", "interests", "ug_specialization")
    list_per_page = 50
