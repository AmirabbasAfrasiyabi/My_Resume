from django.db import models


class AboutContent(models.Model):
    TRACK_CHOICES = [("software", "Software Engineering"), ("mechanical", "Mechanical Engineering")]
    track = models.CharField(max_length=16, choices=TRACK_CHOICES, default="software")
    heading_en = models.CharField(max_length=180, blank=True)
    heading_fa = models.CharField(max_length=180, blank=True)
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
