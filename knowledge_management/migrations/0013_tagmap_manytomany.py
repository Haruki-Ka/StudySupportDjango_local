# Generated manually for Tag ManyToMany migration

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('knowledge_management', '0012_add_post_view_count'),
    ]

    operations = [
        # PostTagMap テーブル作成
        migrations.CreateModel(
            name='PostTagMap',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('post', models.ForeignKey(db_column='post_id', on_delete=django.db.models.deletion.CASCADE, to='knowledge_management.post')),
                ('tag', models.ForeignKey(db_column='tag_id', on_delete=django.db.models.deletion.CASCADE, to='knowledge_management.tag')),
            ],
            options={
                'db_table': 'knowledge_post_tag_map',
                'unique_together': {('post', 'tag')},
            },
        ),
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
        # Post.tags を ManyToMany に変更
        migrations.AddField(
            model_name='post',
            name='tags',
            field=models.ManyToManyField(blank=True, related_name='posts', through='knowledge_management.PostTagMap', to='knowledge_management.tag'),
        ),
        # Question.tags を ManyToMany に変更
        migrations.AddField(
            model_name='question',
            name='tags',
            field=models.ManyToManyField(blank=True, related_name='questions', through='knowledge_management.QuestionTagMap', to='knowledge_management.tag'),
        ),
    ]
