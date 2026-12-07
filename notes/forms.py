from django import forms
from .models import Note


class NoteForm(forms.ModelForm):

    class Meta:
        model = Note
        fields = ['title', 'subject', 'content', 'is_important']

    def clean_content(self):
        content = self.cleaned_data.get('content')

        if len(content) < 10:
            raise forms.ValidationError(
                "Content must contain at least 10 characters."
            )

        return content
