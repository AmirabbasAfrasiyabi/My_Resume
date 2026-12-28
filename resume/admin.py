from django.contrib import admin
from django.db import models
from django_summernote.widgets import SummernoteWidget
from .models import (
    AboutProfile,
    ContactProfile,
    EducationRecord,
    HeroProfile,
    ResumeTrackProfile,
    SectionTitles,
    Skill,
    SkillCategory,
    WorkExperience,
    AboutFact,
)


class BilingualResumeAdmin(admin.ModelAdmin):
    list_filter = ("resume_type", "is_active")
    list_editable = ("is_active",)
    formfield_overrides = {models.TextField: {"widget": SummernoteWidget()}}


@admin.register(ResumeTrackProfile)
class ResumeTrackProfileAdmin(admin.ModelAdmin):
    list_display = ("slug", "name_en", "name_fa")
    search_fields = ("slug", "name_en", "name_fa")


@admin.register(HeroProfile)
class HeroProfileAdmin(BilingualResumeAdmin):
    list_display = ("resume_type", "first_name_en", "last_name_en", "is_active")
    fieldsets = (
        ("Resume track", {
            "fields": ("resume_type", "is_active"),
            "description": "Job title is taken from the track name (Software / Mechanical), not edited here.",
        }),
        ("Name (English)", {"fields": ("first_name_en", "last_name_en")}),
        ("Name (Persian)", {"fields": ("first_name_fa", "last_name_fa")}),
        ("Tagline (English)", {"fields": ("tagline_en",)}),
        ("Tagline (Persian)", {"fields": ("tagline_fa",)}),
    )


@admin.register(AboutProfile)
class AboutProfileAdmin(BilingualResumeAdmin):
    list_display = ("resume_type", "email", "is_active")
    fieldsets = (
        ("Resume", {"fields": ("resume_type", "is_active")}),
        ("About section (English)", {
            "fields": ("intro_en", "description_en", "highlights_en"),
            "description": "Below the resume switcher only. Separate highlight phrases with commas.",
        }),
        ("About section (Persian)", {
            "fields": ("intro_fa", "description_fa", "highlights_fa"),
            "description": "Below the resume switcher only. Separate highlight phrases with commas.",
        }),
        ("Contact details", {"fields": ("phone_number", "email")}),
    )


@admin.register(WorkExperience)
class WorkExperienceAdmin(BilingualResumeAdmin):
    list_display = ("title_en", "company_name_en", "resume_type", "start_date", "end_date", "is_current", "is_active")
    list_editable = ("is_active",)
    ordering = ("resume_type", "sort_order", "-start_date")
    fieldsets = (
        ("Resume and order", {"fields": ("resume_type", "sort_order", "is_active")}),
        ("Position", {"fields": ("title_en", "title_fa", "company_name_en", "company_name_fa")}),
        ("Dates", {"fields": ("start_date", "end_date", "period_label_en", "period_label_fa", "is_current")}),
        ("Description", {"fields": ("description_en", "description_fa")}),
    )


@admin.register(EducationRecord)
class EducationRecordAdmin(BilingualResumeAdmin):
    list_display = ("title_en", "institution_en", "resume_type", "start_date", "end_date", "is_current", "is_active")
    list_editable = ("is_active",)
    ordering = ("resume_type", "sort_order", "-start_date")
    fieldsets = (
        ("Resume and order", {"fields": ("resume_type", "sort_order", "is_active")}),
        ("Education", {"fields": ("title_en", "title_fa", "institution_en", "institution_fa")}),
        ("Dates", {"fields": ("start_date", "end_date", "period_label_en", "period_label_fa", "is_current")}),
        ("Description", {"fields": ("description_en", "description_fa")}),
    )


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ("name_en", "name_fa", "icon", "sort_order", "is_active")


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("name_en", "resume_type", "sort_order", "is_active")
    list_filter = ("resume_type", "is_active")
    list_editable = ("sort_order", "is_active")
    search_fields = ("name_en", "name_fa", "skills__name_en", "skills__name_fa")
    inlines = (SkillInline,)
    fieldsets = (
        ("Category", {"fields": ("resume_type", "name_en", "name_fa", "icon")}),
        ("Display", {"fields": ("sort_order", "is_active")}),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name_en", "category", "sort_order", "is_active")
    list_filter = ("category__resume_type", "category", "is_active")
    list_editable = ("sort_order", "is_active")
    search_fields = ("name_en", "name_fa", "category__name_en", "category__name_fa")


@admin.register(ContactProfile)
class ContactProfileAdmin(BilingualResumeAdmin):
    list_display = ("resume_type", "github_url", "linkedin_url", "is_active")
    fieldsets = (
        ("Resume", {"fields": ("resume_type", "is_active")}),
        ("Social links", {"fields": ("github_url", "linkedin_url")}),
    )


@admin.register(SectionTitles)
class SectionTitlesAdmin(admin.ModelAdmin):
    list_display = ("resume_type",)
    fieldsets = (
        ("Resume", {"fields": ("resume_type",)}),
        ("English headings", {"fields": ("about_en", "experiences_en", "education_en", "skills_en", "contact_en")}),
        ("Persian headings", {"fields": ("about_fa", "experiences_fa", "education_fa", "skills_fa", "contact_fa")}),
        ("English texts", {"fields": ("contact_button_en", "back_to_top_en", "current_work_en", "current_study_en", "github_label_en", "linkedin_label_en", "email_label_en", "phone_label_en")}),
        ("Persian texts", {"fields": ("contact_button_fa", "back_to_top_fa", "current_work_fa", "current_study_fa", "github_label_fa", "linkedin_label_fa", "email_label_fa", "phone_label_fa")}),
    )

@admin.register(AboutFact)
class AboutFactAdmin(admin.ModelAdmin):
    list_display = ("label_en", "value_en", "resume_type", "sort_order", "is_active")
    list_filter = ("resume_type", "is_active")
    list_editable = ("sort_order", "is_active")