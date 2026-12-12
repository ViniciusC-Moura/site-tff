from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='esporte',
            name='icone_svg',
            field=models.TextField(default=''),
            preserve_default=False,
        ),
    ]
