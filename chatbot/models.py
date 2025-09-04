from django.db import models
import uuid

class images(models.Model):
    img=models.ImageField(upload_to='chatbot/images')
    name=models.CharField(max_length=50)
    def __str__(self) -> str:
        return self.name
    
class Conversation(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    timestamp = models.DateTimeField(auto_now_add=True)  # More precise than DateField

    def __str__(self):
        return f"Conversation {self.id} at {self.timestamp}"


class Message(models.Model):
    message_text = models.TextField()
    classification = models.JSONField(default=dict, blank=True, null=True)
    sender = models.CharField(
        choices = [
            ("Bot","Bot"),
            ("Human","Human")
        ], 
        max_length=5,
        default="Human"
    )
    conversation = models.ForeignKey(
        Conversation, 
        on_delete=models.CASCADE, 
        related_name="messages"
    )
    timestamp = models.DateTimeField(auto_now_add=True)  # Again, more precise

    def __str__(self):
        return f"Message in {self.conversation.id} at {self.timestamp}"