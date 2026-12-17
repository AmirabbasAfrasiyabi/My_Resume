# Normalize the software and mechanical track values without losing resume rows.
from django.db import migrations, models
import django.db.models.deletion


def create_tracks(apps, schema_editor):
    Track = apps.get_model("resume", "ResumeTrackProfile")
    Track.objects.using(schema_editor.connection.alias).get_or_create(
        slug="software", defaults={"name_en": "Software Engineering", "name_fa": "مهندسی نرم‌افزار"}
    )
    Track.objects.using(schema_editor.connection.alias).get_or_create(
        slug="mechanical", defaults={"name_en": "Mechanical Engineering", "name_fa": "مهندسی مکانیک"}
    )


class Migration(migrations.Migration):
    dependencies = [("resume", "0009_normalize_section_title_fields")]

    operations = [
        migrations.CreateModel(
            name="ResumeTrackProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("slug", models.SlugField(choices=[("software", "Software Engineering"), ("mechanical", "Mechanical Engineering")], max_length=16, unique=True)),
                ("name_en", models.CharField(max_length=80)),
                ("name_fa", models.CharField(max_length=80)),
            ],
            options={"ordering": ["slug"], "verbose_name": "Resume track", "verbose_name_plural": "Resume tracks"},
        ),
        migrations.RunPython(create_tracks, migrations.RunPython.noop),
        migrations.AlterField(model_name="aboutprofile", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="about_profiles", to="resume.resumetrackprofile", to_field="slug")),
        migrations.AlterField(model_name="sectiontitles", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="section_titles", to="resume.resumetrackprofile", to_field="slug")),
        migrations.AlterField(model_name="workexperience", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="workexperience_by_track", to="resume.resumetrackprofile", to_field="slug")),
        migrations.AlterField(model_name="educationrecord", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="educationrecord_by_track", to="resume.resumetrackprofile", to_field="slug")),
        migrations.AlterField(model_name="skillcategory", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="skill_categories", to="resume.resumetrackprofile", to_field="slug")),
        migrations.AlterField(model_name="contactprofile", name="resume_type", field=models.ForeignKey(db_column="resume_type", default="software", on_delete=django.db.models.deletion.PROTECT, related_name="contact_profiles", to="resume.resumetrackprofile", to_field="slug", unique=True)),
    ]
