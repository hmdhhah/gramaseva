from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0012_governance_complaints_events'),
    ]

    operations = [
        migrations.AddField(
            model_name='user_complaints',
            name='google_map_link',
            field=models.CharField(default='', max_length=1000),
        ),
        migrations.AddField(
            model_name='user_complaints',
            name='latitude',
            field=models.CharField(default='', max_length=50),
        ),
        migrations.AddField(
            model_name='user_complaints',
            name='longitude',
            field=models.CharField(default='', max_length=50),
        ),
    ]
