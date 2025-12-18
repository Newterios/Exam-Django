from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
    tag_input = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Add tags separated by comma...'}))

    class Meta:
        model = Note
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter a title...'}),
            'content': forms.Textarea(attrs={'placeholder': 'Start typing your note here...'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        if commit:
            instance.save()
        return instance