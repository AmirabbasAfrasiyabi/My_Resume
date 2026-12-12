from django import forms
from django.contrib import admin
from django_summernote.widgets import SummernoteWidget
from .models import AboutContent, AboutSectionContent, ContactSectionContent, CourseSectionContent, EducationSectionContent, ExperienceSectionContent, SkillSectionContent


def content_form(model, fields, labels):
    meta = type("Meta", (), {
        "model": model,
        "fields": fields,
        "labels": labels,
        "widgets": {
            field: SummernoteWidget()
            for field in ("body_en", "body_fa")
            if field in fields
        },
    })
    return type(f"{model.__name__}Form", (forms.ModelForm,), {"Meta": meta})


class SectionContentAdmin(admin.ModelAdmin):
    section_key = ""
    content_fields = ()
    content_labels = {}
    list_display = ("track", "admin_title", "organization_en", "period_en", "sort_order", "is_active")
    list_display_links = ("admin_title",)
    list_editable = ("sort_order", "is_active")
    list_filter = ("track", "is_active")
    ordering = ("track", "sort_order", "id")

    @admin.display(description="Content")
    def admin_title(self, obj):
        return obj.heading_en or obj.section_title_en or obj.heading_fa or obj.section_title_fa or str(obj)

    def get_form(self, request, obj=None, **kwargs):
        kwargs["form"] = content_form(self.model, self.content_fields, self.content_labels)
        return super().get_form(request, obj, **kwargs)

    def get_queryset(self, request):
        return super().get_queryset(request).filter(section=self.section_key)

    def save_model(self, request, obj, form, change):
        obj.section = self.section_key
        super().save_model(request, obj, form, change)

    def get_fieldsets(self, request, obj=None):
        fields = set(self.content_fields)
        english = tuple(f for f in ("section_title_en", "heading_en", "organization_en", "period_en", "body_en") if f in fields)
        persian = tuple(f for f in ("section_title_fa", "heading_fa", "organization_fa", "period_fa", "body_fa") if f in fields)
        return (
            ("Resume", {"fields": ("track",)}),
            ("English content", {"fields": english}),
            ("Persian content", {"fields": persian}),
            ("Display", {"fields": ("sort_order", "is_active")}),
        )


@admin.register(AboutSectionContent)
class AboutContentAdmin(SectionContentAdmin):
    section_key = "about"
    content_fields = ("track", "section_title_en", "section_title_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Heading", "section_title_fa": "عنوان", "body_en": "Body", "body_fa": "متن"}
    search_fields = ("section_title_en", "section_title_fa", "body_en", "body_fa")


@admin.register(ExperienceSectionContent)
class ExperienceContentAdmin(SectionContentAdmin):
    section_key = "experiences"
    content_fields = ("track", "section_title_en", "section_title_fa", "heading_en", "heading_fa", "organization_en", "organization_fa", "period_en", "period_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Section heading", "section_title_fa": "عنوان بخش", "heading_en": "Role / position", "heading_fa": "عنوان شغلی", "organization_en": "Organization", "organization_fa": "سازمان", "period_en": "Period", "period_fa": "بازه زمانی", "body_en": "Description", "body_fa": "توضیحات"}
    search_fields = ("section_title_en", "heading_en", "organization_en", "body_en", "section_title_fa", "heading_fa", "organization_fa", "body_fa")


@admin.register(CourseSectionContent)
class CourseContentAdmin(SectionContentAdmin):
    section_key = "courses"
    content_fields = ("track", "section_title_en", "section_title_fa", "heading_en", "heading_fa", "organization_en", "organization_fa", "period_en", "period_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Section heading", "section_title_fa": "عنوان بخش", "heading_en": "Course name", "heading_fa": "نام دوره", "organization_en": "Training institution", "organization_fa": "مؤسسه آموزشی", "period_en": "Completion date", "period_fa": "تاریخ پایان", "body_en": "Details", "body_fa": "جزئیات"}
    search_fields = ("section_title_en", "heading_en", "organization_en", "body_en", "section_title_fa", "heading_fa", "organization_fa", "body_fa")


@admin.register(EducationSectionContent)
class EducationContentAdmin(SectionContentAdmin):
    section_key = "education"
    content_fields = ("track", "section_title_en", "section_title_fa", "heading_en", "heading_fa", "organization_en", "organization_fa", "period_en", "period_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Section heading", "section_title_fa": "عنوان بخش", "heading_en": "Degree", "heading_fa": "مقطع و رشته", "organization_en": "Institution", "organization_fa": "دانشگاه / مؤسسه", "period_en": "Period", "period_fa": "بازه زمانی", "body_en": "Details", "body_fa": "جزئیات"}
    search_fields = ("section_title_en", "heading_en", "organization_en", "body_en", "section_title_fa", "heading_fa", "organization_fa", "body_fa")


@admin.register(SkillSectionContent)
class SkillContentAdmin(SectionContentAdmin):
    section_key = "skills"
    content_fields = ("track", "section_title_en", "section_title_fa", "heading_en", "heading_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Section heading", "section_title_fa": "عنوان بخش", "heading_en": "Skill category", "heading_fa": "دسته مهارت", "body_en": "Skills", "body_fa": "مهارت‌ها"}
    search_fields = ("section_title_en", "heading_en", "body_en", "section_title_fa", "heading_fa", "body_fa")


@admin.register(ContactSectionContent)
class ContactContentAdmin(SectionContentAdmin):
    section_key = "contact"
    content_fields = ("track", "section_title_en", "section_title_fa", "heading_en", "heading_fa", "organization_en", "organization_fa", "body_en", "body_fa", "sort_order", "is_active")
    content_labels = {"section_title_en": "Section heading", "section_title_fa": "عنوان بخش", "heading_en": "Contact type", "heading_fa": "روش ارتباط", "organization_en": "Address or link", "organization_fa": "نشانی یا پیوند", "body_en": "Details", "body_fa": "جزئیات"}
    search_fields = ("section_title_en", "heading_en", "organization_en", "body_en", "section_title_fa", "heading_fa", "organization_fa", "body_fa")
