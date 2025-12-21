import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('knowledge_management', '0018_remove_tag_created_at_remove_tag_updated_at_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='posttagmap',
            name='tag',
            field=models.ForeignKey(
                db_column='tag_id',
                on_delete=django.db.models.deletion.CASCADE,
                to='knowledge_management.tag',
            ),
        ),
        migrations.AlterField(
            model_name='questiontagmap',
            name='tag',
            field=models.ForeignKey(
                db_column='tag_id',
                on_delete=django.db.models.deletion.CASCADE,
                to='knowledge_management.tag',
            ),
        ),
    ]
