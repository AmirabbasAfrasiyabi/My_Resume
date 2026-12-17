# Generated to normalize the section-title field names to the bilingual convention.
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("resume", "0008_rename_aboutcontent_aboutprofile")]

    operations = [
        migrations.RenameField(model_name="sectiontitles", old_name="About_En", new_name="about_en"),
        migrations.RenameField(model_name="sectiontitles", old_name="About_Fa", new_name="about_fa"),
    ]
