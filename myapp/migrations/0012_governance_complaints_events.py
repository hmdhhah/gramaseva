from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0011_job_features_resume_bookmarks_and_application_fields'),
    ]

    operations = [
        migrations.CreateModel(
            name='panchayat_events',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('panchayat_id', models.IntegerField()),
                ('title', models.CharField(max_length=200)),
                ('event_date', models.CharField(max_length=20)),
                ('event_time', models.CharField(max_length=20)),
                ('venue', models.CharField(max_length=250)),
                ('descrp', models.CharField(max_length=1000)),
                ('created_by', models.IntegerField()),
                ('dt', models.CharField(max_length=50)),
                ('tm', models.CharField(max_length=50)),
                ('status', models.CharField(default='active', max_length=50)),
            ],
        ),
        migrations.CreateModel(
            name='user_complaints',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('user_id', models.IntegerField()),
                ('panchayat_id', models.IntegerField()),
                ('ward_no', models.CharField(max_length=25)),
                ('category', models.CharField(max_length=100)),
                ('title', models.CharField(max_length=200)),
                ('descrp', models.CharField(max_length=1000)),
                ('dt', models.CharField(max_length=50)),
                ('tm', models.CharField(max_length=50)),
                ('status', models.CharField(default='Pending', max_length=50)),
                ('remarks', models.CharField(default='', max_length=1000)),
                ('udt', models.CharField(default='', max_length=50)),
                ('utm', models.CharField(default='', max_length=50)),
            ],
        ),
    ]
