from django.contrib import admin
from .models import ChatMessage, Course, Enrollment, Language, Lesson, Word


class WordInline(admin.TabularInline):
    model = Word
    extra = 3


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    inlines = [WordInline]


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("name", "native_name", "category")
    list_filter = ("category",)


admin.site.register([Course, Enrollment, ChatMessage])