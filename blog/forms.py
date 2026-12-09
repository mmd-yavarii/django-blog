from django import forms
from .models import CommentModel


# comment form 
class CommentForm (forms.ModelForm):
    class Meta:
        model = CommentModel
        fields = ['content']

        widgets = {
            "content": forms.Textarea(attrs={
                "placeholder": "Write your comment...",
                "rows": 4,
            })
        }