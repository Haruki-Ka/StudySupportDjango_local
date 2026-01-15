# Generated manually for Tag ManyToMany migration

import django.db.models.deletion
from django.db import migrations, models
from django.db import connection


def migrate_question_string_tags(apps, schema_editor):
    """
    旧Questionテーブルの文字列タグ（列名: tags）を ManyToMany に移行します。
    列が存在しない場合は何もしません。
    タグの解決は tag_name による一致（存在するタグのみを関連付け）。
    """
    Question = apps.get_model('knowledge_management', 'Question')
    Tag = apps.get_model('knowledge_management', 'Tag')

    # tags列の存在確認 - ベンダー固有のアプローチを使用
    with connection.cursor() as cursor:
        vendor = connection.vendor
        if vendor == 'postgresql':
            cursor.execute("""
                SELECT 1 FROM information_schema.columns 
                WHERE table_name = %s AND column_name = %s
            """, ['knowledge_questions', 'tags'])
        elif vendor == 'mysql':
            cursor.execute("""
                SELECT 1 FROM information_schema.COLUMNS 
                WHERE TABLE_SCHEMA = DATABASE() 
                  AND TABLE_NAME = %s 
                  AND COLUMN_NAME = %s
            """, ['knowledge_questions', 'tags'])
        else:
            # Fallback for other databases (SQLite, etc.)
            cursor.execute("""
                SELECT * FROM information_schema.columns 
                WHERE table_name = %s AND column_name = %s
            """, ['knowledge_questions', 'tags'])
        
        if cursor.fetchone() is None:
            return

    # Pre-fetch all tags to avoid N+1 query
    tag_map = {t.tag_name: t.id for t in Tag.objects.all()}

    for q in Question.objects.all():
        # 直接SQLで取得（appsモデルには旧列が定義されていない可能性があるため）
        with connection.cursor() as cursor:
            cursor.execute("SELECT tags FROM knowledge_questions WHERE id=%s", [str(q.id)])
            row = cursor.fetchone()
        if not row:
            continue
        raw = (row[0] or '').strip()
        if not raw:
            continue
        # カンマ・スペース両対応
        parts = [p.strip() for chunk in raw.split(',') for p in chunk.split() if p.strip()]
        tag_ids = []
        for name in parts:
            if name in tag_map:
                tag_ids.append(tag_map[name])
        if tag_ids:
            q.tags.set(tag_ids)


class Migration(migrations.Migration):

    dependencies = [
        ('knowledge_management', '0012_add_post_view_count'),
    ]

    operations = [
        # Note: PostTagMap was already created in 0009_tags_schema_split
        # QuestionTagMap テーブル作成
        migrations.CreateModel(
            name='QuestionTagMap',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('question', models.ForeignKey(db_column='question_id', on_delete=django.db.models.deletion.CASCADE, to='knowledge_management.question')),
                ('tag', models.ForeignKey(db_column='tag_id', on_delete=django.db.models.deletion.CASCADE, to='knowledge_management.tag')),
            ],
            options={
                'db_table': 'knowledge_question_tag_map',
                'unique_together': {('question', 'tag')},
            },
        ),
        # Note: Post.tags was already added in 0009_tags_schema_split
        # Question.tags を ManyToMany に変更 (Remove old CharField first)
        migrations.RemoveField(
            model_name='question',
            name='tags',
        ),
        migrations.AddField(
            model_name='question',
            name='tags',
            field=models.ManyToManyField(blank=True, related_name='questions', through='knowledge_management.QuestionTagMap', to='knowledge_management.tag'),
        ),
        migrations.RunPython(migrate_question_string_tags, migrations.RunPython.noop),
    ]
