# Keep section labels aligned with the experiences key used by the page.
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("resume", "0010_normalize_resume_tracks")]

    operations = [
        migrations.RenameField(model_name="sectiontitles", old_name="experience_en", new_name="experiences_en"),
        migrations.RenameField(model_name="sectiontitles", old_name="experience_fa", new_name="experiences_fa"),
    ]
