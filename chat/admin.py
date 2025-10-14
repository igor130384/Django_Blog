
from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'receiver', 'message_short', 'timestamp', 'is_read']
    list_filter = ['timestamp', 'is_read', 'sender', 'receiver']
    search_fields = ['message', 'sender__username', 'receiver__username']

    def message_short(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message

    message_short.short_description = 'Сообщение'