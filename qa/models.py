from django.db import models


class FAQ(models.Model):
    question = models.TextField()
    answer = models.TextField()
    category = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:80]


class Interaction(models.Model):
    user_question = models.TextField()
    retrieved_faqs = models.JSONField()  # store list of FAQ ids/text
    ai_answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Q: {self.user_question[:60]}"