from Tools.scripts.summarize_stats import Section
from django.core.exceptions import ValidationError
from django.db import models


class ResumeTrack(models.TextChoices):
    SOFTWARE = "software" , "Software Engineering"
    MECHANICAL = "mechanical" , "Mechanical Engineering"

class AboutProfile(models.Model):
    resume_type = models.CharField(
        max_length=50,
        choices=ResumeTrack.choices,
        default=ResumeTrack.SOFTWARE
    )

    intro_en = models.CharField(max_length=300, null=True, blank=True)
    intro_fa = models.CharField(max_length=300, null=True, blank=True)

    description_en = models.TextField(null=True, blank=True)
    description_fa = models.TextField(null=True, blank=True)

    phone_number = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "About Profile"
        verbose_name_plural = "About Profiles"

    def __str__(self):
        return self.get_resume_type_display()

class SectionTitles(models.Model):
    resume_type = models.CharField(max_length=50,
                                   choices=ResumeTrack.choices,
                                   default=ResumeTrack.SOFTWARE,
                                   )
    About_En = models.TextField(max_length=180,
                                null=True,
                                blank=True,
                                )
    About_Fa = models.TextField(max_length=180,
                                null=True,
                                blank=True,
                                )
    experience_en = models.TextField(max_length=180,
                                     blank=True,
                                     )
    experience_fa = models.TextField(max_length=180,
                                     blank=True,
                                     )
    education_en = models.TextField(max_length=180,
                                    blank=True,
                                    )
    education_fa = models.TextField(max_length=180,
                                    blank=True,
                                    )
    skills_en = models.TextField(max_length=180,
                                 blank=True,
                                 )
    skills_fa = models.TextField(max_length=180,
                                 blank=True,
                                 )
    contact_en = models.TextField(max_length=180,
                                  blank=True,
                                  )
    contact_fa = models.TextField(max_length=180,
                                  blank=True,
                                  )

    class Meta:
        verbose_name = "Resume section titles"
        verbose_name_plural = "Resume section titles"

    def __str__(self):
        return self.get_resume_type_display()

class WorkExperience(models.Model):
    resume_type = models.CharField(max_length=16, choices=ResumeTrack.choices, default=ResumeTrack.SOFTWARE)
    title_en = models.CharField(max_length=180)
    title_fa = models.CharField(max_length=180, blank=True)
    company_name_en = models.CharField(max_length=180, blank=True)
    company_name_fa = models.CharField(max_length=180, blank=True)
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
        ordering = ["sort_order", "-start_date", "id"]
        verbose_name = "Work experience"
        verbose_name_plural = "Work experience"

    def clean(self):
        if self.is_current:
            self.end_date = None
        elif self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "The end date must be on or after the start date."})

    def __str__(self):
        return self.title_en or self.title_fa


class EducationRecord(models.Model):
    resume_type = models.CharField(max_length=16, choices=ResumeTrack.choices, default=ResumeTrack.SOFTWARE)
    title_en = models.CharField(max_length=180)
    title_fa = models.CharField(max_length=180, blank=True)
    institution_en = models.CharField(max_length=180, blank=True)
    institution_fa = models.CharField(max_length=180, blank=True)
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
        ordering = ["sort_order", "-start_date", "id"]
        verbose_name = "Education record"
        verbose_name_plural = "Education records"

    def clean(self):
        if self.is_current:
            self.end_date = None
        elif self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "The end date must be on or after the start date."})

    def __str__(self):
        return self.title_en or self.title_fa

class SkillCategory(models.Model):
    resume_type = models.CharField(max_length=16, choices=ResumeTrack.choices, default=ResumeTrack.SOFTWARE)
    name_en = models.CharField(max_length=120)
    name_fa = models.CharField(max_length=120, blank=True)
    icon = models.CharField(max_length=40, blank=True, choices=[("code", "Code"), ("database", "Database"), ("tools", "Tools"), ("gear", "Gear"), ("design", "Design"), ("analysis", "Analysis")])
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
    icon = models.CharField(max_length=40, blank=True, choices=[("code", "Code"), ("database", "Database"), ("tools", "Tools"), ("gear", "Gear"), ("design", "Design"), ("analysis", "Analysis")])
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Skill"
        verbose_name_plural = "Skills"

    def __str__(self):
        return self.name_en or self.name_fa

class ContactProfile(models.Model):
    resume_type = models.CharField(max_length=16, choices=ResumeTrack.choices, default=ResumeTrack.SOFTWARE, unique=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Contact profile"
        verbose_name_plural = "Contact profiles"

    def __str__(self):
        return self.get_resume_type_display()
