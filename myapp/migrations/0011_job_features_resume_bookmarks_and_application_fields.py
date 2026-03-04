from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0010_job_applications_last_update_fields'),
    ]

    operations = [
        migrations.AddField(
            model_name='job_applications',
            name='applicant_contact',
            field=models.CharField(default='', max_length=25),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='applicant_email',
            field=models.CharField(default='', max_length=250),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='applicant_name',
            field=models.CharField(default='', max_length=200),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='cover_letter',
            field=models.CharField(default='', max_length=2000),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='eligibility_result',
            field=models.CharField(default='', max_length=50),
        ),
        migrations.AddField(
            model_name='job_applications',
            name='resume_title',
            field=models.CharField(default='', max_length=200),
        ),
        migrations.CreateModel(
            name='job_bookmarks',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('user_id', models.IntegerField()),
                ('job_id', models.IntegerField()),
                ('dt', models.CharField(max_length=50)),
                ('tm', models.CharField(max_length=50)),
                ('status', models.CharField(default='saved', max_length=50)),
            ],
        ),
        migrations.CreateModel(
            name='user_resumes',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('user_id', models.IntegerField()),
                ('title', models.CharField(max_length=200)),
                ('file_path', models.CharField(max_length=500)),
                ('is_default', models.CharField(default='no', max_length=10)),
                ('dt', models.CharField(max_length=50)),
                ('tm', models.CharField(max_length=50)),
                ('status', models.CharField(default='active', max_length=50)),
            ],
        ),
    ]
