from django.contrib import admin
from .models import FAQ, Interaction


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('id', 'question', 'category', 'created_at')
    search_fields = ('question', 'answer', 'category')
    list_filter = ('category', 'created_at')
    ordering = ('-created_at',)


@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_question', 'created_at')
    search_fields = ('user_question', 'ai_answer')
    ordering = ('-created_at',)