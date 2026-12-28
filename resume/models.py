from django.core.exceptions import ValidationError
from django.db import models


class ResumeTrack(models.TextChoices):
    SOFTWARE = "software" , "Software Engineering"
    MECHANICAL = "mechanical" , "Mechanical Engineering"


class ResumeTrackProfile(models.Model):
    """Normalized database record for one bilingual
    professional track."""

    slug = models.SlugField(max_length=16, unique=True,
                            choices=ResumeTrack.choices)
    name_en = models.CharField(max_length=80)
    name_fa = models.CharField(max_length=80)

    class Meta:
        ordering = ["slug"]
        verbose_name = "Resume track"
        verbose_name_plural = "Resume tracks"

    def __str__(self):
        return self.name_en

class HeroProfile(models.Model):
    """Header / hero only (top of page). Separate from About."""

    resume_type = models.ForeignKey(
        ResumeTrackProfile,
        to_field="slug",
        db_column="resume_type",
        related_name="hero_profiles",
        on_delete=models.PROTECT,
        default=ResumeTrack.SOFTWARE,
    )
    first_name_en = models.CharField(max_length=80, blank=True, default="")
    first_name_fa = models.CharField(max_length=80, blank=True, default="")
    last_name_en = models.CharField(max_length=80, blank=True, default="")
    last_name_fa = models.CharField(max_length=80, blank=True, default="")

    # Job title comes from ResumeTrackProfile.name_*
    # (software vs mechanical) — not stored here.

    tagline_en = models.TextField(null=True, blank=True)
    tagline_fa = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Hero Profile"
        verbose_name_plural = "Hero Profiles"

    def __str__(self):
        return str(self.resume_type)

    def localized(self, field, lang):
        return getattr(self, f"{field}_{lang}", "") or ""

class AboutProfile(models.Model):
    resume_type = models.ForeignKey(
        ResumeTrackProfile, to_field="slug", db_column="resume_type",
        related_name="about_profiles", on_delete=models.PROTECT,
        default=ResumeTrack.SOFTWARE,
    )

    intro_en = models.CharField(max_length=300, null=True, blank=True)
    intro_fa = models.CharField(max_length=300, null=True, blank=True)

    description_en = models.TextField(null=True, blank=True)
    description_fa = models.TextField(null=True, blank=True)
    highlights_en = models.CharField(max_length=300, blank=True)
    highlights_fa = models.CharField(max_length=300, blank=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "About Profile"
        verbose_name_plural = "About Profiles"

    def __str__(self):
        return str(self.resume_type)

class SectionTitles(models.Model):
    resume_type = models.ForeignKey(
        ResumeTrackProfile, to_field="slug", db_column="resume_type",
        related_name="section_titles", on_delete=models.PROTECT,
        default=ResumeTrack.SOFTWARE,
    )
    about_en = models.TextField(max_length=180, null=True, blank=True)
    about_fa = models.TextField(max_length=180, null=True, blank=True)
    experiences_en = models.TextField(max_length=180, blank=True)
    experiences_fa = models.TextField(max_length=180, blank=True)
    education_en = models.TextField(max_length=180, blank=True)
    education_fa = models.TextField(max_length=180, blank=True)
    skills_en = models.TextField(max_length=180, blank=True)
    skills_fa = models.TextField(max_length=180, blank=True)
    contact_en = models.TextField(max_length=180, blank=True)
    contact_fa = models.TextField(max_length=180, blank=True)
    contact_button_en = models.CharField(max_length=80, blank=True)
    contact_button_fa = models.CharField(max_length=80, blank=True)
    back_to_top_en = models.CharField(max_length=80, blank=True)
    back_to_top_fa = models.CharField(max_length=80, blank=True)
    current_work_en = models.CharField(max_length=80, blank=True)
    current_work_fa = models.CharField(max_length=80, blank=True)
    current_study_en = models.CharField(max_length=80, blank=True)
    current_study_fa = models.CharField(max_length=80, blank=True)
    github_label_en = models.CharField(max_length=80, blank=True)
    github_label_fa = models.CharField(max_length=80, blank=True)
    linkedin_label_en = models.CharField(max_length=80, blank=True)
    linkedin_label_fa = models.CharField(max_length=80, blank=True)
    email_label_en = models.CharField(max_length=80, blank=True)
    email_label_fa = models.CharField(max_length=80, blank=True)
    phone_label_en = models.CharField(max_length=80, blank=True)
    phone_label_fa = models.CharField(max_length=80, blank=True)

    class Meta:
        verbose_name = "Resume section titles"
        verbose_name_plural = "Resume section titles"

    def __str__(self):
        return str(self.resume_type)

class BilingualResumeEntry(models.Model):
    """Shared, translatable fields for dated entries on either resume track."""

    resume_type = models.ForeignKey(ResumeTrackProfile, to_field="slug", db_column="resume_type", related_name="%(class)s_by_track", on_delete=models.PROTECT, default=ResumeTrack.SOFTWARE)
    title_en = models.CharField(max_length=180)
    title_fa = models.CharField(max_length=180, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    period_label_en = models.CharField(max_length=100, blank=True)
    period_label_fa = models.CharField(max_length=100, blank=True)
    is_current = models.BooleanField(default=False)
    description_en = models.TextField(blank=True)
    description_fa = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ["sort_order", "-start_date", "id"]

    def localized(self, field, lang):
        return getattr(self, f"{field}_{lang}", "")

    def clean(self):
        if self.is_current:
            self.end_date = None
        elif self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "The end date must be on or after the start date."})

    def __str__(self):
        return self.title_en or self.title_fa


class WorkExperience(BilingualResumeEntry):
    company_name_en = models.CharField(max_length=180, blank=True)
    company_name_fa = models.CharField(max_length=180, blank=True)

    class Meta(BilingualResumeEntry.Meta):
        abstract = False
        verbose_name = "Work experience"
        verbose_name_plural = "Work experience"


class EducationRecord(BilingualResumeEntry):
    institution_en = models.CharField(max_length=180, blank=True)
    institution_fa = models.CharField(max_length=180, blank=True)

    class Meta(BilingualResumeEntry.Meta):
        abstract = False
        verbose_name = "Education record"
        verbose_name_plural = "Education records"


SKILL_ICON_CHOICES = [("code", "Code"), ("database", "Database"), ("tools", "Tools"), ("gear", "Gear"), ("design", "Design"), ("analysis", "Analysis")]


class SkillCategory(models.Model):
    resume_type = models.ForeignKey(ResumeTrackProfile, to_field="slug", db_column="resume_type", related_name="skill_categories", on_delete=models.PROTECT, default=ResumeTrack.SOFTWARE)
    name_en = models.CharField(max_length=120)
    name_fa = models.CharField(max_length=120, blank=True)
    icon = models.CharField(max_length=40, blank=True, choices=SKILL_ICON_CHOICES)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Skill category"
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name_en or self.name_fa

class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, related_name="skills", on_delete=models.CASCADE)
    name_en = models.CharField(max_length=100)
    name_fa = models.CharField(max_length=100, blank=True)
    icon = models.CharField(max_length=40, blank=True, choices=SKILL_ICON_CHOICES)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Skill"
        verbose_name_plural = "Skills"

    def __str__(self):
        return self.name_en or self.name_fa

class ContactProfile(models.Model):
    resume_type = models.ForeignKey(ResumeTrackProfile, to_field="slug", db_column="resume_type", related_name="contact_profiles", on_delete=models.PROTECT, default=ResumeTrack.SOFTWARE, unique=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Contact profile"
        verbose_name_plural = "Contact profiles"

    def __str__(self):
        return str(self.resume_type)

class AboutFact(models.Model):
    ICONS = [("location", "Location"), ("role", "Role"), ("education", "Education"), ("language", "Languages")]

    resume_type = models.ForeignKey(ResumeTrackProfile, to_field="slug", db_column="resume_type", related_name="about_facts", on_delete=models.PROTECT, default=ResumeTrack.SOFTWARE)
    icon = models.CharField(max_length=20, choices=ICONS)
    label_en = models.CharField(max_length=60)
    label_fa = models.CharField(max_length=60, blank=True)
    value_en = models.CharField(max_length=160)
    value_fa = models.CharField(max_length=160, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "About fact"
        verbose_name_plural = "About facts"

    def __str__(self):
        return self.label_en
