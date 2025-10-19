from django import forms
from .models import Answers

class AnswerForm(forms.Form):
    answer = forms.ModelChoiceField(
        queryset=Answers.objects.none(),
        widget=forms.RadioSelect,
        empty_label=None,
        label="Cavabı seçin"
    )

    def __init__(self, *args, question=None, **kwargs):
        super().__init__(*args, **kwargs)
        if question:
            self.fields['answer'].queryset = question.answer.all()
