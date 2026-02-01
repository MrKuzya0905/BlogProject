from django import forms
from .models import Comment
from django.core.exceptions import ValidationError
import re

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']

    def clean_text(self):
        text = self.cleaned_data['text']
        if len(text) > 500:
            raise ValidationError("Максимум 500 символів")
        if re.search(r'<.*?>', text):
            raise ValidationError("HTML теги заборонені")
        return text