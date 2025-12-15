# Generated manually to sync Django migration state with actual DB schema

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('knowledge_management', '0014_remove_old_tags_column'),
    ]

    operations = [
        # Remove created_at and updated_at from Tag model state
        # (These fields were already removed from DB manually)
        migrations.RemoveField(
            model_name='tag',
            name='created_at',
        ),
        migrations.RemoveField(
            model_name='tag',
            name='updated_at',
        ),
        # Rename table from knowledge_tag to knowledge_tags
        # (This was already done in DB manually)
        migrations.AlterModelTable(
            name='tag',
            table='knowledge_tags',
        ),
    ]
