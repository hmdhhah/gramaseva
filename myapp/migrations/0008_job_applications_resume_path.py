from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0007_job_applications'),
    ]

    operations = [
        migrations.AddField(
            model_name='job_applications',
            name='resume_path',
            field=models.CharField(default='', max_length=500),
        ),
    ]
