from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0013_complaints_google_location'),
    ]

    operations = [
        migrations.AddField(
            model_name='user_details',
            name='latitude',
            field=models.CharField(default='', max_length=50),
        ),
        migrations.AddField(
            model_name='user_details',
            name='longitude',
            field=models.CharField(default='', max_length=50),
        ),
        migrations.CreateModel(
            name='ward_boundaries',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('panchayat_id', models.IntegerField()),
                ('ward_no', models.CharField(max_length=25)),
                ('geojson_data', models.CharField(max_length=5000)),
                ('status', models.CharField(default='active', max_length=50)),
            ],
        ),
        migrations.CreateModel(
            name='public_facilities',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('panchayat_id', models.IntegerField()),
                ('facility_type', models.CharField(max_length=100)),
                ('name', models.CharField(max_length=200)),
                ('latitude', models.CharField(max_length=50)),
                ('longitude', models.CharField(max_length=50)),
                ('status', models.CharField(default='active', max_length=50)),
            ],
        ),
    ]
