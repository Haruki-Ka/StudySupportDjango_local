from django.contrib import admin
from .models import Post, Category, SlackEvent, Tag, PostActionLog, Question, Like, PostTagMap, QuestionTagMap

admin.site.register(Post)
admin.site.register(Category)
admin.site.register(SlackEvent)
admin.site.register(Tag)
admin.site.register(PostActionLog)
admin.site.register(Question)
admin.site.register(Like)
admin.site.register(PostTagMap)
admin.site.register(QuestionTagMap)
