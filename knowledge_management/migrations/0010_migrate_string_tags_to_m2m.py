# knowledge_management/migrations/0010_migrate_string_tags_to_m2m.py
from django.db import migrations

def forwards(apps, schema_editor):
    # 旧 string カラム 'tags' が無ければ no-op
    connection = schema_editor.connection
    cursor = connection.cursor()
    
    # Database-agnostic column check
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
        # Default to MySQL-style for other databases
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.COLUMNS
            WHERE TABLE_NAME = 'knowledge_posts'
              AND COLUMN_NAME = 'tags'
        """)
    
    (exists,) = cursor.fetchone()
    if not exists:
        return

    # ここでは 0009 済みなので Tag / PostTagMap / Post が存在するはずだが、万一無ければ安全にスキップ
    table_names = set(connection.introspection.table_names())
    # テーブル名チェックを knowledge_tag, knowledge_tags 両方対応
    tag_table_candidates = {'knowledge_tag', 'knowledge_tags'}
    if not (tag_table_candidates & table_names) or 'knowledge_post_tag_map' not in table_names or 'knowledge_posts' not in table_names:
        return

    Tag = apps.get_model('knowledge_management', 'Tag')
    PostTagMap = apps.get_model('knowledge_management', 'PostTagMap')

    # 旧文字列タグを読み出して M2M に移行
    cursor.execute("""
        SELECT id, tags FROM knowledge_posts
        WHERE tags IS NOT NULL AND tags <> ''
    """)
    rows = cursor.fetchall()
    for post_id, tags_str in rows:
        names = [s.strip() for s in tags_str.split(',') if s.strip()]
        if not names:
            continue

        # 既に map 済みのものを除外
        existing = set(
            PostTagMap.objects.filter(post_id=post_id).values_list('tag_id', flat=True)
        )

        for name in names:
            tag, _ = Tag.objects.get_or_create(
                tag_name=name,
                defaults={'display_order': 0, 'is_active': True},
            )
            if tag.id not in existing:
                PostTagMap.objects.create(post_id=post_id, tag_id=tag.id)

def backwards(apps, schema_editor):
    # 逆変換は不要
    pass

class Migration(migrations.Migration):
    dependencies = [
        ('knowledge_management', '0009_tags_schema_split'),
    ]
    operations = [
        migrations.RunPython(forwards, backwards),
    ]
