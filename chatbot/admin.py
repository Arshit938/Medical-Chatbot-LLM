from django.contrib import admin
from .models import images, Conversation, Message

class MessageInline(admin.TabularInline):  # You can also use StackedInline
    model = Message
    extra = 1
    fields = ('message_text', 'classification', 'timestamp')
    readonly_fields = ('timestamp',)
    show_change_link = True

admin.site.register(images)
fields = ['image_tag']
readonly_fields = ['image_tag']

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id', 'timestamp', 'message_count')
    search_fields = ('id',)
    readonly_fields = ('timestamp',)
    inlines = [MessageInline]

    def message_count(self, obj):
        return obj.messages.count()
    message_count.short_description = "Total Messages"


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('short_message', 'conversation', 'sender' ,'timestamp')
    search_fields = ('message_text', 'conversation__id')
    list_filter = ('timestamp',)
    readonly_fields = ('timestamp',)
    
    def short_message(self, obj):
        return obj.message_text[:50] + "..." if len(obj.message_text) > 50 else obj.message_text
    short_message.short_description = "Message Preview"
