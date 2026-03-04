from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0009_user_edu_qualification_certificate_path'),
    ]

    operations = [
        migrations.AddField(
            model_name='job_applications',
            name='last_update_dt',
            field=models.CharField(default='', max_length=50),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='last_update_tm',
            field=models.CharField(default='', max_length=50),
        ),
    ]
