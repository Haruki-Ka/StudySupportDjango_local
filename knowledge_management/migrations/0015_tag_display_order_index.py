from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('knowledge_management', '0014_remove_old_tags_column'),
    ]

    operations = [
        migrations.AlterField(
            model_name='tag',
            name='display_order',
            field=models.IntegerField(db_index=True, default=0),
        ),
    ]
