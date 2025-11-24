# knowledge_management/migrations/0007_migrate_string_tags_to_m2m.py
from django.db import migrations

def forwards(apps, schema_editor):
    # 旧 string カラム 'tags' がなければ何もしない
    connection = schema_editor.connection
    cursor = connection.cursor()
    cursor.execute("""
        SELECT COUNT(*)
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
          AND TABLE_NAME = 'knowledge_posts'
          AND COLUMN_NAME = 'tags'
    """)
    (exists,) = cursor.fetchone()
    if not exists:
        return

    # Tag や PostTagMap は 0009 で作られるため、この段階では存在しない。
    # 存在確認して無ければ何もしない（後続の 0010 で本移行する）。
    try:
        apps.get_model('knowledge_management', 'Tag')
        apps.get_model('knowledge_management', 'PostTagMap')
    except LookupError:
        return

def backwards(apps, schema_editor):
    # 逆変換は不要
    pass

class Migration(migrations.Migration):
    dependencies = [
        ('knowledge_management', '0006_tag_and_map'),
    ]
    operations = [
        migrations.RunPython(forwards, backwards),
    ]
