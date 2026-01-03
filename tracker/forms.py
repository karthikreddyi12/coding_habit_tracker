from django import forms
from datetime import date
from .models import CodingLog


class CodingLogForm(forms.ModelForm):

    class Meta:
        model = CodingLog
        fields = ['date', 'time_spent', 'topic', 'difficulty', 'notes']

        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'time_spent': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 1.5'
            }),
            'topic': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Python, SQL, Django...'
            }),
            'difficulty': forms.Select(
                choices=[
                    ('Easy', 'Easy'),
                    ('Medium', 'Medium'),
                    ('Hard', 'Hard')
                ],
                attrs={'class': 'form-control'}
            ),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'What did you learn today?'
            }),
        }

    # ---------- VALIDATION 1 ----------
    def clean_date(self):
        selected_date = self.cleaned_data['date']

        if selected_date > date.today():
            raise forms.ValidationError(
                "Date cannot be in the future."
            )

        return selected_date

    # ---------- VALIDATION 2 ----------
    def clean_time_spent(self):
        hours = self.cleaned_data['time_spent']

        if hours <= 0:
            raise forms.ValidationError(
                "Time spent must be greater than 0."
            )

        return hours

    # ---------- VALIDATION 3 ----------
    def clean_topic(self):
        topic = self.cleaned_data['topic']

        if len(topic.strip()) < 2:
            raise forms.ValidationError(
                "Topic must contain at least 2 characters."
            )

        return topic
