# Generated for Tutorial 10.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("main", "0010_academic_starred_by"),
    ]

    operations = [
        migrations.AddField(
            model_name="projects",
            name="project_image_url",
            field=models.URLField(blank=True, default=""),
        ),
        migrations.AddField(
            model_name="projects",
            name="project_url",
            field=models.URLField(default="https://example.com"),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="projects",
            name="tech_stack",
            field=models.CharField(default="Not specified", max_length=255),
            preserve_default=False,
        ),
    ]
