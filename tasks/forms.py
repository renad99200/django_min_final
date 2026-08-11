from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'category', 'tags', 'due_date', 'priority', 'is_done']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Renew server certificate'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Add any useful detail...'}),
            'category': forms.TextInput(attrs={'placeholder': 'e.g. Work, Personal, Errands'}),
            'tags': forms.TextInput(attrs={'placeholder': 'e.g. billing, urgent'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if len(title) < 3:
            raise forms.ValidationError('Title needs to be at least 3 characters.')
        return title
