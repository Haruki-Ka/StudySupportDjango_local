# knowledge_management/migrations/0007_migrate_string_tags_to_m2m.py
from django.db import migrations

def forwards(apps, schema_editor):
    """
    This migration is intentionally a no-op.
    
    Background:
    - Migration 0006 creates the Tag and PostTagMap models
    - However, the actual schema (tables) for these models is created in migration 0009
    - Therefore, at this point (0007), the models exist in Django but tables don't exist in DB
    - The actual data migration from string 'tags' column to M2M happens in migration 0010
    
    Purpose:
    This migration serves as a placeholder in the migration history to maintain
    the correct dependency order. It checks for the existence of the old 'tags' column
    and the new Tag/PostTagMap models, but performs no actual data migration.
    """
    # 旧 string カラム 'tags' がなければ何もしない
    connection = schema_editor.connection
    cursor = connection.cursor()
    vendor = connection.vendor
    if vendor == 'mysql':
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = 'knowledge_posts'
              AND COLUMN_NAME = 'tags'
        """)
    elif vendor == 'postgresql':
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.COLUMNS
            WHERE table_name = 'knowledge_posts'
              AND column_name = 'tags'
        """)
    else:
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.COLUMNS
            WHERE TABLE_NAME = 'knowledge_posts'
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
