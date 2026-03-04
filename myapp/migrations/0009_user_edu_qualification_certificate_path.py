from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0008_job_applications_resume_path'),
    ]

    operations = [
        migrations.AddField(
            model_name='user_edu_qualification',
            name='certificate_path',
            field=models.CharField(default='', max_length=500),
        ),
    ]
