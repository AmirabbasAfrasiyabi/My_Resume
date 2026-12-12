from django.db import models


class AboutContent(models.Model):
    TRACK_CHOICES = [("software", "Software Engineering"), ("mechanical", "Mechanical Engineering")]
    SECTION_CHOICES = [
        ("about", "About"),
        ("experiences", "Experience"),
        ("courses", "Courses"),
        ("education", "Education"),
        ("skills", "Skills"),
        ("contact", "Contact"),
    ]
    track = models.CharField(max_length=16, choices=TRACK_CHOICES, default="software")
    section = models.CharField(max_length=16, choices=SECTION_CHOICES, default="about")
    section_title_en = models.CharField(max_length=100, blank=True)
    section_title_fa = models.CharField(max_length=100, blank=True)
    heading_en = models.CharField(max_length=180, blank=True)
    heading_fa = models.CharField(max_length=180, blank=True)
    organization_en = models.CharField(max_length=180, blank=True)
    organization_fa = models.CharField(max_length=180, blank=True)
    period_en = models.CharField(max_length=100, blank=True)
    period_fa = models.CharField(max_length=100, blank=True)
    body_en = models.TextField(blank=True)
    body_fa = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "About section item"
        verbose_name_plural = "About section items"

    def __str__(self):
        return self.heading_en or self.heading_fa or f"About item {self.pk or 'new'}"


class SectionManager(models.Manager):
    section_key = ""

    def get_queryset(self):
        return super().get_queryset().filter(section=self.section_key)


def section_manager(section_key):
    return type(f"{section_key.title()}SectionManager", (SectionManager,), {"section_key": section_key})()


class AboutSectionContent(AboutContent):
    objects = section_manager("about")

    class Meta:
        proxy = True
        verbose_name = "About content"
        verbose_name_plural = "About content"


class ExperienceSectionContent(AboutContent):
    objects = section_manager("experiences")

    class Meta:
        proxy = True
        verbose_name = "Experience entry"
        verbose_name_plural = "Experiences"


class CourseSectionContent(AboutContent):
    objects = section_manager("courses")

    class Meta:
        proxy = True
        verbose_name = "Course"
        verbose_name_plural = "Courses"


class EducationSectionContent(AboutContent):
    objects = section_manager("education")

    class Meta:
        proxy = True
        verbose_name = "Education entry"
        verbose_name_plural = "Education"


class SkillSectionContent(AboutContent):
    objects = section_manager("skills")

    class Meta:
        proxy = True
        verbose_name = "Skill group"
        verbose_name_plural = "Skills"


class ContactSectionContent(AboutContent):
    objects = section_manager("contact")

    class Meta:
        proxy = True
        verbose_name = "Contact item"
        verbose_name_plural = "Contact"
